# <Short Title>

```yaml
message_id: MSG-YYYYMMDD-NNN
run_id: YYYY-MM-DD-<slug>
from: reviewer
to: pm
type: <message_type>
status: sent
priority: normal
created_at: YYYY-MM-DD HH:MM
requires_response: false
```

## Body

Free-form markdown body. Point at artifacts by relative path within the run folder, e.g. `artifacts/review-report.md`.

---

**Filename convention:** `NN-<from>-to-<to>-<type>.md` where NN is the next sequential number after the highest existing message file (zero-padded to 2 digits).

**Message types Reviewer writes:**

- `review_result` — Reviewer → PM and Developer; body points at `artifacts/review-report.md`; status PASS or FAIL
- `fix_request` — Reviewer → Developer (copy PM); lists required fixes
- `clarification_needed` — Reviewer → PM; when the task packet itself is unclear or contradicted by the code
- `progress_update` — Reviewer → PM; only for unusually long reviews

**Header fields:**

- `message_id` — `MSG-YYYYMMDD-NNN`; NNN matches the filename sequence number
- `run_id` — the run folder name
- `from` / `to` — role names: `reviewer`, `pm`, `developer`
- `type` — one of the message types above
- `status` — `sent` when writing; `pass` or `fail` on review_result messages
- `priority` — `normal` for PASS; `high` for FAIL with required fixes
- `created_at` — local timestamp
- `requires_response` — `true` for FAIL and clarification_needed
