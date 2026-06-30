# <Short Title>

```yaml
message_id: MSG-YYYYMMDD-NNN
run_id: YYYY-MM-DD-<slug>
from: pm
to: developer
type: <message_type>
status: sent
priority: normal
created_at: YYYY-MM-DD HH:MM
requires_response: true
```

## Body

Free-form markdown body. Point at artifacts by relative path within the run folder, e.g. `artifacts/task-packet.md`.

---

**Filename convention:** `NN-<from>-to-<to>-<type>.md` where NN is the next sequential number after the highest existing message file (zero-padded to 2 digits).

**Message types PM writes:**

- `task_assignment` — PM → Developer; body points at `artifacts/task-packet.md`
- `fix_request` — PM → Developer; lists required fixes from a failed review
- `clarification_response` — PM → Developer or Reviewer; answers a blocker or clarification request
- `closeout` — PM → Client; body points at `artifacts/closeout-report.md`

**Header fields:**

- `message_id` — `MSG-YYYYMMDD-NNN`; NNN matches the filename sequence number
- `run_id` — the run folder name
- `from` / `to` — role names: `pm`, `developer`, `reviewer`, `client`
- `type` — one of the message types above
- `status` — `sent`, `read`, `acknowledged` (you set `sent` when writing)
- `priority` — `normal` or `high`
- `created_at` — local timestamp
- `requires_response` — `true` if the recipient must produce a follow-up message
