# Representative traces from the official run (30/11)

`traces/` is not committed (225 runs x 2 files), so `trace_path` in `eval/results/results.csv`
only opens on the machine that ran the evaluation. These 11 runs are copied here so the report
can point to them. Each run has the legacy JSON trace (`<config>_<task>_runN.json`: answer and
agent steps) and the JSONL event trace (`<run_id>.jsonl`: retrieval, tool calls, agent steps, result or error).

| run_id | Why it is here |
| --- | --- |
| toolllm-oracle-retriever-B-r0 | pipeline error (503 after retries) |
| self-refine-feedback-B-r1 | phrase score 0: claim ignored, critiques the summary |
| self-refine-feedback-C-r0 | reflection changed only citations |
| toolformer-api-selection-B-r0 | phrase score 0: claim ignored |
| critic-iterative-correction-B-r0 | phrase score 0: claim ignored |
| critic-iterative-correction-A-r0 | contrast: A addresses the claim, score 1.0 |
| reflexion-feedback-signal-B-r0 | phrase score 0: critiques the summary |
| toolformer-limitations-B-r0 | paraphrase missed by the scorer ("chained") |
| gorilla-api-domain-B-r0 | key point lost between agents (TorchHub) |
| huang-intrinsic-self-correction-C-r0 | demo task, config C with reflection |
| self-refine-reproducibility-B-r0 | lowest judge score (0.25): claim ignored |

Reading notes: `eval/results/manual_trace_review.md`.
