# SimpleAgentSystem

A portable, zero-install multi-agent system for **PM → Developer → Reviewer** workflows on any coding agent that loads instructions from `AGENTS.md` (Codex, Claude Code, Cursor, etc.).

No skills, no plugins, no agent registration. Just three folders with `AGENTS.md` files, a shared workspace, and two optional helper scripts.

For the full-featured version with skill registration and subagent spawning, see [MultiAgentSystem](https://github.com/benjaminliyo/MultiAgentSystem) (separate repo).

---

## What's in the box

```
SimpleAgentSystem/
├── AGENTS.md    ← setup instructions for a coding agent opened at the repo root
├── pm/           ← Codex/Claude project: PM role
├── developer/    ← Codex/Claude project: Developer role
├── reviewer/    ← Codex/Claude project: Reviewer role
├── workspace/   ← shared; PM/Dev/Reviewer all read and write here
│   └── runs/    ← one folder per task: messages/ + artifacts/
└── scripts/     ← optional helpers; the protocol works without them
    ├── prepare_run.py
    └── append_message.py
```

The three roles run as **three separate conversations** that the human drives. They never call each other. Communication is entirely file-based, in `workspace/runs/<run-id>/`.

**Workspace vs target project:** `workspace/` is just the team's filing cabinet — task packets, messages, reports. The actual code the team modifies lives somewhere else on disk (your real project repo). Developer and Reviewer read, write, and run commands in that target project freely; the workspace folder is not a sandbox.

---

## Setup

One-time:

1. Clone this repo to your local machine.
2. (Recommended) Pin `pm/`, `developer/`, `reviewer/` as three separate projects in your coding agent.
3. (Optional) If your coding agent supports skills, open a conversation at the **repo root** and ask it to complete setup. The root `AGENTS.md` instructs it to configure role-appropriate skills for each role folder (e.g. brainstorming/planning for PM, TDD/debugging for Developer, verification for Reviewer) and to keep broad do-everything skill packs out of individual roles.

That's it. The `workspace/runs/` folder starts empty and fills up as you run tasks.

**Requirements:** Python 3.9+ if you want to use the helper scripts. The protocol degrades gracefully to direct file writes if Python isn't available.

---

## Usage

### Step 1 — PM intake

Open a conversation in the `pm/` project. Paste:

```
<Write your request or start a discussion>
```

PM will:
- ask clarification questions if needed
- create `workspace/runs/<date>-<slug>/`
- save `artifacts/task-packet.md` (acceptance criteria cover every client request 1:1 — they double as the Reviewer's request-coverage list)
- write a `task_assignment` message in `messages/`
- tell you the **Run ID** and to switch to the Developer conversation

### Step 2 — Developer implementation

Open a conversation in the `developer/` project. Paste:

```
Run ID: <id-from-pm>
Implement the plan.
```

Developer will:
- read the task packet and all prior messages
- implement against the target project
- run verification
- save `artifacts/implementation-report.md` (includes an **Implementation Checklist** — every criterion and feature built, with how to exercise it and verification evidence)
- write a `ready_for_review` message
- tell you to switch to the Reviewer conversation

### Step 3 — Reviewer check

Open a conversation in the `reviewer/` project. Paste:

```
Run ID: <same-id>
Ready for review.
```

Reviewer will:
- read the task packet, implementation report, and message history
- inspect the diff in the target project
- verify **both lists** item by item — acceptance criteria from PM, Implementation Checklist from Developer — accepting the Developer's concrete evidence where checkable, independently exercising what's core, risky, or weakly evidenced
- save `artifacts/review-report.md` with PASS or FAIL
- write a `review_result` message
- tell you what to do next

### Step 4 — PM closeout (or fix loop)

Return to the PM conversation. Paste:

```
Run ID: <same-id>
```

PM reads the review result and either:
- writes a `closeout` message and `artifacts/closeout-report.md` (on PASS)
- writes a `fix_request` for the Developer (on FAIL — go back to step 2)

---

## Custom workspace location

By default the workspace is `<repo>/workspace/`. If you want it elsewhere (shared drive, OneDrive, separate disk), add a line to your first message in each role conversation:

```
Workspace: C:\path\to\your\workspace
```

The roles will use that absolute path for the whole conversation. You'll need to pass the same path to each of the three roles for that task.

---

## Helper scripts

Both are optional. Each role's `AGENTS.md` includes a prose fallback that uses only file read/write.

**Create a run folder:**

```
python scripts/prepare_run.py --task "fix login redirect"
```

Prints the absolute `run_dir` and `run_id`.

**Append a message:**

```
python scripts/append_message.py --run "<run-dir>" \
  --from pm --to developer --type task_assignment \
  --title "Implement login fix" --body "See artifacts/task-packet.md"
```

Use `--body-file <path>` for long bodies. Prints the written file path and message id.

---

## Communication protocol at a glance

Every inter-role handoff is a markdown file in `runs/<id>/messages/` with this shape:

```markdown
---
message_id: MSG-YYYYMMDD-NNN
run_id: YYYY-MM-DD-<slug>
from: pm
to: developer
type: task_assignment
status: sent
priority: normal
created_at: YYYY-MM-DD HH:MM
requires_response: true
---

# <Short title>

<free-form markdown body, may point at artifacts/...>
```

Filename: `NN-<from>-to-<to>-<type>.md` (e.g. `01-pm-to-developer-task_assignment.md`), where `NN` is the next sequential number.

Artifacts (task packet, implementation report, review report, closeout) live alongside messages at `runs/<id>/artifacts/`.

---

## Why this exists

Built for restricted environments (work devices with admin-disabled plugins, skills, or agent features) where the full multi-agent system can't run. The portable version is intentionally limited to:

- **basic file read/write** — no skill registration, no subagent spawning, no slash commands, no platform-specific harness wiring
- **optional Python helpers** — for convenience only; the protocol works without them
- **`AGENTS.md` as the only instruction surface** — loaded by every modern coding agent at the highest-priority context layer

If your environment supports more, use the full-featured version instead.
