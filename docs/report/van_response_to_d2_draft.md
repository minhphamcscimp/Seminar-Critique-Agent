# G7 Response to D2 feedback (draft, Van)

Status: **draft.** The instructor's feedback (D1 pitch, approval email, D2 session
28/10) is **not in the repo**. Rows below map each change we made to the risk it
answers; the column "Feedback + source" must be filled with the instructor's exact
words before export to `G7-Response-to-D2.pdf`. Rows with `[FEEDBACK?]` need
confirmation that the instructor raised the point; drop them otherwise.
Every "Done" row points to a report section and a commit or log.

| ID | Feedback + source | Action (or reason not changed) | Where + evidence | Status |
|---|---|---|---|---|
| D2-01 | [FEEDBACK?] Proposal had 4 topics; D3 covers 2 | Kept 2 topics (*self-improvement-reflection*, *tool-use-mcp*) and 10 papers to deliver a complete, evaluated system within D3. Effect: results do not generalize to the 2 dropped topics (stated in Section 7) | Report Sec. 1 Scope, Sec. 7; `data/papers.md` | Not changed, reason given |
| D2-02 | [FEEDBACK?] 9 tasks too few for a reliable evaluation | Task set 9 -> 25, every paper covered by 2-3 tasks | Sec. 5.2; `eval/tasks/`, `TASKS.md`; commits `187838f`, `778175f` | Done |
| D2-03 | [FEEDBACK?] B and C had identical scores on 9/9 tasks: reflection shows no effect | Found that in D2 the tool looked up the task topic and always returned `found: false`, so reflection had no evidence. Lookup now by benchmark + metric; 31 records, 23/25 tasks get evidence; reflection calls and changes are measured (R4 columns) | Sec. 3 R4, Sec. 4, Sec. 5; `orchestrator.py::_lookup_benchmarks`; commit `012a6c5`; demo trace `docs/examples/demo_C_huang_intrinsic_d3freeze.jsonl` (reflection changed the draft in round 1) | Done; effect on score [TBD official run] |
| D2-04 | [FEEDBACK?] Phrase-match score misses paraphrases | Added an LLM judge for semantic key-point coverage and 15 human-rated cases with Cohen's kappa | Sec. 5.4; `eval/judge.md`; commits `0cf10d2`, `cdf6541`; R5 re-run `eval/results/r5_analysis.md` | Done; agreement [TBD] |
| D2-05 | [FEEDBACK?] B lost to A on 3 tasks | Re-ran the 3 tasks live and traced the key points: B paraphrases them ("verbal feedback instead of weight updates"), the judge finds all key points for B | Sec. 5 error analysis; `eval/results/r5_analysis.md`, `docs/examples/r5/`; commit `9b253b0` | Done |
| D2-06 | [FEEDBACK?] No SD, cost or latency per task | Summary reports success rate, mean +/- SD over runs and repeats, cost and latency per task, paired differences | Sec. 5.5; `eval/summarize.py`; commit `98b1614` | Done |
| D2-07 | [FEEDBACK?] Traces cannot be joined with results | JSONL trace per run with `run_id`, shared by `results.csv` and the audit log | Sec. 4; `seminar_critique/trace_log.py`; commits `8cfe30e`, `2a223fb` | Done |
| D2-08 | [FEEDBACK?] Robustness (timeout, retry, bad output) not shown | Timeouts (LLM 120 s, tool 10 s), at most 4 retries, malformed output retried once then marked as error | Sec. 4; `tests/test_llm.py`; commit `8cfe30e` | Done |
| D2-09 | [FEEDBACK?] Security tested only by design | 16 attack cases (direct and indirect, 3 entry points), harness, audit log of every tool call | Sec. 6; `seminar_critique/security/attacks/cases.json`, `run_attacks.py`; commits `691ac68`, `cabc681` | Done; results [TBD Tin] |
| D2-10 | [FEEDBACK?] Reproducibility | Pinned dependencies, clean checkout on Windows and Linux, one command per table | Sec. 4, README; `docs/repro_check.md` | Done |
| D2-11 | [FEEDBACK] ... | ... | ... | ... |

Rules (from the plan): no row says only "fixed"; an unchanged row gives the reason
and its effect on the conclusions.
