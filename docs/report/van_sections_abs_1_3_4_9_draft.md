# Draft: Abstract, Section 1, Section 3 (R1, R4), Section 4, Section 9 (Van)

Status: **draft using the official run** based on tag `d3-freeze` (`30d795d`):
225 runs were attempted, 223 were judgeable, and 2 failed after Gemini 503 retries.
The run resumed on `main` `5adc017`; `run_info.md` confirms code/data/tests were
unchanged from the tagged version. Results: `origin/feature/tam-d3-official` at
`158f11b`.
Human agreement and live attack results are not present in the available artifacts.
Numbers marked *demo* come from one live run on 29/11 (trace
`docs/examples/demo_C_huang_intrinsic_d3freeze.jsonl`). `[VERIFY]` = check against
the D1 proposal or the instructor's form before submission.
Target length: 0.6 + 0.8 + 0.75 + 0.25 pages.
The R1/R4 headings below are descriptive labels for the corresponding components;
the D1 proposal is not present in the repository, so their exact proposal wording
must be checked before the final PDF.

---

## Abstract

Students preparing a seminar critique must check a paper's claims against its own
evidence and against other work, along a fixed rubric (assumptions, baseline
fairness, data reliability, generalizability, reproducibility). We build an
**application** for the 32 students of CO5151: a pipeline of three LLM agents
(Summarizer, Critic, Synthesizer) that reads evidence retrieved by GraphRAG from a
corpus of 10 papers, queries a read-only benchmark tool, and optionally revises its
critique in a reflection loop that may only use external evidence. We compare a
single-call baseline (A), the pipeline (B) and the pipeline with reflection (C) on
25 critique tasks, 3 repeats each. A achieved 78.7% pass and 0.580 key-point recall;
B achieved 45.3% pass and 0.401 recall; C achieved 48.0% pass and 0.383 recall.
The paired score difference was -0.183 +/- 0.342 for B-A and -0.013 +/- 0.075 for
C-B. C changed the Synthesizer draft in 64/75 runs (85%), but did not improve the
phrase score over B; its paid-tier estimated cost was 1.73x B. The LLM judge also
favoured A (0.960) over B (0.777) and C (0.787). The main limitations are the
phrase-match proxy, one judge model, one model family, and two topics; human-rater
agreement was not available at the time of this draft.

## 1 Introduction

**User and task.** The users are the 32 students of CO5151 who each present and
critique research papers. A good critique names concrete weaknesses, ties each one
to a section, table or number, and covers every axis of the instructor's rubric.
Writing one by hand needs a careful reading of the paper and of related work.

**Why agents.** The system tests whether breaking critique into evidence retrieval,
summarization, rubric-based critique and synthesis helps. In D2, the one-call
baseline covered the rubric axes less often than the pipeline (0.044 vs 1.000 mean
axis coverage), motivating a larger controlled evaluation. On the official D3 run,
however, the pipeline did not outperform the baseline on key-point recall or the
LLM-judge score (Section 5); this negative result is reported rather than hidden. The task
splits into steps with different inputs (summarize the material, critique per axis,
assemble a report) and needs facts the model does not hold (the paper's own text,
published numbers). This fits a pipeline of specialized agents with retrieval and a
tool, plus a loop that revises the draft when external evidence contradicts it.

**Scope.** Two seminar topics (*self-improvement-reflection*, *tool-use-mcp*), 10
papers, 299 chunks. We narrowed the proposal from 4 topics to 2 to build a complete,
evaluated system (see `G7-Response-to-D2`, row D2-01). The tool supports critique
preparation; it does not grade students and does not replace their own reading.

**Contributions.** (1) A three-agent critique pipeline with GraphRAG retrieval, a
read-only benchmark tool and an evidence-only reflection loop. (2) A 25-task
evaluation with three configurations, cost and latency per task, an LLM judge and
a human-rating protocol (agreement was not available for this draft). (3) A
16-case prompt-injection test harness with an audit log of tool calls; live attack
outcomes remain pending.

**Own work vs reused.** Written by the team: agents, orchestrator, retrieval
(chunker, graph, BM25 + graph expansion), tools and permission registry,
sanitizer, eval runner, scorer and judge, attack harness. Reused: Gemini API
(`gemini-3.1-flash-lite`, OpenAI-compatible endpoint); the retry pattern of the MAD
code (Liang et al., 2023, GPL-3.0, kept in `third_party/MAD/`, not part of our
results); libraries `openai`, `backoff`, `networkx`, `pymupdf`.

## 3 System design

### Architecture

```
task material --sanitize--> [GraphRAG retrieve top-5]
                                   |
                                   v
                              Summarizer --> Critic <-- benchmark tool (read-only)
                                                |
                                                v
                                           Synthesizer --> draft
                                                            |
                         (C only) Reflection <--------------+   max 2 rounds,
                             |   external evidence only         stop on "NO CHANGE"
                             v
                        final critique + JSONL trace (run_id)
```

Code: `seminar_critique/orchestrator.py::run_pipeline`. Config A skips the whole
pipeline (one call). B = pipeline without reflection, C = B + reflection
(`configs.py`). All configs use the same model and temperature 0.

### R1 Multi-agent orchestration (descriptive label; verify exact D1 wording)

| Agent | Input | Output | Role |
|---|---|---|---|
| Summarizer | sanitized material + 5 retrieved chunks | 4-part summary (problem, method, setup, results), <= 300 words | ground the critique in the paper's own text |
| Critic | summary + rubric axes + benchmark records | one block per axis: weakness, evidence, severity | apply the instructor's rubric |
| Synthesizer | summary + critique | fixed report template (summary, strengths, weaknesses by axis, questions) | produce the student-facing output |

**Interaction.** A fixed sequential pipeline: each agent receives only the outputs
it needs, wrapped in `<untrusted>` tags. No agent can call a tool or choose the next
agent; the orchestrator decides. **Why.** The steps are known in advance, so a
fixed order is cheaper to run, easy to trace and leaves no path for injected text to
trigger tools. **Alternative considered.** A debate between two critics with a judge
(the MAD pattern in `third_party/MAD/`): rejected because it doubles calls per task
and the D2 budget showed latency already 3x the baseline.

### R4 Reflection with external feedback (descriptive label; verify exact D1 wording)

**Role.** Revise the draft only where external evidence (benchmark records) forces
a change, following Huang et al. (2024): intrinsic self-correction without
external feedback does not reliably improve reasoning. **Interaction.** The
reflection agent gets the draft and benchmark-tool records; it must return a revised
draft or exactly `NO CHANGE`. The loop runs at most 2 rounds and stops when the
answer is unchanged or the marker is returned; it does not run when there is no
external evidence. **Measured effect.** Reflection ran 1.85 +/- 0.36 times per C
run and changed the final answer in 64/75 runs (85%). Yet the paired phrase-score
difference C-B was -0.013 +/- 0.075, and the LLM-judge means were 0.787 for C and
0.777 for B. Manual trace analysis found 14 changed answers differed only in
parenthetical citations and another 38 were over 90% similar to the draft.
**Team decision R3 (option b).** Keep the frozen reflection design and report the
negative result; do not make a late prompt/logic change after `d3-freeze`. B remains
the ablation. This is supported by the lack of score gain and by the trace analysis,
not by a claim that reflection never changes text. **Limitation seen in the demo.**
The first round inserted CRITIC numbers (Gou et al., 2024) as evidence about Huang
et al.'s claim. Those scores concern a different method, so this cited revision is
not a valid contradiction (Section 7).

## 4 Implementation

**Stack.** Python 3.13; Gemini `gemini-3.1-flash-lite` through the OpenAI SDK
(`openai` client, base URL of the Gemini OpenAI-compatible endpoint), temperature 0;
`networkx` for the paper graph, BM25 implemented in the repo, `pymupdf` for PDF
ingest. No agent framework: the orchestrator is 177 lines of plain Python, so every
step is visible in the trace. Versions pinned in `requirements.txt`.

**Robustness.** LLM calls: timeout 120 s, exponential backoff, at most 4 tries on
429/5xx, quota exhaustion stops the run without retry. Tool calls: timeout 10 s.
An empty or malformed agent output is retried once, then the run is marked as an
error and not counted as a success. Covered by offline tests (timeout, malformed
JSON, 429) in `tests/test_llm.py`.

**Trace.** Each run writes `traces/<config>/<run_id>.jsonl`: one line per event
(`start`, `retrieval` with chunk ids and text, `tool` with arguments and result,
`agent` with input, output, model, tokens, cost, `reflection_decision`, `result` or
`error`). The same `run_id` is in `results.csv` and in the security audit log.

**Real trace (demo task, config C, 29/11, tag `d3-freeze`).** Task
`huang-intrinsic-self-correction`; full trace in the appendix.

| Step | What happened | Tokens (in+out) |
|---|---|---|
| retrieval | 5 chunks: Huang 2024 Introduction and Abstract, Kamoi 2024 Sections 2.1, 2.2, 5.2 | - |
| tool | 18 lookups; 3 found: GSM8K accuracy 78.2, HotpotQA EM 40.3, F1 52.9 (CRITIC, Gou et al. 2024) | - |
| summarizer | 4-part summary | 2464+276 |
| critic | 5 axis blocks | 1347+393 |
| synthesizer | report draft | 1028+441 |
| reflection 1 | changed the data-reliability line, citing the 3 records | 1483+517 |
| reflection 2 | `NO CHANGE`, loop stops | 1559+2 |
| total | 5 LLM calls, 18.5 s, 0.00144 USD (paid-tier price; free tier used) | 7881+1629 |

**Changes since D2.**

| Change | Reason |
|---|---|
| Task set 9 -> 25, 2 topics | instructor minimum is 20 tasks |
| Benchmark records 13 -> 31 (23/25 tasks get evidence) | in D2 most C runs had no evidence, so reflection could not act (R1) |
| Lookup by benchmark name and metric, not by topic | the D2 trace looked up the topic name and always got `found: false` |
| JSONL trace with `run_id`, error and retry columns | D2 traces could not be joined with results |
| Timeouts, bounded retries, malformed-output handling | Application requirement (robustness) |
| Audit log, input check, 16 attack cases | Section 6 |

**Official evaluation summary.** On 25 tasks x 3 repeats, pass rates were A 78.7%,
B 45.3%, C 48.0%; mean phrase recalls were 0.580, 0.401 and 0.383 respectively.
The LLM judge means were 0.960, 0.777 and 0.787. Mean cost per run was $0.00034,
$0.00095 and $0.00164; mean latency was 10.5, 32.9 and 57.7 seconds. B-A score
difference was -0.183 +/- 0.342; C-B was -0.013 +/- 0.075. There were 2 errors in
225 runs (both B on `toolllm-oracle-retriever`, Gemini 503 after retries). The
official run began on `d3-freeze` and resumed on `main` `5adc017`; `run_info.md`
records that the code/data/tests were unchanged and only docs differed.

**Not implemented.** Episodic memory across runs (reason in Section 3 R3); reflection
over retrieved chunks (team decision R3 option b: keep the frozen implementation
and report its measured limitation); a GraphRAG on/off ablation inside A/B/C.

## 9 Conclusion

We asked whether a multi-agent pipeline with retrieval and a benchmark tool writes
more complete seminar critiques than one LLM call, and whether an evidence-only
reflection loop improves them further. On 25 tasks, the baseline A had higher
success (78.7%) and phrase recall (0.580) than B (45.3%, 0.401) and C (48.0%,
0.383); the LLM judge also scored A higher (0.960 vs 0.777 and 0.787). Reflection
changed 85% of C answers but did not produce a measurable phrase-score improvement
over B (-0.013 +/- 0.075), while raising mean cost from $0.00095 to $0.00164 and
latency from 32.9 to 57.7 seconds. Thus the tested pipeline/reflection design did
not establish an improvement over the single-call baseline. Open problems include
claim loss between agents, phrase-match measurement, potentially irrelevant
benchmark evidence, only two topics and one model; human-rater agreement and live
attack outcomes still need to be added before submission.
