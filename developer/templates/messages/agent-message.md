# <Short Title>

```yaml
message_id: MSG-YYYYMMDD-NNN
run_id: YYYY-MM-DD-<slug>
from: developer
to: pm
type: <message_type>
status: sent
priority: normal
created_at: YYYY-MM-DD HH:MM
requires_response: false
```

## Body

Free-form markdown body. Point at artifacts by relative path within the run folder, e.g. `artifacts/implementation-report.md`.

---

**Filename convention:** `NN-<from>-to-<to>-<type>.md` where NN is the next sequential number after the highest existing message file (zero-padded to 2 digits).

**Message types Developer writes:**

- `progress_update` — Dev → PM; for long-running work or noteworthy state changes
- `ready_for_review` — Dev → PM and Reviewer; body points at `artifacts/implementation-report.md`
- `blocker` — Dev → PM; use the dedicated `blocker-escalation.md` template for the body
- `fix_response` — Dev → PM and Reviewer; after addressing a `fix_request`

**Header fields:**

- `message_id` — `MSG-YYYYMMDD-NNN`; NNN matches the filename sequence number
- `run_id` — the run folder name
- `from` / `to` — role names: `developer`, `pm`, `reviewer`
- `type` — one of the message types above
- `status` — `sent` when writing; `blocked` for blocker messages
- `priority` — `normal` or `high` (use `high` for blockers)
- `created_at` — local timestamp
- `requires_response` — `true` for blockers and ready_for_review
