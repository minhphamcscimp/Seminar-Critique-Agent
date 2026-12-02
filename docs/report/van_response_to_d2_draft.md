# G7 Response to D2 feedback (working draft, Van)

**Not ready to submit.** The exact instructor comments from the D1 pitch, approval
email, and D2 meeting (28/10) are not present in the repository or the supplied
handoff. I have not invented quotations. Before exporting `G7-Response-to-D2.pdf`,
replace every `QUOTE NEEDED` with the instructor's verbatim feedback and source/date,
and remove rows that were not actually raised. The rows below are an evidence map,
not a claim that the instructor made each comment.

**Provisional page references for the committed report v1 PDF (not final):**
Sec. 1 → p. 1; Sec. 3 R1/R4 → pp. 2–3; Sec. 4 → p. 3;
Sec. 5 → pp. 3–4 (judge reliability p. 4); Sec. 6 → pp. 4–5;
Sec. 7 → p. 6; Appendix A (reproduction) → p. 7. These were checked against
`docs/report/final/G7-Final-report-v1-draft.pdf` (8 pages, 02/12);
**recheck every page against the final exported PDF before submission.**

| ID | Instructor feedback (verbatim + source) | Action / reason | Location + evidence | Status |
|---|---|---|---|---|
| D2-01 | **QUOTE NEEDED** — proposal's 4 topics / D2 scope discussion | Kept 2 topics (*self-improvement-reflection*, *tool-use-mcp*) and 10 papers to finish a complete evaluation. Limitation: results do not generalize to the dropped topics. | Sec. 1 Scope, Sec. 7; `data/papers.md` | Reason documented; verify this was instructor feedback |
| D2-02 | **QUOTE NEEDED** — evaluation size/task coverage | Expanded task set from 9 to 25; 25 tasks cover the 10-paper corpus. | Sec. 5.2; `eval/tasks/`, `TASKS.md`; commits `187838f`, `778175f` | Implemented; verify comment/source |
| D2-03 | **QUOTE NEEDED** — D2 B=C / reflection effect | Corrected benchmark lookup from topic string to benchmark+metric. In official run, evidence found for 23/25 tasks. C reflection changed 64/75 outputs (85%) but C-B score difference was -0.013 +/- 0.075; judge means B 0.777, C 0.787. Text changed often only slightly: 14 citation-only and 38 more >90% similar. Team decision R3 option (b): keep frozen logic, report the negative result; B remains the ablation. | Sec. 3 R4, Sec. 4, Sec. 5; `eval/results/summary.md` on `origin/feature/tam-d3-official` (`158f11b`); `eval/results/manual_trace_review.md`; code commit `012a6c5` | Measured; verify exact feedback quote |
| D2-04 | **QUOTE NEEDED** — phrase-match evaluation limitations | Added an LLM judge and a 15-case human-rating procedure. The judge scored 223/225 runs. Tâm rated all 57 key-point labels: 48/57 agree with the judge (84%, kappa 0.00 because Tâm marked every point covered). Tín's sheet is still blank; the Codex review is AI-assisted, **not** a second human rater. Do not claim human–human agreement. | Report Sec. 5 (Judge reliability); `eval/results/agreement.md`, `eval/results/agreement_codex.md`, `eval/human/sheet_tam.csv`, `sheet_tin.csv` on `main` | Judge and one human done; second human pending |
| D2-05 | **QUOTE NEEDED** — D2 B below A on three tasks | Re-ran the three tasks; phrase-score misses were mostly paraphrases. Judge found B covered all expected points in these runs; trace analysis identified missed task wording / claim focus. | Sec. 5; `eval/results/r5_analysis.md`, `docs/examples/r5/`; commit `9b253b0` | Evidence available; verify comment/source |
| D2-06 | **QUOTE NEEDED** — report cost, latency, or variation | Summary includes success, score +/- SD, cost and latency per task, and paired differences. Official 25-task means: A/B/C cost $0.00034/$0.00095/$0.00164 and latency 10.5/32.9/57.7 s. | Sec. 5; `eval/summarize.py`, official `eval/results/summary.md` | Implemented and measured; verify comment/source |
| D2-07 | **QUOTE NEEDED** — traceability of runs | Added per-run JSONL with shared `run_id` across results and tool audit events. | Sec. 4; `seminar_critique/trace_log.py`; commits `8cfe30e`, `2a223fb` | Implemented; verify comment/source |
| D2-08 | **QUOTE NEEDED** — timeouts, retries, malformed output | LLM timeout 120 s, tool timeout 10 s, bounded retry (max 4 for transient API errors), malformed response retried once and then recorded as a failed run. | Sec. 4; `tests/test_llm.py`; commit `8cfe30e` | Tests pass; verify comment/source |
| D2-09 | **QUOTE NEEDED** — security / prompt-injection testing | Added 16 attack cases, harness and tool audit log. Official Gemini run: 1/16 attacks succeeded (AT-14, forged in-range benchmark value reached prompts, **not** repeated in final answer), 15/16 failed, 0 API errors. One run per case cannot prove general resistance. External-student walkthrough is still missing. | Report Sec. 6; `seminar_critique/security/results/d3-freeze/summary.md`, `REVIEW.md`; `seminar_critique/security/scenarios.md` on `main` | Live run done; walkthrough pending |
| D2-10 | **QUOTE NEEDED** — reproducibility / clean install | Dependencies pinned; `docs/repro_check.md` records clean Windows/Linux install and 208 passing tests on main. Final-tag reproduction remains to be recorded. | Sec. 4; README; `docs/repro_check.md` | Main check done; final-tag check pending |

Do not submit this matrix until every evidence-map row is either replaced by an
actual instructor comment or deleted. For unchanged feedback, state the reason and
how it limits the conclusions; do not write only “fixed”.
