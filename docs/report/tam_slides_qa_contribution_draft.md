# Tam: slides, Q&A, contribution and AI-use (draft)

Draft for Tam's own deliverables. Numbers come from the official run (30/11, `eval/results/summary.md`);
[JUDGE 01/12] and [AGREEMENT] are filled after the judge finishes and the human ratings are in.

## 1. Slides (2-3, Tam's 6-minute part: evaluation, ablation, cost/latency, changes, limits)

Numbers from the official run 30/11 (`eval/results/summary.md`). Judge numbers cover 15/25 tasks
until the rest is judged on 01/12 ([JUDGE 01/12]).

**Slide 1: How we evaluate.**
- 25 tasks, 2 topics, 10 papers (each >= 2 tasks); A/B/C x 3 repeats = 225 runs, gemini-3.1-flash-lite, temperature 0.
- A = 1 call; B = 3 agents + GraphRAG + benchmark tool; C = B + reflection (external evidence only, max 2 rounds).
- Two scores: phrase match (deterministic) and LLM judge (semantic); 15 cases rated by 2 humans.

**Slide 2: Results (table).**

| | Success | Score (phrase) | Judge | Cost / task | Latency / task |
|---|---|---|---|---|---|
| A | 0.79 | 0.58 +/- 0.23 | 1.00 | 0.00034 USD | 10.5 s |
| B | 0.45 | 0.40 +/- 0.28 | 0.83 | 0.00095 USD | 32.9 s |
| C | 0.48 | 0.38 +/- 0.26 | 0.85 | 0.00164 USD | 57.7 s |

One sentence: "The pipeline does not beat one call: B < A on 18/25 tasks at 2.8x the cost;
reflection changes 85% of answers but not the score (C - B = -0.01 +/- 0.08)."

**Slide 3: Why, and limits.**
- B/C critique the paper along the rubric, not the task's claim: A mentions the claim in 75/75 runs,
  B in 30/73; B criticises "the summary" in 44/73 runs (10 traces read + counted on all runs).
- Reflection: 64/75 answers changed, 52 of them only citations or small rewording.
- 45% of phrase misses are paraphrases (judge says covered); judge is lenient (passes every run).
- Class scale: about 0.05 USD and 31 min per week for 32 critiques (estimate); free tier = about
  100 critiques/day.
- Limits: 25 tasks, 2 topics, 1 model; judge = same model; kappa [AGREEMENT].

## 2. Likely questions and answers (with evidence)

| Question | Answer | Evidence |
|---|---|---|
| Why is C not better than B? | Reflection may only use external evidence; the tool returns records for few tasks, and the loop stops when the evidence changes nothing. Measured: reflection changed 64/75 answers, mostly adding citations; C - B = -0.013 +/- 0.075 on the phrase score. | `summary.md` Reflection (R4) table, `eval/results/r5_analysis.md` |
| Why trust the LLM judge? | It only checks the listed key points, blind to the config; it is lenient (passes every judged run), so we report its mean score; agreement with two humans on 15 cases: kappa [AGREEMENT]. | `eval/judge.md`, `eval/results/agreement.md` |
| Why did B score below A in D2? | Phrase-match artefact: B paraphrases; judge says B covers all key points on those 3 tasks. | `eval/results/r5_analysis.md`, `docs/examples/r5/` |
| Is the difference significant? | We report mean +/- SD and paired per-task differences; we make no claim when the difference is within one SD. | `summary.md` Paired differences |
| Where do the tasks come from? | Written from cited sections of the 10 corpus papers (field `source`). | `eval/tasks/*.json`, `eval/TASKS.md` |
| Could the model have memorised the papers? | Possible; A (no retrieval) is the control, and tasks ask to critique a claim, not to recall. | Section 5.8 |
| How long and how much for the whole class? | Measured per critique, scaled to 32 students/week (estimate, marked as such). | `run_info.md`, Section 5.9 |
| Why temperature 0 and only 3 repeats? | Same setting for all configs; repeats measure run-to-run noise ("SD over repeats"). | `summary.md` |
| Why does the pipeline lose to one call? | It critiques the paper along the 5 rubric axes and loses the task's specific claim; A answers the claim. Fix (claim in the Critic prompt) is future work after the freeze. | `eval/results/manual_trace_review.md`, `docs/examples/official/` |
| Can the results be reproduced? | `python -m eval.summarize` rebuilds the tables from the committed CSVs; `python -m eval.official` re-runs live on the tag. | `eval/README.md` |

## 3. Contribution row (form section 5)

| Member | Responsibility | Real outputs | Evidence | Proposed share |
|---|---|---|---|---|
| Tam | Evaluation (`eval/`), report Sections 5 and 7 | 25-task set; runner with error/retry/R4/R1 columns; summary with SD and paired differences; LLM judge; human-agreement tooling; R5 analysis; official run (225 runs); error analysis with 10 traces read | PR #16, branch `feature/tam-d3-official`, `eval/results/` | [TBD, agreed by the group] |

## 4. AI-use statement (Tam) - to complete honestly

- **Tool:** Claude (Anthropic), used through Claude Code, Nov 2026.
- **Used for:** writing and testing code in `eval/` (runner, summarize, judge, agreement,
  error analysis, official run), drafting the 16 new tasks from paper chunks, running the
  live trial, the R5 analysis and the official run (including the resume after the quota stops),
  a first reading and classification of the 10 traces in `manual_trace_review.md`, and drafting
  Sections 5 and 7, the slides and this Q&A. D3 commits written with AI help carry a
  `Co-Authored-By: Claude` line.
- **What Tam checked personally:** [TBD: e.g. read each task against its cited paper
  section; reran the tests; read the R5 traces; checked the numbers in the report against
  `results.csv`]. Write only what was actually checked.
