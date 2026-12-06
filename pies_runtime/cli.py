import argparse,json,os,sys
from pathlib import Path
from .runtime import PIESRuntime,PolicyDenied,NotFound
def main(argv=None):
 p=argparse.ArgumentParser(prog="pies-runtime"); p.add_argument("--db",default=os.getenv("PIES_DB",".pies/runtime.sqlite3")); s=p.add_subparsers(dest="cmd",required=True)
 s.add_parser("health")
 w=s.add_parser("register-work-order"); w.add_argument("file")
 e=s.add_parser("enqueue"); e.add_argument("work_order_id"); e.add_argument("task_family"); e.add_argument("--payload",default="{}"); e.add_argument("--key",required=True); e.add_argument("--paths",required=True); e.add_argument("--operation",required=True); e.add_argument("--max-attempts",type=int,default=3)
 q=s.add_parser("claim"); q.add_argument("agent_id"); q.add_argument("--lease-seconds",type=int,default=300)
 d=s.add_parser("complete"); d.add_argument("task_id"); d.add_argument("agent_id"); d.add_argument("--result",default="{}")
 f=s.add_parser("fail"); f.add_argument("task_id"); f.add_argument("agent_id"); f.add_argument("error"); f.add_argument("--retry-delay",type=int,default=30)
 t=s.add_parser("task"); t.add_argument("task_id")
 l=s.add_parser("tasks"); l.add_argument("--project-id")
 a=s.add_parser("audit"); a.add_argument("--limit",type=int,default=100)
 z=s.add_parser("add-schedule"); z.add_argument("work_order_id"); z.add_argument("schedule_id"); z.add_argument("interval_seconds",type=int); z.add_argument("task_family"); z.add_argument("--payload",default="{}"); z.add_argument("--paths",required=True); z.add_argument("--operation",required=True); z.add_argument("--first-run-at")
 s.add_parser("tick-scheduler",help="Enqueue due tasks; does not execute agents")
 x=p.parse_args(argv); r=PIESRuntime(x.db)
 try:
  if x.cmd=="health": out=r.health()
  elif x.cmd=="register-work-order": out=r.register_work_order(json.loads(Path(x.file).read_text()))
  elif x.cmd=="enqueue": out=r.enqueue(x.work_order_id,x.task_family,json.loads(x.payload),x.key,[v.strip() for v in x.paths.split(",") if v.strip()],x.operation,max_attempts=x.max_attempts)
  elif x.cmd=="claim": out=r.claim(x.agent_id,x.lease_seconds)
  elif x.cmd=="complete": out=r.complete(x.task_id,x.agent_id,json.loads(x.result))
  elif x.cmd=="fail": out=r.fail(x.task_id,x.agent_id,x.error,x.retry_delay)
  elif x.cmd=="task": out=r.task(x.task_id)
  elif x.cmd=="tasks": out=r.tasks(x.project_id)
  elif x.cmd=="audit": out=r.audit(x.limit)
  elif x.cmd=="add-schedule": out=r.add_schedule(x.work_order_id,x.schedule_id,x.interval_seconds,x.task_family,json.loads(x.payload),[v.strip() for v in x.paths.split(",") if v.strip()],x.operation,x.first_run_at)
  elif x.cmd=="tick-scheduler": out=r.tick_schedules()
  print(json.dumps(out,ensure_ascii=False,indent=2)); return 0
 except (PolicyDenied,NotFound,ValueError,json.JSONDecodeError) as ex:
  print(json.dumps({"status":"denied_or_invalid","error":str(ex)},ensure_ascii=False),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
