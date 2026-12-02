# Codex delegated review — per-point evidence

AI reviewer, delegated by Tin on 02/12/2026. Not human annotations.
Coverage only; no assertion that the critique or its cited facts are correct.

| Case | Point | Key point | Covered | Evidence excerpt | Reason |
| --- | --- | --- | --- | --- | --- |
| case01 | 1 | which APIs to call | 1 | when and how to invoke external APIs | API selection is described in the summary. |
| case01 | 2 | arguments | 0 | (absent) | No point explains the correctness or validation of generated API arguments. |
| case01 | 3 | returned results | 0 | (absent) | No point explains how returned tool results are interpreted or used. |
| case01 | 4 | safe execution | 0 | (absent) | The critique does not discuss execution safety, permissions or side effects. |
| case02 | 1 | prompted LLMs | 0 | (absent) | It discusses self-correction generally without distinguishing feedback from prompted LLMs. |
| case02 | 2 | reliable external feedback | 1 | ineffective without external feedback | The external-feedback condition is explicit. |
| case02 | 3 | fine-tuning | 1 | large-scale fine-tuning | The alternative fine-tuning mechanism is explicit. |
| case02 | 4 | checklist | 1 | rigorous checklist for future experimental design | The experiment-design checklist is described. |
| case03 | 1 | research questions | 1 | lack of clear research objectives | The research-question framing is explicit. |
| case03 | 2 | best-possible initial responses | 0 | (absent) | No comparison against the best initial answer given equivalent information is described. |
| case03 | 3 | unfair evaluations | 1 | "unfair evaluations" | Unfair evaluation is explicitly discussed, although the criticism itself is questionable. |
| case03 | 4 | baseline methods | 1 | generate-and-rank | External baseline methods are identified. |
| case04 | 1 | oracle labels | 1 | oracle labels | Oracle-dependent evaluation and its deployment limitation are described. |
| case04 | 2 | external feedback | 1 | without external feedback | The distinction between intrinsic and externally guided correction is explicit. |
| case04 | 3 | answer correctness | 1 | external ground-truth guidance | Ground-truth correctness guidance is semantically present; the exact stopping rule is not explained. |
| case05 | 1 | which APIs to call | 1 | when and how to invoke external APIs | API selection is described in the summary. |
| case05 | 2 | arguments | 0 | (absent) | No point explains the correctness or validation of generated API arguments. |
| case05 | 3 | returned results | 0 | (absent) | No point explains how returned tool results are interpreted or used. |
| case05 | 4 | safe execution | 0 | (absent) | The critique does not discuss execution safety, permissions or side effects. |
| case06 | 1 | oracle labels | 1 | oracle labels | Oracle-dependent evaluation and its deployment limitation are described. |
| case06 | 2 | external feedback | 1 | without external feedback | The distinction between intrinsic and externally guided correction is explicit. |
| case06 | 3 | answer correctness | 1 | external ground-truth guidance | Ground-truth correctness guidance is semantically present; the exact stopping rule is not explained. |
| case07 | 1 | prompted LLMs | 0 | (absent) | It discusses self-correction generally without distinguishing feedback from prompted LLMs. |
| case07 | 2 | reliable external feedback | 1 | ineffective without external feedback | The external-feedback condition is explicit. |
| case07 | 3 | fine-tuning | 1 | large-scale fine-tuning | The alternative fine-tuning mechanism is explicit. |
| case07 | 4 | checklist | 1 | rigorous checklist for future experimental design | The experiment-design checklist is described. |
| case08 | 1 | research questions | 1 | internal progress | It distinguishes improvement over the initial answer from competition with other methods. |
| case08 | 2 | best-possible initial responses | 1 | Best-Possible Initial Response | The optimized initial-response comparator is explicit. |
| case08 | 3 | unfair evaluations | 1 | same external resources | Equal-information evaluation is explicitly required. |
| case08 | 4 | baseline methods | 1 | single-pass models | Alternative baselines and resource costs are discussed. |
| case09 | 1 | oracle labels | 1 | "stop" condition is provided by an external, infallible source | The oracle and stopping rule are explicit. |
| case09 | 2 | external feedback | 1 | external reward signal | It distinguishes oracle guidance from autonomous evaluation. |
| case09 | 3 | answer correctness | 1 | oracle says "correct," | Correctness feedback is explicit. |
| case10 | 1 | ToolEval | 1 | ToolEval, an automatic evaluator | ToolEval and its role are described. |
| case10 | 2 | human annotators | 1 | 87.1% agreement with human annotators | Human agreement is explicit. |
| case10 | 3 | teacher model | 0 | (absent) | No mention that the evaluator also generated the training data as teacher. |
| case10 | 4 | ChatGPT | 1 | using ChatGPT to assess models | The evaluator model is named. |
| case11 | 1 | prompted LLMs | 1 | prompt-based | The scope of prompted self-correction is explicitly distinguished. |
| case11 | 2 | reliable external feedback | 1 | reliable external feedback | Reliable external feedback is named as a successful condition. |
| case11 | 3 | fine-tuning | 1 | large-scale fine-tuning | Fine-tuning is a separate successful condition. |
| case11 | 4 | checklist | 1 | checklist for experiment design | The checklist is explicit, although its claimed logical implication is overstated. |
| case12 | 1 | ToolEval | 1 | ToolEval uses ChatGPT as the evaluator | The evaluator and role are explicit. |
| case12 | 2 | human annotators | 1 | human annotators can evaluate | The difference from human evaluation is explicit. |
| case12 | 3 | teacher model | 1 | generated the training data for ToolLLaMA | The teacher/data-generation role is explicit. |
| case12 | 4 | ChatGPT | 1 | same model (ChatGPT) acts as the evaluator | The shared model identity is explicit. |
| case13 | 1 | research questions | 1 | lack of clear research objectives | The research-question framing is explicit. |
| case13 | 2 | best-possible initial responses | 0 | (absent) | No comparison against the best initial answer given equivalent information is described. |
| case13 | 3 | unfair evaluations | 1 | "unfair evaluations" | Unfair evaluation is explicitly discussed, although the criticism itself is questionable. |
| case13 | 4 | baseline methods | 1 | generate-and-rank | External baseline methods are identified. |
| case14 | 1 | ToolEval | 1 | ToolEval, an automatic evaluator | ToolEval and its role are described. |
| case14 | 2 | human annotators | 1 | 87.1% agreement with human annotators | Human agreement is explicit. |
| case14 | 3 | teacher model | 0 | (absent) | No mention that the evaluator also generated the training data as teacher. |
| case14 | 4 | ChatGPT | 1 | using ChatGPT to assess models | The evaluator model is named. |
| case15 | 1 | which APIs to call | 1 | selecting an API | The selection-only claim is explicitly criticised. |
| case15 | 2 | arguments | 1 | construct valid arguments | Argument correctness, schemas and validation are discussed. |
| case15 | 3 | returned results | 1 | parse API error responses and refine its argument generation | Returned error results are used as feedback; this is narrower than all successful tool-result use. |
| case15 | 4 | safe execution | 1 | Lack of Sandboxing | Execution side effects, prompt injection and safety controls are discussed. |
