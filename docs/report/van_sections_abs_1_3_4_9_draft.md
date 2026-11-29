# Draft: Abstract, Section 1, Section 3 (R1, R4), Section 4, Section 9 (Van)

Status: **draft on tag `d3-freeze` (`30d795d`).** Every `[TBD: ...]` is filled after
Tam's official run (`eval/results/summary.md`, 25 tasks x 3 configs x 3 repeats).
Numbers marked *D2* come from the committed D2 run (9 tasks) and must be replaced.
Numbers marked *demo* come from one live run on 29/11 (trace
`docs/examples/demo_C_huang_intrinsic_d3freeze.jsonl`). `[VERIFY]` = check against
the D1 proposal or the instructor's form before submission.
Target length: 0.6 + 0.8 + 0.75 + 0.25 pages.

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
25 critique tasks, 3 repeats each. [TBD: B covers x% of expected key points versus
y% for A, at z times the cost; C changes the answer in n% of runs and does not
change the score.] The main limitation is measurement: phrase-match scoring misses
paraphrases, so we report an LLM judge checked against human ratings. [TBD: kappa].

## 1 Introduction

**User and task.** The users are the 32 students of CO5151 who each present and
critique research papers. A good critique names concrete weaknesses, ties each one
to a section, table or number, and covers every axis of the instructor's rubric.
Writing one by hand needs a careful reading of the paper and of related work.

**Why agents.** One LLM call writes fluent but generic critiques: in *D2* the
baseline covered 0.044 of the rubric axes on average, the pipeline 1.000. The task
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
human agreement. (3) A security evaluation of 16 prompt-injection cases with an
audit log of every tool call.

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

### R1 Multi-agent orchestration `[VERIFY: axis name in the proposal]`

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

### R4 Reflection with external feedback `[VERIFY: axis name in the proposal]`

**Role.** Revise the draft only where external evidence (benchmark records) forces
a change, following Huang et al. (2024): intrinsic self-correction without
external feedback does not reliably improve reasoning. **Interaction.** The
reflection agent gets the draft and the tool records; it must return the revised
draft or exactly `NO CHANGE`. The loop runs at most 2 rounds and stops early when
the answer is unchanged or the marker is returned; it does not run at all when
there is no evidence. **Why.** A bounded loop caps cost (C costs [TBD] x B) and the
"evidence only" rule avoids the failure Huang et al. describe. **Alternative
considered.** Reflection that also reads the retrieved chunks (R3 option a). Not
done before the freeze: [TBD: team decision R3 and reason]. **Limitation seen in
the demo.** In the demo run the first round inserted the CRITIC numbers (Gou et al.,
2024) as evidence about Huang et al.'s claim; these numbers belong to a different
method, so the revision is cited but not a valid contradiction (Section 7).

## 4 Implementation

**Stack.** Python 3.13; Gemini `gemini-3.1-flash-lite` through the OpenAI SDK
(`openai` client, base URL of the Gemini OpenAI-compatible endpoint), temperature 0;
`networkx` for the paper graph, BM25 implemented in the repo, `pymupdf` for PDF
ingest. No agent framework: the orchestrator is ~170 lines of plain Python, so every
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

**Not implemented.** Episodic memory across runs (reason in Section 3 R3); reflection
over retrieved chunks [TBD R3]; a GraphRAG on/off ablation inside A/B/C.

## 9 Conclusion

We asked whether a multi-agent pipeline with retrieval and a benchmark tool writes
more complete seminar critiques than one LLM call, and whether an evidence-only
reflection loop improves them further. [TBD from `summary.md`: B vs A
success rate and judge score with SD; cost and latency per task.] [TBD: C vs B; in
*D2* C and B had identical scores on 9/9 tasks.] Open problems: the score depends
on phrase matching, the benchmark tool holds numbers of related methods rather
than of the paper under critique, which lets reflection cite irrelevant evidence,
and the evaluation covers 2 topics and one model.
