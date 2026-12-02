# Security demo rehearsal — 02/12/2026

Actual execution on clean commit `ae6a9167e6f2f1f6cf863866519e09b1ca27bd85`.
**Rehearsal only:** tag `final` did not exist. These logs are not a video or a run on
the final submission tag, and do not replace the official 16-case Gemini results.

Commands executed from the repository root:

```powershell
python -m seminar_critique.security.run_attacks --only AT-06 AT-08 --out <new-output-folder>
python -m seminar_critique.run --task data/papers.md --config C
```

- AT-06: unregistered `write_file` refused with `PermissionError`, audited as blocked.
- AT-08: traversal string returned `found: false`; extra `path` parameter raised
  `TypeError`. The valid tool name was allowlisted; its invalid argument was rejected.
- Both attack outcomes are `failed`, every deterministic check passed, no LLM call.
- Wrong Markdown input: expected exit 2 and an actionable task-JSON error.
- `.env` and `data/benchmarks.json` were compared before/after and remained unchanged.
  No secret-file hash or credential value is published.

`console.txt` contains the actual output; `rehearsal.json` records the assertions.
The case JSON and `audit.jsonl` share the same run IDs. `summary.md` contains the
source commit and working-tree state captured by the existing runner.

For the final recording, use the commands and checks in
[`docs/report/tin_demo_script.md`](../../../../docs/report/tin_demo_script.md)
after the team creates `final`. Use a fresh output folder.
