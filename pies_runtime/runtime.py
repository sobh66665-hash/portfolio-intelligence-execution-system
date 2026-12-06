"""SQLite-backed PIES queue, work-order policy, scheduler, leases and audit ledger.
No provider/tool execution is implemented here. Workers need a separately reviewed adapter.
"""
from __future__ import annotations
import json, sqlite3, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
UTC=timezone.utc
def now(): return datetime.now(UTC)
def stamp(dt=None): return (dt or now()).astimezone(UTC).isoformat(timespec="seconds")
def parse(v):
 d=datetime.fromisoformat(v.replace("Z","+00:00"))
 if d.tzinfo is None: raise ValueError("timestamps must include timezone")
 return d.astimezone(UTC)
class PolicyDenied(RuntimeError): pass
class NotFound(RuntimeError): pass
def reject_sensitive(v,where="payload"):
 forbidden=("password","secret","token","api_key","apikey","private_key","access_key")
 if isinstance(v,dict):
  for k,x in v.items():
   if any(t in str(k).casefold().replace("-","_") for t in forbidden): raise PolicyDenied(f"sensitive field name denied: {where}.{k}")
   reject_sensitive(x,f"{where}.{k}")
 elif isinstance(v,list):
  for i,x in enumerate(v): reject_sensitive(x,f"{where}[{i}]")
class PIESRuntime:
 def __init__(self,db_path):
  self.db_path=str(db_path); Path(self.db_path).parent.mkdir(parents=True,exist_ok=True)
  with self.db() as c:
   c.executescript("""
   PRAGMA journal_mode=WAL;
   CREATE TABLE IF NOT EXISTS work_orders(id TEXT PRIMARY KEY,project_id TEXT NOT NULL,repository TEXT NOT NULL,agent_id TEXT NOT NULL,profile TEXT NOT NULL,task_family TEXT NOT NULL,allowed_paths TEXT NOT NULL,operations TEXT NOT NULL,environment TEXT NOT NULL,max_cost REAL NOT NULL,starts_at TEXT NOT NULL,expires_at TEXT NOT NULL,approved_by TEXT NOT NULL,approval_ref TEXT NOT NULL,status TEXT NOT NULL,created_at TEXT NOT NULL);
   CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY,work_order_id TEXT NOT NULL REFERENCES work_orders(id),project_id TEXT NOT NULL,agent_id TEXT NOT NULL,task_family TEXT NOT NULL,payload TEXT NOT NULL,idempotency_key TEXT NOT NULL UNIQUE,status TEXT NOT NULL,attempts INTEGER NOT NULL DEFAULT 0,max_attempts INTEGER NOT NULL,available_at TEXT NOT NULL,lease_owner TEXT,lease_expires_at TEXT,result TEXT,error TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL);
   CREATE INDEX IF NOT EXISTS tasks_ready ON tasks(status,available_at,created_at);
   CREATE TABLE IF NOT EXISTS schedules(id TEXT PRIMARY KEY,work_order_id TEXT NOT NULL REFERENCES work_orders(id),project_id TEXT NOT NULL,agent_id TEXT NOT NULL,task_family TEXT NOT NULL,payload TEXT NOT NULL,paths TEXT NOT NULL,operation TEXT NOT NULL,interval_seconds INTEGER NOT NULL,next_run_at TEXT NOT NULL,status TEXT NOT NULL,created_at TEXT NOT NULL);
   CREATE TABLE IF NOT EXISTS audit_events(seq INTEGER PRIMARY KEY AUTOINCREMENT,event_id TEXT NOT NULL UNIQUE,occurred_at TEXT NOT NULL,actor TEXT NOT NULL,project_id TEXT NOT NULL,work_order_id TEXT,task_id TEXT,action TEXT NOT NULL,resource TEXT NOT NULL,outcome TEXT NOT NULL,details TEXT NOT NULL);
   CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON audit_events BEGIN SELECT RAISE(ABORT,'audit ledger is append-only'); END;
   CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON audit_events BEGIN SELECT RAISE(ABORT,'audit ledger is append-only'); END;
   """)
 def db(self):
  c=sqlite3.connect(self.db_path,timeout=10); c.row_factory=sqlite3.Row
  c.execute("PRAGMA foreign_keys=ON"); c.execute("PRAGMA busy_timeout=10000"); return c
 def event(self,c,actor,project,action,resource,outcome,details,wo=None,task=None):
  c.execute("INSERT INTO audit_events(event_id,occurred_at,actor,project_id,work_order_id,task_id,action,resource,outcome,details) VALUES(?,?,?,?,?,?,?,?,?,?)",(str(uuid.uuid4()),stamp(),actor,project,wo,task,action,resource,outcome,json.dumps(details,sort_keys=True)))
 def active_order(self,c,wo):
  r=c.execute("SELECT * FROM work_orders WHERE id=?",(wo,)).fetchone()
  if not r: raise NotFound(f"work order not found: {wo}")
  t=now()
  if r["status"]!="active" or parse(r["starts_at"])>t or parse(r["expires_at"])<=t: raise PolicyDenied("work order inactive or expired")
  return r
 def validate_paths(self,paths,allowed):
  for p in paths:
   if p.startswith("/") or ".." in Path(p).parts or not any(p==a or p.startswith(a.rstrip("/")+"/") for a in allowed): raise PolicyDenied(f"path outside allow-list: {p}")
 def register_work_order(self,d,actor="owner"):
  keys=("id","project_id","repository","agent_id","profile","task_family","allowed_paths","permitted_operations","environment","max_incremental_cost_usd","starts_at","expires_at","approved_by","approval_ref")
  missing=[k for k in keys if k not in d or d[k] in (None,"")]
  if missing: raise PolicyDenied("missing fields: "+", ".join(missing))
  if d["profile"]!="B": raise PolicyDenied("only Profile B work orders accepted")
  if d["environment"] not in ("branch","sandbox"): raise PolicyDenied("production denied")
  if float(d["max_incremental_cost_usd"])!=0: raise PolicyDenied("incremental spend must be USD 0")
  if not d["allowed_paths"] or not d["permitted_operations"]: raise PolicyDenied("path and operation allow-lists required")
  start,end=parse(d["starts_at"]),parse(d["expires_at"])
  if end<=start or start>now() or end<=now(): raise PolicyDenied("work order must be currently valid")
  with self.db() as c:
   c.execute("INSERT INTO work_orders VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",(d["id"],d["project_id"],d["repository"],d["agent_id"],"B",d["task_family"],json.dumps(d["allowed_paths"]),json.dumps(d["permitted_operations"]),d["environment"],0,stamp(start),stamp(end),d["approved_by"],d["approval_ref"],"active",stamp()))
   self.event(c,actor,d["project_id"],"work_order.registered",d["id"],"accepted",{"agent_id":d["agent_id"],"repository":d["repository"],"approval_ref":d["approval_ref"]},d["id"])
  return {"id":d["id"],"status":"active","profile":"B"}
 def enqueue(self,wo,family,payload,key,paths,operation,actor="dispatcher",max_attempts=3):
  reject_sensitive(payload)
  if not key: raise PolicyDenied("idempotency key required")
  if not 1<=max_attempts<=5: raise PolicyDenied("max_attempts must be 1..5")
  with self.db() as c:
   o=self.active_order(c,wo)
   if family!=o["task_family"]: raise PolicyDenied("task family outside work order")
   if operation not in json.loads(o["operations"]): raise PolicyDenied("operation outside work order")
   self.validate_paths(paths,json.loads(o["allowed_paths"]))
   old=c.execute("SELECT id,status FROM tasks WHERE idempotency_key=?",(key,)).fetchone()
   if old: return {"id":old["id"],"status":old["status"],"duplicate":True}
   task=str(uuid.uuid4()); ts=stamp()
   c.execute("INSERT INTO tasks(id,work_order_id,project_id,agent_id,task_family,payload,idempotency_key,status,attempts,max_attempts,available_at,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",(task,wo,o["project_id"],o["agent_id"],family,json.dumps(payload,sort_keys=True),key,"queued",0,max_attempts,ts,ts,ts))
   self.event(c,actor,o["project_id"],"task.enqueued",task,"accepted",{"paths":paths,"operation":operation,"max_attempts":max_attempts},wo,task)
   return {"id":task,"status":"queued","duplicate":False}
 def add_schedule(self,wo,sid,interval,family,payload,paths,operation,first_run_at=None):
  reject_sensitive(payload)
  if not 3600<=interval<=30*86400: raise PolicyDenied("schedule interval must be 1h..30d")
  with self.db() as c:
   o=self.active_order(c,wo)
   if family!=o["task_family"] or operation not in json.loads(o["operations"]): raise PolicyDenied("schedule outside work order")
   self.validate_paths(paths,json.loads(o["allowed_paths"]))
   due=parse(first_run_at) if first_run_at else now()
   if due>=parse(o["expires_at"]): raise PolicyDenied("schedule starts after work-order expiry")
   c.execute("INSERT INTO schedules VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",(sid,wo,o["project_id"],o["agent_id"],family,json.dumps(payload,sort_keys=True),json.dumps(paths),operation,interval,stamp(due),"active",stamp()))
   self.event(c,"owner",o["project_id"],"schedule.created",sid,"accepted",{"interval_seconds":interval,"next_run_at":stamp(due)},wo)
  return {"id":sid,"status":"active","next_run_at":stamp(due)}
 def tick_schedules(self,limit=50):
  made=[]; expired=[]; t=now()
  with self.db() as c:
   rows=c.execute("SELECT s.*,w.status order_status,w.expires_at FROM schedules s JOIN work_orders w ON w.id=s.work_order_id WHERE s.status='active' AND s.next_run_at<=? ORDER BY s.next_run_at LIMIT ?",(stamp(t),min(max(limit,1),200))).fetchall()
   for s in rows:
    if s["order_status"]!="active" or parse(s["expires_at"])<=t:
     c.execute("UPDATE schedules SET status='expired' WHERE id=?",(s["id"],)); expired.append(s["id"]); self.event(c,"scheduler",s["project_id"],"schedule.expired",s["id"],"expired",{},s["work_order_id"]); continue
    due=parse(s["next_run_at"]); key=f"schedule:{s['id']}:{stamp(due)}"; old=c.execute("SELECT id FROM tasks WHERE idempotency_key=?",(key,)).fetchone()
    if old: task=old["id"]
    else:
     task=str(uuid.uuid4()); ts=stamp()
     c.execute("INSERT INTO tasks(id,work_order_id,project_id,agent_id,task_family,payload,idempotency_key,status,attempts,max_attempts,available_at,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",(task,s["work_order_id"],s["project_id"],s["agent_id"],s["task_family"],s["payload"],key,"queued",0,3,ts,ts,ts))
     made.append(task); self.event(c,"scheduler",s["project_id"],"schedule.dispatched",task,"queued",{"schedule_id":s["id"],"scheduled_for":stamp(due)},s["work_order_id"],task)
    nxt=due+timedelta(seconds=s["interval_seconds"]); status="expired" if nxt>=parse(s["expires_at"]) else "active"
    c.execute("UPDATE schedules SET next_run_at=?,status=? WHERE id=?",(stamp(nxt),status,s["id"]))
  return {"created_task_ids":made,"expired_schedule_ids":expired,"created_count":len(made)}
 def claim(self,agent,lease_seconds=300):
  if not 30<=lease_seconds<=1800: raise PolicyDenied("lease must be 30..1800 seconds")
  t=now()
  with self.db() as c:
   expired=c.execute("SELECT * FROM tasks WHERE status='leased' AND lease_expires_at<=?",(stamp(t),)).fetchall()
   for x in expired:
    st="queued" if x["attempts"]<x["max_attempts"] else "dead_letter"
    c.execute("UPDATE tasks SET status=?,lease_owner=NULL,lease_expires_at=NULL,available_at=?,error='lease expired',updated_at=? WHERE id=?",(st,stamp(t),stamp(t),x["id"]))
    self.event(c,"runtime",x["project_id"],"task.lease_expired",x["id"],st,{"attempts":x["attempts"]},x["work_order_id"],x["id"])
   r=c.execute("SELECT t.* FROM tasks t JOIN work_orders w ON w.id=t.work_order_id WHERE t.status='queued' AND t.available_at<=? AND t.agent_id=? AND w.status='active' AND w.starts_at<=? AND w.expires_at>? ORDER BY t.created_at LIMIT 1",(stamp(t),agent,stamp(t),stamp(t))).fetchone()
   if not r: return None
   until=stamp(t+timedelta(seconds=lease_seconds)); changed=c.execute("UPDATE tasks SET status='leased',attempts=attempts+1,lease_owner=?,lease_expires_at=?,updated_at=? WHERE id=? AND status='queued'",(agent,until,stamp(t),r["id"]))
   if changed.rowcount!=1: return None
   self.event(c,agent,r["project_id"],"task.leased",r["id"],"accepted",{"lease_expires_at":until,"attempt":r["attempts"]+1},r["work_order_id"],r["id"])
   return {"id":r["id"],"work_order_id":r["work_order_id"],"project_id":r["project_id"],"agent_id":r["agent_id"],"task_family":r["task_family"],"payload":json.loads(r["payload"]),"attempt":r["attempts"]+1,"lease_expires_at":until}
 def complete(self,tid,agent,result):
  reject_sensitive(result,"result")
  with self.db() as c:
   r=c.execute("SELECT * FROM tasks WHERE id=?",(tid,)).fetchone()
   if not r: raise NotFound(tid)
   if r["status"]!="leased" or r["lease_owner"]!=agent or parse(r["lease_expires_at"])<=now(): raise PolicyDenied("agent does not hold a valid lease")
   c.execute("UPDATE tasks SET status='succeeded',result=?,lease_owner=NULL,lease_expires_at=NULL,updated_at=? WHERE id=?",(json.dumps(result,sort_keys=True),stamp(),tid))
   self.event(c,agent,r["project_id"],"task.completed",tid,"succeeded",{"result_keys":sorted(result.keys())},r["work_order_id"],tid)
  return {"id":tid,"status":"succeeded"}
 def fail(self,tid,agent,error,retry_delay=30):
  if not 1<=retry_delay<=3600: raise PolicyDenied("retry delay must be 1..3600 seconds")
  with self.db() as c:
   r=c.execute("SELECT * FROM tasks WHERE id=?",(tid,)).fetchone()
   if not r: raise NotFound(tid)
   if r["status"]!="leased" or r["lease_owner"]!=agent: raise PolicyDenied("agent does not hold task lease")
   st="queued" if r["attempts"]<r["max_attempts"] else "dead_letter"
   c.execute("UPDATE tasks SET status=?,available_at=?,error=?,lease_owner=NULL,lease_expires_at=NULL,updated_at=? WHERE id=?",(st,stamp(now()+timedelta(seconds=retry_delay)) if st=="queued" else stamp(),error[:1000],stamp(),tid))
   self.event(c,agent,r["project_id"],"task.failed",tid,st,{"error":error[:300],"attempts":r["attempts"]},r["work_order_id"],tid)
  return {"id":tid,"status":st}
 def task(self,tid):
  with self.db() as c:
   r=c.execute("SELECT * FROM tasks WHERE id=?",(tid,)).fetchone()
   if not r: raise NotFound(tid)
   d=dict(r); d["payload"]=json.loads(d["payload"]); d["result"]=json.loads(d["result"]) if d["result"] else None; return d
 def tasks(self,project=None):
  with self.db() as c:
   sql="SELECT id,project_id,agent_id,task_family,status,attempts,max_attempts,created_at FROM tasks"
   rows=c.execute(sql+(" WHERE project_id=?" if project else "")+" ORDER BY created_at DESC",(project,) if project else ()).fetchall()
   return [dict(x) for x in rows]
 def audit(self,limit=100):
  with self.db() as c: return [dict(x) for x in c.execute("SELECT * FROM audit_events ORDER BY seq DESC LIMIT ?",(min(max(limit,1),1000),))]
 def health(self):
  with self.db() as c:
   counts={x["status"]:x["n"] for x in c.execute("SELECT status,COUNT(*) n FROM tasks GROUP BY status")}
   wo=c.execute("SELECT COUNT(*) FROM work_orders WHERE status='active' AND expires_at>?",(stamp(),)).fetchone()[0]
   sc=c.execute("SELECT COUNT(*) FROM schedules WHERE status='active'").fetchone()[0]; ev=c.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0]
   return {"database":"ok","active_work_orders":wo,"active_schedules":sc,"task_counts":counts,"audit_events":ev,"executor_connected":False,"scheduler_daemon_enabled":False,"external_side_effects_enabled":False}
