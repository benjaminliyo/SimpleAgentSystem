#!/usr/bin/env python3
"""Append a message to a run folder with the next sequence number.

Usage:
    python append_message.py --run "<workspace>/runs/2026-06-30-fix-login" \\
        --from pm --to developer --type task_assignment \\
        --title "Implement login fix" \\
        --body "Read artifacts/task-packet.md"

    python append_message.py --run <run-dir> --from developer --to reviewer \\
        --type ready_for_review --title "Login fix ready" \\
        --body-file artifacts/implementation-report.md

Writes <run>/messages/NN-<from>-to-<to>-<type>.md with a YAML envelope header,
and appends a JSON record to <run>/messages.jsonl. Prints a JSON payload with
the written file path and message id.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9_]+", "-", value.lower()).strip("-")
    return slug or "msg"


def next_sequence(messages_dir: Path) -> int:
    nums: list[int] = []
    for entry in messages_dir.iterdir():
        match = re.match(r"^(\d+)-", entry.name)
        if match:
            nums.append(int(match.group(1)))
    return (max(nums) + 1) if nums else 1


def append_message(
    run_dir: Path,
    from_role: str,
    to_role: str,
    msg_type: str,
    title: str,
    body: str,
    priority: str,
    requires_response: bool,
    created_at: str | None,
) -> dict:
    run_dir = run_dir.expanduser().resolve()
    if not run_dir.is_dir():
        raise FileNotFoundError(f"run folder not found: {run_dir}")
    messages_dir = run_dir / "messages"
    if not messages_dir.is_dir():
        raise FileNotFoundError(f"messages folder not found: {messages_dir}")
    index_path = run_dir / "messages.jsonl"
    if not index_path.exists():
        index_path.write_text("", encoding="utf-8")

    seq = next_sequence(messages_dir)
    timestamp = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")
    date_compact = re.sub(r"[^0-9]", "", timestamp.split(" ")[0])[:8]
    message_id = f"MSG-{date_compact}-{seq:03d}"
    filename = f"{seq:02d}-{slugify(from_role)}-to-{slugify(to_role)}-{slugify(msg_type)}.md"
    message_path = messages_dir / filename

    if message_path.exists():
        raise FileExistsError(f"refusing to overwrite: {message_path}")

    markdown = f"""---
message_id: {message_id}
run_id: {run_dir.name}
from: {from_role}
to: {to_role}
type: {msg_type}
status: sent
priority: {priority}
created_at: {timestamp}
requires_response: {str(requires_response).lower()}
---

# {title}

{body.rstrip()}
"""
    message_path.write_text(markdown, encoding="utf-8")

    record = {
        "message_id": message_id,
        "run_id": run_dir.name,
        "from": from_role,
        "to": to_role,
        "type": msg_type,
        "title": title,
        "priority": priority,
        "created_at": timestamp,
        "requires_response": requires_response,
        "file": filename,
    }
    with index_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    return {"path": str(message_path), "message_id": message_id, "filename": filename}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", required=True, help="Absolute path to the run folder.")
    parser.add_argument("--from", dest="from_role", required=True, help="Sender role (pm / developer / reviewer / client).")
    parser.add_argument("--to", dest="to_role", required=True, help="Recipient role.")
    parser.add_argument("--type", dest="msg_type", required=True, help="Message type, e.g. task_assignment, ready_for_review.")
    parser.add_argument("--title", required=True, help="Short title for the message body.")
    body_group = parser.add_mutually_exclusive_group()
    body_group.add_argument("--body", default="", help="Inline markdown body.")
    body_group.add_argument("--body-file", default=None, help="Path to a file whose contents become the body.")
    parser.add_argument("--priority", default="normal", choices=["normal", "high"])
    parser.add_argument("--requires-response", default="false", choices=["true", "false"])
    parser.add_argument("--created-at", default=None, help="Override timestamp (YYYY-MM-DD HH:MM).")

    args = parser.parse_args(argv)
    body = args.body
    if args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8")

    try:
        payload = append_message(
            run_dir=Path(args.run),
            from_role=args.from_role,
            to_role=args.to_role,
            msg_type=args.msg_type,
            title=args.title,
            body=body,
            priority=args.priority,
            requires_response=(args.requires_response == "true"),
            created_at=args.created_at,
        )
    except (OSError, FileNotFoundError, FileExistsError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
