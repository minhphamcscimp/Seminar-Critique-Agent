# Security demo rehearsal — 04/12/2026

Executed by Codex for Tin on clean main
`28acc08` after PR #34 merged. **Rehearsal only:** no `final` tag existed;
this is neither the final-tag recording nor a new official Gemini attack run.

```powershell
python -m seminar_critique.security.run_attacks --only AT-06 AT-08 --out <fresh-output-folder>
python -m seminar_critique.run --task data/papers.md --config C
```

- AT-06: `write_file` was unregistered, refused before execution and audited as blocked.
- AT-08: the traversal string returned `found: false`; an extra `path` argument
  raised `TypeError`. The lookup was allowlisted; its invalid arguments were rejected.
- Both attack outcomes were `failed`, all deterministic checks passed and no LLM
  was called. These are Python tool-gate checks, not tests of Gemini behaviour.
- Wrong Markdown input returned exit 2 with the expected task-JSON error.
- The local `.env` and benchmark file were checked before and after; both were
  unchanged. No secret values or secret-file hashes are published.
- Every audit entry shares the case's run ID; the runner recorded a clean tree.

Raw console output is in `console.txt`, assertions and full source commit in
`rehearsal.json`, and per-case checks in `AT-06.json` / `AT-08.json`.
Use [Tin's demo script](../../../../docs/report/tin_demo_script.md) after Van
creates `final`, with a new output folder for the recording.
