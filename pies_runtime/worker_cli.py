"""Command-line entry point for one local PIES worker iteration."""
import argparse
import json
from .runtime import PIESRuntime
from .worker import LocalWorker


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pies-worker")
    parser.add_argument("--db", default=".pies/runtime.sqlite3")
    parser.add_argument("--agent-id", required=True)
    parser.add_argument("--project-root", default=".")
    args = parser.parse_args(argv)
    worker = LocalWorker(PIESRuntime(args.db), args.agent_id, args.project_root)
    print(json.dumps(worker.run_once(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
