# Cross-read: Tin's Sections 2, 3 R2, 6 (reader: Tam, 30/11)

File read: `docs/report/tin_sections_2_3r2_6_draft.md` on `main` `5adc017`. Checked against the
official eval run (`eval/results/`, 30/11) and the code. Comments only; Tin decides and edits.
Drafted with AI help (Claude Code); Tam to confirm before sending.

## Consistent with the eval (no change needed)

- R2: "31 records from 8 corpus papers; evidence for 23/25 eval tasks" matches `summary.md`
  (Benchmark tool evidence: B and C find records for 23/25 tasks).
- 6.3: the audit `run_id` equals the `results.csv` `run_id`. Checked on
  `gorilla-api-domain-B-r0`: its `lookup_benchmark` lines in `traces/audit.jsonl` carry that id.
- Section 2, Huang et al. row ("motivates our ablation B vs C") fits the result: C - B is within
  one SD (Section 5.5).

## Suggested changes

1. **Gap paragraph (Section 2).** It can now cite the measured result: reflection changed 64/75
   C answers, but mostly by adding citations, and C - B = +0.017 +/- 0.099 on the judge score
   (Section 5.5, 5.7). This supports "none measures whether evidence-grounded reflection changes a
   rubric-based critique" with our own number.
2. **R2 (Section 3).** Add the measured use: 3.7 records found per B/C run on average
   (`summary.md`). Optional: one line noting that a found record can belong to a related method
   rather than the paper under critique (seen in the demo trace and in
   `self-refine-feedback-C-r0`, where reflection only adds "(Madaan et al. 2023, Table 1)").
3. **6.4 residual risk 2 (AT-14).** The eval shows the same weakness without an attacker:
   reflection cites benchmark numbers as evidence even when they do not contradict the draft
   (`eval/results/manual_trace_review.md`). Worth one sentence linking 6.4 and 5.7.
4. **6.3 audit example.** `traces/audit.jsonl` is not committed (`traces/` is git-ignored). If the
   report cites audit lines as evidence, commit an excerpt (for example under
   `seminar_critique/security/results/d3-freeze/`). Note: runs re-run on 30/11 after the
   parallel-runner incident have two sets of audit lines with the same `run_id` (see
   `eval/results/run_info.md`); pick lines from a run of 29/11 or mention it.
5. **6.2 model.** `[TBD: model]` = `gemini-3.1-flash-lite`, temperature 0, same as the eval.
6. **Still open on Tin's side** (not checked here): attack results (`[TBD]` rows; no
   `seminar_critique/security/results/d3-freeze/` on `main` yet) and the three `[VERIFY]` papers.
