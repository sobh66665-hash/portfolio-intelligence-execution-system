"""SQLite-backed bounded queue. No provider/tool execution is implemented."""
from __future__ import annotations
import json, sqlite3, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath

UTC = timezone.utc

def now():
    return datetime.now(UTC)

def stamp(dt=None):
    return (dt or now()).astimezone(UTC).isoformat(timespec="seconds")

def parse(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("timestamps must include timezone")
    return dt.astimezone(UTC)

class PolicyDenied(RuntimeError):
    pass

class NotFound(RuntimeError):
    pass

def reject_sensitive(value, where="payload"):
    forbidden = ("password", "secret", "token", "api_key", "apikey", "private_key", "access_key")
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = str(key).casefold().replace("-", "_")
            if any(term in normalized for term in forbidden):
                raise PolicyDenied(f"sensitive field name denied: {where}.{key}")
            reject_sensitive(child, f"{where}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            reject_sensitive(child, f"{where}[{index}]")

class PIESRuntime:
    def __init__(self, db_path):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self.db() as conn:
            conn.executescript("""
            PRAGMA journal_mode=WAL;
            CREATE TABLE IF NOT EXISTS work_orders(
              id TEXT PRIMARY KEY, project_id TEXT NOT NULL, repository TEXT NOT NULL,
              agent_id TEXT NOT NULL, profile TEXT NOT NULL, task_family TEXT NOT NULL,
              allowed_paths TEXT NOT NULL, operations TEXT NOT NULL, environment TEXT NOT NULL,
              max_cost REAL NOT NULL, starts_at TEXT NOT NULL, expires_at TEXT NOT NULL,
              approved_by TEXT NOT NULL, approval_ref TEXT NOT NULL, status TEXT NOT NULL,
              created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS tasks(
              id TEXT PRIMARY KEY, work_order_id TEXT NOT NULL REFERENCES work_orders(id),
              project_id TEXT NOT NULL, agent_id TEXT NOT NULL, task_family TEXT NOT NULL,
              payload TEXT NOT NULL, idempotency_key TEXT NOT NULL UNIQUE, status TEXT NOT NULL,
              attempts INTEGER NOT NULL DEFAULT 0, max_attempts INTEGER NOT NULL,
              available_at TEXT NOT NULL, lease_owner TEXT, lease_expires_at TEXT,
              result TEXT, error TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
            CREATE INDEX IF NOT EXISTS tasks_ready ON tasks(status, available_at, created_at);
            CREATE TABLE IF NOT EXISTS schedules(
              id TEXT PRIMARY KEY, work_order_id TEXT NOT NULL REFERENCES work_orders(id),
              project_id TEXT NOT NULL, agent_id TEXT NOT NULL, task_family TEXT NOT NULL,
              payload TEXT NOT NULL, paths TEXT NOT NULL, operation TEXT NOT NULL,
              interval_seconds INTEGER NOT NULL, next_run_at TEXT NOT NULL,
              status TEXT NOT NULL, created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS audit_events(
              seq INTEGER PRIMARY KEY AUTOINCREMENT, event_id TEXT NOT NULL UNIQUE,
              occurred_at TEXT NOT NULL, actor TEXT NOT NULL, project_id TEXT NOT NULL,
              work_order_id TEXT, task_id TEXT, action TEXT NOT NULL, resource TEXT NOT NULL,
              outcome TEXT NOT NULL, details TEXT NOT NULL);
            CREATE TRIGGER IF NOT EXISTS audit_no_update BEFORE UPDATE ON audit_events
              BEGIN SELECT RAISE(ABORT, 'audit ledger is append-only'); END;
            CREATE TRIGGER IF NOT EXISTS audit_no_delete BEFORE DELETE ON audit_events
              BEGIN SELECT RAISE(ABORT, 'audit ledger is append-only'); END;
            """)
            # Safe additive migration for databases created by the first MVP.
            columns = {row["name"] for row in conn.execute("PRAGMA table_info(tasks)")}
            if "authorized_paths" not in columns:
                conn.execute("ALTER TABLE tasks ADD COLUMN authorized_paths TEXT NOT NULL DEFAULT '[]'")
            if "authorized_operation" not in columns:
                conn.execute("ALTER TABLE tasks ADD COLUMN authorized_operation TEXT NOT NULL DEFAULT ''")

    def db(self):
        conn = sqlite3.connect(self.db_path, timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA busy_timeout=10000")
        return conn

    def event(self, conn, actor, project, action, resource, outcome, details, wo=None, task=None):
        conn.execute(
            "INSERT INTO audit_events(event_id,occurred_at,actor,project_id,work_order_id,task_id,action,resource,outcome,details) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (str(uuid.uuid4()), stamp(), actor, project, wo, task, action, resource, outcome,
             json.dumps(details, sort_keys=True)),
        )

    def active_order(self, conn, work_order_id):
        row = conn.execute("SELECT * FROM work_orders WHERE id=?", (work_order_id,)).fetchone()
        if not row:
            raise NotFound(f"work order not found: {work_order_id}")
        current = now()
        if row["status"] != "active" or parse(row["starts_at"]) > current or parse(row["expires_at"]) <= current:
            raise PolicyDenied("work order inactive or expired")
        return row

    def validate_paths(self, paths, allowed):
        if not isinstance(paths, list) or not paths:
            raise PolicyDenied("at least one authorized path is required")
        if not isinstance(allowed, list) or not allowed:
            raise PolicyDenied("work order path allow-list is empty")
        for path in paths:
            if not isinstance(path, str) or not path.strip():
                raise PolicyDenied("path entries must be non-empty strings")
            if "\\" in path or path.startswith("/") or "\x00" in path:
                raise PolicyDenied(f"invalid path: {path!r}")
            raw_parts = path.split("/")
            if any(part in ("", ".", "..") for part in raw_parts[:-1]) or raw_parts[-1] in (".", ".."):
                raise PolicyDenied(f"non-canonical path: {path!r}")
            parsed = PurePosixPath(path)
            if any(part in ("..", ".") for part in parsed.parts):
                raise PolicyDenied(f"invalid path traversal: {path}")
            if not any(path == root.rstrip("/") or path.startswith(root.rstrip("/") + "/") for root in allowed):
                raise PolicyDenied(f"path outside allow-list: {path}")

    def register_work_order(self, data, actor="local-operator-unverified"):
        required = ("id", "project_id", "repository", "agent_id", "profile", "task_family",
                    "allowed_paths", "permitted_operations", "environment",
                    "max_incremental_cost_usd", "starts_at", "expires_at", "approved_by", "approval_ref")
        missing = [key for key in required if key not in data or data[key] in (None, "")]
        if missing:
            raise PolicyDenied("missing fields: " + ", ".join(missing))
        if data["profile"] != "B":
            raise PolicyDenied("only Profile B work orders accepted")
        if data["environment"] not in ("branch", "sandbox"):
            raise PolicyDenied("production denied")
        if float(data["max_incremental_cost_usd"]) != 0:
            raise PolicyDenied("incremental spend must be USD 0")
        if not isinstance(data["permitted_operations"], list) or not data["permitted_operations"]:
            raise PolicyDenied("operation allow-list is required")
        self.validate_paths(data["allowed_paths"], data["allowed_paths"])
        start, end = parse(data["starts_at"]), parse(data["expires_at"])
        if end <= start or start > now() or end <= now():
            raise PolicyDenied("work order must be currently valid")
        with self.db() as conn:
            conn.execute(
                "INSERT INTO work_orders VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (data["id"], data["project_id"], data["repository"], data["agent_id"], "B",
                 data["task_family"], json.dumps(data["allowed_paths"]),
                 json.dumps(data["permitted_operations"]), data["environment"], 0,
                 stamp(start), stamp(end), data["approved_by"], data["approval_ref"], "active", stamp()),
            )
            self.event(conn, actor, data["project_id"], "work_order.registered", data["id"],
                       "accepted_unverified", {"agent_id": data["agent_id"], "repository": data["repository"],
                       "approval_ref_present": bool(data["approval_ref"]),
                       "identity_verified": False}, data["id"])
        return {"id": data["id"], "status": "active", "profile": "B", "identity_verified": False}

    def enqueue(self, wo, family, payload, key, paths, operation, actor="dispatcher", max_attempts=3):
        if not isinstance(payload, dict):
            raise PolicyDenied("task payload must be a JSON object")
        reject_sensitive(payload)
        if not isinstance(key, str) or not key.strip():
            raise PolicyDenied("idempotency key required")
        if not 1 <= max_attempts <= 5:
            raise PolicyDenied("max_attempts must be 1..5")
        scoped_key = f"work-order:{wo}:{key}"
        with self.db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            order = self.active_order(conn, wo)
            if family != order["task_family"]:
                raise PolicyDenied("task family outside work order")
            if operation not in json.loads(order["operations"]):
                raise PolicyDenied("operation outside work order")
            self.validate_paths(paths, json.loads(order["allowed_paths"]))
            old = conn.execute("SELECT id,status FROM tasks WHERE idempotency_key=?", (scoped_key,)).fetchone()
            if not old:
                old = conn.execute(
                    "SELECT id,status FROM tasks WHERE idempotency_key=? AND work_order_id=?", (key, wo)
                ).fetchone()
            if old:
                return {"id": old["id"], "status": old["status"], "duplicate": True}
            task_id, created = str(uuid.uuid4()), stamp()
            conn.execute(
                """INSERT INTO tasks(id,work_order_id,project_id,agent_id,task_family,payload,
                idempotency_key,status,attempts,max_attempts,available_at,created_at,updated_at,
                authorized_paths,authorized_operation) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (task_id, wo, order["project_id"], order["agent_id"], family,
                 json.dumps(payload, sort_keys=True), scoped_key, "queued", 0, max_attempts,
                 created, created, created, json.dumps(paths), operation),
            )
            self.event(conn, actor, order["project_id"], "task.enqueued", task_id, "accepted",
                       {"authorized_paths": paths, "authorized_operation": operation,
                        "max_attempts": max_attempts}, wo, task_id)
            return {"id": task_id, "status": "queued", "duplicate": False}

    def add_schedule(self, wo, sid, interval, family, payload, paths, operation, first_run_at=None):
        if not isinstance(payload, dict):
            raise PolicyDenied("schedule payload must be a JSON object")
        reject_sensitive(payload)
        if not 3600 <= interval <= 30 * 86400:
            raise PolicyDenied("schedule interval must be 1h..30d")
        with self.db() as conn:
            order = self.active_order(conn, wo)
            if family != order["task_family"] or operation not in json.loads(order["operations"]):
                raise PolicyDenied("schedule outside work order")
            self.validate_paths(paths, json.loads(order["allowed_paths"]))
            due = parse(first_run_at) if first_run_at else now()
            if due >= parse(order["expires_at"]):
                raise PolicyDenied("schedule starts after work-order expiry")
            conn.execute(
                "INSERT INTO schedules VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                (sid, wo, order["project_id"], order["agent_id"], family,
                 json.dumps(payload, sort_keys=True), json.dumps(paths), operation,
                 interval, stamp(due), "active", stamp()),
            )
            self.event(conn, "local-operator-unverified", order["project_id"], "schedule.created",
                       sid, "accepted", {"interval_seconds": interval, "next_run_at": stamp(due),
                       "identity_verified": False}, wo)
        return {"id": sid, "status": "active", "next_run_at": stamp(due)}

    def tick_schedules(self, limit=50):
        made, expired = [], []
        current = now()
        with self.db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            rows = conn.execute(
                """SELECT s.*,w.status order_status,w.expires_at FROM schedules s
                JOIN work_orders w ON w.id=s.work_order_id
                WHERE s.status='active' AND s.next_run_at<=?
                ORDER BY s.next_run_at LIMIT ?""",
                (stamp(current), min(max(limit, 1), 200)),
            ).fetchall()
            for schedule in rows:
                if schedule["order_status"] != "active" or parse(schedule["expires_at"]) <= current:
                    conn.execute("UPDATE schedules SET status='expired' WHERE id=?", (schedule["id"],))
                    expired.append(schedule["id"])
                    self.event(conn, "scheduler", schedule["project_id"], "schedule.expired",
                               schedule["id"], "expired", {}, schedule["work_order_id"])
                    continue
                due = parse(schedule["next_run_at"])
                key = f"schedule:{schedule['id']}:{stamp(due)}"
                old = conn.execute("SELECT id FROM tasks WHERE idempotency_key=?", (key,)).fetchone()
                if old:
                    task_id = old["id"]
                else:
                    task_id, created = str(uuid.uuid4()), stamp()
                    conn.execute(
                        """INSERT INTO tasks(id,work_order_id,project_id,agent_id,task_family,payload,
                        idempotency_key,status,attempts,max_attempts,available_at,created_at,updated_at,
                        authorized_paths,authorized_operation) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (task_id, schedule["work_order_id"], schedule["project_id"], schedule["agent_id"],
                         schedule["task_family"], schedule["payload"], key, "queued", 0, 3,
                         created, created, created, schedule["paths"], schedule["operation"]),
                    )
                    made.append(task_id)
                    self.event(conn, "scheduler", schedule["project_id"], "schedule.dispatched",
                               task_id, "queued", {"schedule_id": schedule["id"],
                               "scheduled_for": stamp(due)}, schedule["work_order_id"], task_id)
                next_due = due + timedelta(seconds=schedule["interval_seconds"])
                status = "expired" if next_due >= parse(schedule["expires_at"]) else "active"
                conn.execute("UPDATE schedules SET next_run_at=?,status=? WHERE id=?",
                             (stamp(next_due), status, schedule["id"]))
        return {"created_task_ids": made, "expired_schedule_ids": expired, "created_count": len(made)}

    def claim(self, agent, lease_seconds=300):
        if not 30 <= lease_seconds <= 1800:
            raise PolicyDenied("lease must be 30..1800 seconds")
        current = now()
        with self.db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            expired = conn.execute(
                "SELECT * FROM tasks WHERE status='leased' AND lease_expires_at<=?", (stamp(current),)
            ).fetchall()
            for task in expired:
                status = "queued" if task["attempts"] < task["max_attempts"] else "dead_letter"
                conn.execute(
                    """UPDATE tasks SET status=?,lease_owner=NULL,lease_expires_at=NULL,
                    available_at=?,error='lease expired',updated_at=? WHERE id=? AND status='leased'""",
                    (status, stamp(current), stamp(current), task["id"]),
                )
                self.event(conn, "runtime", task["project_id"], "task.lease_expired",
                           task["id"], status, {"attempts": task["attempts"]},
                           task["work_order_id"], task["id"])
            row = conn.execute(
                """SELECT t.* FROM tasks t JOIN work_orders w ON w.id=t.work_order_id
                WHERE t.status='queued' AND t.available_at<=? AND t.agent_id=?
                AND w.status='active' AND w.starts_at<=? AND w.expires_at>?
                ORDER BY t.created_at LIMIT 1""",
                (stamp(current), agent, stamp(current), stamp(current)),
            ).fetchone()
            if not row:
                return None
            lease_until = stamp(current + timedelta(seconds=lease_seconds))
            changed = conn.execute(
                """UPDATE tasks SET status='leased',attempts=attempts+1,lease_owner=?,
                lease_expires_at=?,updated_at=? WHERE id=? AND status='queued'""",
                (agent, lease_until, stamp(current), row["id"]),
            )
            if changed.rowcount != 1:
                return None
            self.event(conn, agent, row["project_id"], "task.leased", row["id"], "accepted",
                       {"lease_expires_at": lease_until, "attempt": row["attempts"] + 1},
                       row["work_order_id"], row["id"])
            return {"id": row["id"], "work_order_id": row["work_order_id"],
                    "project_id": row["project_id"], "agent_id": row["agent_id"],
                    "task_family": row["task_family"], "payload": json.loads(row["payload"]),
                    "authorized_paths": json.loads(row["authorized_paths"]),
                    "authorized_operation": row["authorized_operation"],
                    "attempt": row["attempts"] + 1, "lease_expires_at": lease_until}

    def complete(self, task_id, agent, result):
        if not isinstance(result, dict):
            raise PolicyDenied("result must be a JSON object")
        reject_sensitive(result, "result")
        with self.db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
            if not row:
                raise NotFound(task_id)
            if row["status"] != "leased" or row["lease_owner"] != agent or not row["lease_expires_at"] or parse(row["lease_expires_at"]) <= now():
                raise PolicyDenied("agent does not hold a valid, unexpired lease")
            changed = conn.execute(
                """UPDATE tasks SET status='succeeded',result=?,lease_owner=NULL,
                lease_expires_at=NULL,updated_at=? WHERE id=? AND status='leased' AND lease_owner=?""",
                (json.dumps(result, sort_keys=True), stamp(), task_id, agent),
            )
            if changed.rowcount != 1:
                raise PolicyDenied("lease was lost before completion")
            self.event(conn, agent, row["project_id"], "task.completed", task_id, "succeeded",
                       {"result_keys": sorted(result.keys())}, row["work_order_id"], task_id)
        return {"id": task_id, "status": "succeeded"}

    def fail(self, task_id, agent, error, retry_delay=30):
        if not 1 <= retry_delay <= 3600:
            raise PolicyDenied("retry delay must be 1..3600 seconds")
        with self.db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
            if not row:
                raise NotFound(task_id)
            if row["status"] != "leased" or row["lease_owner"] != agent or not row["lease_expires_at"] or parse(row["lease_expires_at"]) <= now():
                raise PolicyDenied("agent does not hold a valid, unexpired lease")
            status = "queued" if row["attempts"] < row["max_attempts"] else "dead_letter"
            changed = conn.execute(
                """UPDATE tasks SET status=?,available_at=?,error=?,lease_owner=NULL,
                lease_expires_at=NULL,updated_at=? WHERE id=? AND status='leased' AND lease_owner=?""",
                (status, stamp(now() + timedelta(seconds=retry_delay)) if status == "queued" else stamp(),
                 str(error)[:1000], stamp(), task_id, agent),
            )
            if changed.rowcount != 1:
                raise PolicyDenied("lease was lost before failure transition")
            self.event(conn, agent, row["project_id"], "task.failed", task_id, status,
                       {"error": str(error)[:300], "attempts": row["attempts"]},
                       row["work_order_id"], task_id)
        return {"id": task_id, "status": status}

    def task(self, task_id):
        with self.db() as conn:
            row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
            if not row:
                raise NotFound(task_id)
            data = dict(row)
            for key in ("payload", "result", "authorized_paths"):
                data[key] = json.loads(data[key]) if data[key] else None
            return data

    def tasks(self, project=None):
        with self.db() as conn:
            sql = "SELECT id,project_id,agent_id,task_family,status,attempts,max_attempts,created_at FROM tasks"
            rows = conn.execute(sql + (" WHERE project_id=?" if project else "") + " ORDER BY created_at DESC",
                                (project,) if project else ()).fetchall()
            return [dict(row) for row in rows]

    def audit(self, limit=100):
        with self.db() as conn:
            return [dict(row) for row in conn.execute(
                "SELECT * FROM audit_events ORDER BY seq DESC LIMIT ?", (min(max(limit, 1), 1000),)
            )]

    def health(self):
        with self.db() as conn:
            counts = {row["status"]: row["n"] for row in
                      conn.execute("SELECT status,COUNT(*) n FROM tasks GROUP BY status")}
            active_orders = conn.execute(
                "SELECT COUNT(*) FROM work_orders WHERE status='active' AND expires_at>?", (stamp(),)
            ).fetchone()[0]
            schedules = conn.execute("SELECT COUNT(*) FROM schedules WHERE status='active'").fetchone()[0]
            events = conn.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0]
            return {"database": "ok", "active_work_orders": active_orders, "active_schedules": schedules,
                    "task_counts": counts, "audit_events": events, "executor_connected": False,
                    "scheduler_daemon_enabled": False, "external_side_effects_enabled": False,
                    "approval_identity_verified": False}
