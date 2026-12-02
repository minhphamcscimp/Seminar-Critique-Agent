# Draft: Section 5 Evaluation and Section 7 Limitations (Tam)

Status: **filled from the official run (30/11), judge complete (223/223 runs).** Sources:
`eval/results/summary.md`, `judge.csv`, `run_info.md`, `error_analysis.md`, `manual_trace_review.md`.
Still open: `[AGREEMENT]` (kappa, after Tam and Tin fill `eval/human/sheet_*.csv`) and one
`[TBD Tam]` in 5.2.

Target length: 1.75 + 0.4 pages. Numbers marked *D2* are from the D2 run (9 tasks).

---

## 5 Evaluation

### 5.1 Questions

- **Q1 (system vs baseline).** Does the multi-agent pipeline with retrieval and the
  benchmark tool (B) produce critiques that cover more of the expected points than one
  LLM call (A), and at what extra cost and latency?
- **Q2 (reflection).** Does a reflection loop that may only use external evidence (C)
  change or improve B's critiques?
- **Q3 (measurement).** Does the automatic score agree with human judgment?

### 5.2 Task set

The set has 25 critique tasks over the two topics kept from D2: 13 *self-improvement-reflection*
and 12 *tool-use-mcp*. Together they cover all 10 papers of the corpus, each with 2-3 tasks.
Each task states an over-reaching claim about one paper. It lists 3-5 key points a good critique
should make, taken from a cited section of that paper (field `source`). Difficulty is 8 easy,
10 medium and 7 hard. Retrieval returns a chunk of the paper under critique in the top-5 for
25/25 tasks. The benchmark tool has at least one record for 23/25 tasks. The 2 Kamoi survey
tasks have none, because the survey has no results table of its own. The team wrote the
tasks from the papers. [TBD Tam: checked against the "Key defense points" of the seminar
handout?]

### 5.3 Configurations and hypotheses

| Config | Changes vs previous | LLM calls per task (measured) |
|---|---|---|
| A | one LLM call, no pipeline | 1 |
| B | Summarizer -> Critic -> Synthesizer, with GraphRAG retrieval and the read-only benchmark tool | 3 |
| C | B + reflection loop, at most 2 iterations, external evidence only, early stop on "no change" | 4.85 on average |

All configs use the same model (`gemini-3.1-flash-lite`), temperature 0, the same 25 tasks
and 3 repeats, which gives 225 runs.

- **H1 (A vs B):** B has higher key-point coverage than A. A and B differ in three
  components at once (agent split, retrieval, tool), so H1 tests the *system*, not one
  component. We did not run an ablation of B without retrieval.
- **H2 (B vs C):** C differs from B only in the reflection loop. H2 says C changes the
  answer in a measurable share of runs and does not lower coverage.

The team decided R3 before the freeze (option b): reflection is kept as designed and B
stays the ablation for C. A result of C = B is reported as a negative result, not fixed.

### 5.4 Metrics

- **Success rate:** share of runs with verdict *pass*, meaning at least half of the key
  points are covered. Runs that end in an error count as failures.
- **Score:** key-point recall by literal phrase match (deterministic). We report the mean
  and SD over runs. The SD over the 3 repeats shows run-to-run noise.
- **LLM judge:** semantic key-point coverage scored by `gemini-3.1-flash-lite` at
  temperature 0. The judge does not see the config. The prompt is in Appendix [X] and
  `eval/judge.md`.
- **Cost / latency per task:** tokens x the paid-tier price read on 2026-10-24 (0.10 / 0.40
  USD per 1M input / output tokens). We used the free tier, so the real bill was 0 USD.
  Latency is wall-clock seconds per run, including our 6 s pacing between calls.
- **Reflection effect (R4):** reflection calls per C run, and the share of C runs where the
  final answer differs from the Synthesizer draft.

### 5.5 Results

Table 5.1: main results (225 runs, `summary.md`). The score is mean +/- SD over runs.

| Config | Success rate | Score (phrase) | Judge score | Tokens / task | Cost / task (USD) | Latency / task (s) | Errors / retries |
|---|---|---|---|---|---|---|---|
| A | 0.787 | 0.580 +/- 0.232 | 0.960 +/- 0.117 | 972 | 0.00034 | 10.5 +/- 12.5 | 0 / 4 |
| B | 0.453 | 0.401 +/- 0.278 | 0.777 +/- 0.255 | 5,984 | 0.00095 | 32.9 +/- 34.3 | 2 / 36 |
| C | 0.480 | 0.383 +/- 0.260 | 0.787 +/- 0.246 | 10,227 | 0.00164 | 57.7 +/- 44.7 | 0 / 43 |

Rubric-axis coverage is 0.045 for A and 0.99 for B and C. This is expected: the pipeline's
Critic writes one block per rubric axis.

Paired per-task differences on the phrase score are:
- **B - A:** -0.183 +/- 0.342 (6 better, 1 equal, 18 worse).
- **C - B:** -0.013 +/- 0.075 (2 / 20 / 3).

On the judge score:
- **B - A:** -0.190 +/- 0.271 (1 / 12 / 12).
- **C - B:** +0.017 +/- 0.099 (3 / 20 / 2).

**Answer to Q1:** no. B does not cover more key points than A. On the phrase score, B is
lower on 18 of 25 tasks. On the judge score, B is higher than A on 1 task and lower on 12. B costs 2.8x and
takes 3.1x as long per task.

**Answer to Q2:** C changed the answer in most runs, but neither score shows an improvement.
Reflection made 1.85 +/- 0.36 calls per C run and changed the final answer in 64/75 runs (85%).
The C - B difference is within its SD on both scores, so we claim no effect. C costs 1.7x B
in tokens and in latency. Section 5.7 shows what the changes were.

*D2 reference:* B - A was 0.037 +/- 0.429 over 9 tasks, and C = B on all 9 tasks. In D2 the
benchmark tool never returned evidence, so reflection could not act. In D3 it finds records
for 23/25 tasks (3.7 records per run). Reflection now acts, but it still does not change
the score.

### 5.6 Judge reliability (R6)

The judge passes 211 of 223 runs (95%): all 75 A runs, 67/73 B runs and 69/75 C runs. The
phrase scorer passes 59/75 A runs. Because the judge is this lenient, we use its mean score,
not its pass rate.

We drew 15 cases (5 tasks x A/B/C at repeat 0, so every task has a B/C pair). Two team
members label them independently, per key point, with the config hidden (`eval/human/`).
First rater (Tam): agreement with the judge on 48/57 key-point labels (84%) and 13/15 case
verdicts, but Cohen's kappa is 0.00 because this rater marked every key point as covered, so the
comparison cannot separate covered from missing points. Human-human kappa: [AGREEMENT] (second
rater, Tin; `agreement.md`).

### 5.7 Error analysis

**Automatic count over all 225 runs.** For each key point the phrase scorer missed, we take
the category from the judge and from the trace (`error_analysis.md`). There are 482 misses:
- **paraphrase:** 71% (341), where the judge says the point is covered
- **not produced:** 23% (113)
- **lost between agents:** 6% (28), where an earlier agent had the point and a later one dropped it

Most phrase misses are therefore paraphrases. The misses that remain are mostly in B and C:
101 of 113 "not produced" and all 28 "lost between agents".

**11 traces read by hand** (`manual_trace_review.md`, traces in `docs/examples/official/`):

| Category | Count (of 11) | Example |
|---|---|---|
| Pipeline critiques along the rubric template, not the task's claim | 6 (+2 partly) | `self-refine-reproducibility-B-r0`: judge 0.25, A 1.0 on the same task |
| Critic critiques the Summarizer's text instead of the paper | 4 | `toolformer-api-selection-B-r0`: "summary states baselines are not provided" |
| Paraphrase missed by the phrase scorer | 3 | `toolformer-limitations-B-r0`: "chained" vs key point "chain" |
| Reflection changes citations or wording only | 1 | `self-refine-feedback-C-r0` adds "(Madaan et al. 2023, Table 1)" |
| Key point lost between agents | 1 | `gorilla-api-domain-B-r0`: TorchHub in the summary, dropped by the Critic |
| API error (503 after retries) | 2 | `toolllm-oracle-retriever-B-r0`, `-B-r1` |

We then counted these patterns over all runs:
- **Addressing the claim.** A's answer mentions the claim in 75/75 runs, B in 30/73 and C in
  30/75.
- **Critiquing the summary.** B's weaknesses cite "the summary" in 44/73 runs, C's in 41/75.
- **What reflection changed.** Of the 64 C answers that reflection changed, 14 differ only in
  parenthetical citations, and 38 more are over 90% similar to the draft.

**Main cause of B < A.** The pipeline passes the task to the Summarizer, and the Critic
writes about the paper along the 5 rubric axes. The specific claim the task asks to critique
is lost, so several key points are never produced. A answers the claim directly. The phrase
scorer makes the gap look larger than it is: on the judge score B is 0.19 below A, on the
phrase score 0.18 below, but most single misses are paraphrases. The *D2* finding on three tasks was the
same: B paraphrases where A uses the task's words (`r5_analysis.md`). A fix would pass the
claim to the Critic and Synthesizer. That is a prompt change, so after the freeze it is
future work.

### 5.8 Contamination

All 10 papers (2022-2024) are older than the model's training cutoff, so the model may
know them. The tasks ask for a critique of a stated claim rather than recall. A has no
retrieval, so it is the control for what the model knows on its own. We cannot rule out
that memorised critiques inflate all configs equally.

### 5.9 Operational limits (AT)

**Measured.** One critique with C costs 0.00164 USD at paid-tier prices, takes 57.7 s and
makes 4.85 LLM calls.

**Estimated** for 32 students x 1 critique per week, with the same input length:
- **Cost:** about 0.05 USD per week.
- **Time:** about 31 minutes of sequential run time per week.

**Free tier.** The model allows 15 requests per minute and 500 requests per day. That is
about 100 critiques with C per day. Our own run needed 2 days: the runner and the judge
together made about 700 calls, and the daily limit was reached twice (`run_info.md`).
503 "high demand" errors from the API caused 83 retries and 2 failed runs out of 225.

---

## 7 Limitations

**Design.**
- Only two topics and 10 papers, narrowed from 4 topics in the proposal, and one model.
- Reflection may only use benchmark-tool evidence. That evidence exists for 23/25 tasks, but
  it often holds numbers of related methods rather than of the claim being critiqued.
- The pipeline passes the task's claim only to the Summarizer, so B and C often critique the
  paper in general instead of the claim (Section 5.7).
- The team wrote the key points.

**Measurement.**
- 25 tasks x 3 repeats is a small sample, so we do not claim differences that are within one SD.
- The phrase scorer misses paraphrases.
- The judge is lenient: it passes 95% of runs. It is also the same model as the system
  (self-preference), and it only checks the listed key points. It ran on two API keys of the
  same model because of the daily limit (`run_info.md`).
- Human agreement was measured on 15 cases.
- Temperature 0 makes repeats almost identical (SD over repeats <= 0.013), so the repeats
  show API noise, not variance across tasks.
- Costs are converted at paid-tier prices. Latency depends on the API's load and our 6 s pacing.
- The official run was resumed on a later commit, which differs from `d3-freeze` only in
  `docs/`.

**Not verified.**
- Whether students write better critiques with the tool (only one walkthrough, Section 6).
- Behaviour on papers outside the corpus.
- Other models.

We do not generalise beyond these 25 tasks.
