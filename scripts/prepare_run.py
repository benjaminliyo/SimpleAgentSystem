#!/usr/bin/env python3
"""Create a new run folder under <workspace>/runs/.

Usage:
    python prepare_run.py --task "fix login redirect"
    python prepare_run.py --task "fix login" --workspace "C:/custom/workspace"
    python prepare_run.py --task "fix login" --date 2026-06-30

Default workspace is <repo>/workspace, resolved relative to this script's location.
Prints a JSON payload with the created run folder path.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "task"


def default_workspace() -> Path:
    return (Path(__file__).resolve().parent.parent / "workspace").resolve()


def run_summary(task: str, run_name: str, created_at: str) -> str:
    return f"""# Run Summary

task: {task}
run_id: {run_name}
created_at: {created_at}
state: intake

## Phase Log

- {created_at} — run folder created (state: intake)
"""


def prepare_run(task: str, workspace: Path, date: str | None = None) -> dict:
    workspace = workspace.expanduser().resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    date_part = date or datetime.now().strftime("%Y-%m-%d")
    run_name = f"{date_part}-{slugify(task)}"
    run_dir = workspace / "runs" / run_name

    created: list[str] = []
    for sub in (run_dir, run_dir / "messages", run_dir / "artifacts"):
        if not sub.exists():
            sub.mkdir(parents=True)
            created.append(str(sub))

    index_path = run_dir / "messages.jsonl"
    if not index_path.exists():
        index_path.write_text("", encoding="utf-8")
        created.append(str(index_path))

    summary_path = run_dir / "run-summary.md"
    if not summary_path.exists():
        summary_path.write_text(
            run_summary(task, run_name, datetime.now().strftime("%Y-%m-%d %H:%M")),
            encoding="utf-8",
        )
        created.append(str(summary_path))

    return {
        "workspace": str(workspace),
        "run_dir": str(run_dir),
        "run_id": run_name,
        "created": created,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--task", required=True, help="Short task description; becomes the slug in the run id.")
    parser.add_argument(
        "--workspace",
        default=None,
        help="Workspace folder containing runs/. Defaults to <repo>/workspace next to this script.",
    )
    parser.add_argument("--date", default=None, help="Override the date portion of the run id (YYYY-MM-DD).")

    args = parser.parse_args(argv)
    workspace = Path(args.workspace) if args.workspace else default_workspace()

    try:
        payload = prepare_run(args.task, workspace, args.date)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
