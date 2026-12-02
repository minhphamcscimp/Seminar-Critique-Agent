# Manual trace review (Section 5.7)

Official run, 30/11. 11 traces read in full: the 2 pipeline errors, the lowest-scoring runs
(phrase score, then judge score once all runs were judged) from `error_analysis.md`, and one A run as contrast. Repeats of the same task and config
give almost the same answer (temperature 0, SD over repeats <= 0.013), so we read one repeat
per task and config and added other weak tasks instead of more repeats.
Reading done with AI help (Claude Code); **Tam to confirm each row before the report.**

## Traces read

| # | run_id | Phrase / judge score | Manual category | Note |
| --- | --- | --- | --- | --- |
| 1 | toolllm-oracle-retriever-B-r0 | error | API error | 503 "model experiencing high demand" after 4 retries; no agent step ran |
| 2 | toolllm-oracle-retriever-B-r1 | error | API error | same, 5 retries |
| 3 | self-refine-feedback-B-r1 | 0.00 / 0.75 | Claim ignored; critiques the summary | Never addresses "all self-feedback improves factual reasoning". "Same LLM", "iterative feedback", "no supervised training" are there as paraphrases (judge would count them). Flags a false inconsistency: "summary claims a 20% absolute improvement" vs one table row (8.7%) |
| 4 | self-refine-feedback-C-r0 | 0.00 / 0.75 | Claim ignored; reflection only adds citations | Final answer = B's draft plus "(Madaan et al. 2023, Table 1)" on 3 lines; same content, same misses |
| 5 | toolformer-api-selection-B-r0 | 0.00 / 0.25 | Claim ignored; critiques the summary | No line on arguments, returned results or safe execution; weaknesses say "summary states baselines are not provided", i.e. about the retrieved text, not the paper |
| 6 | critic-iterative-correction-B-r0 | 0.00 / 0.50 | Claim ignored; paraphrase | Weaknesses are a generic rubric critique (tools availability, baselines, QA scope). "Most gains within 2-3 rounds of iterative correction" appears, but as a *strength*, not against the claim (judge counts diminishing returns and correction rounds); the oracle setting is never discussed |
| 7 | critic-iterative-correction-A-r0 | 1.00 / 1.00 | (contrast) claim addressed | A structures the answer around the claim: diminishing returns after 2-3 rounds, oracle vs realistic setting |
| 8 | reflexion-feedback-signal-B-r0 | 0.00 / 0.50 | Claim ignored; critiques the summary | Nothing on feedback quality, unit tests, local minima; "the summary misreports the relative gain on HumanEval" |
| 9 | toolformer-limitations-B-r0 | 0.25 / 0.50 | Claim partly addressed; paraphrase | "inability to perform chained or interactive tool usage" covers 2 key points, but the scorer misses "chain" (word is "chained"); sample inefficiency and API cost not produced |
| 10 | gorilla-api-domain-B-r0 | 0.25 / 0.50 | Key point lost between agents; claim partly addressed | HuggingFace and single-step limits are there; "TorchHub" is in the summary but dropped by the Critic; web services not discussed |
| 11 | self-refine-reproducibility-B-r0 | 0.25 / 0.25 | Claim ignored | Lowest judge score. Never discusses "model-agnostic" or closed models (GPT-3.5/4, Codex not open-sourced); only "English-language datasets" is covered. A on the same task: judge 1.0 |

## Categories (11 traces)

| Category | Count | Share | Examples |
| --- | --- | --- | --- |
| Pipeline answers the rubric template, not the task's claim | 6 | 55% | #3, #4, #5, #6, #8, #11 (+ #9, #10 partly) |
| Critic critiques the Summarizer's text instead of the paper | 4 | 36% (overlaps) | #3, #5, #8, #9 |
| Paraphrase missed by the phrase scorer | 3 | 27% (overlaps) | #3, #6, #9 |
| Key point lost between agents | 1 | 9% | #10 |
| Reflection changes wording/citations only | 1 | 9% | #4 |
| API error (503) | 2 | 18% | #1, #2 |

Categories overlap: one trace can show several. The judge's per-point labels agree with the
reading: e.g. #3 is labelled 1110 (three points paraphrased, "factual reasoning" missing), #5 is 1000.

## Checked on all runs (script, not by hand)

The pattern seen by hand was then counted on every run without an error:

| Config | Runs | Answer mentions "claim" | Weaknesses cite "the summary" |
| --- | --- | --- | --- |
| A | 75 | 75 (100%) | 0 |
| B | 73 | 30 (41%) | 44 (60%) |
| C | 75 | 30 (40%) | 41 (55%) |

Reflection (C): changed the answer in 64/75 runs; in 14 of them only text in parentheses
(citations) differs, in 38 more the answer is > 90% similar to the draft (difflib ratio on
normalised text). So most "changes" add citations or reword, which explains C = B on score.

**Main cause of B < A on the phrase score:** the Summarizer -> Critic -> Synthesizer chain
critiques the paper along the 5 rubric axes and loses the specific claim the task asks to
critique; A answers the claim directly. Part of the gap is the scorer (paraphrases), which the
LLM judge corrects. A fix (pass the claim to the Critic and Synthesizer prompts) is a prompt change,
so it is out of scope after the freeze and is listed as future work.
