# Tam demo (task C), for step #12 on tag `final`

## Rehearsal 02/12 on `main` `8f3c233` (same code as `d3-freeze`)

| | Result |
| --- | --- |
| Command | `python -m seminar_critique.run --task eval/tasks/huang_intrinsic_self_correction.json --config C --llm gemini` |
| Outcome | OK: 5 steps (summarizer, critic, synthesizer, 2 reflection), 9,510 tokens, 0.00144 USD at paid-tier price |
| Wall time | 150 s: Gemini returned one 503 and one timeout, both retried. Without API load it is about 20-60 s (official run: 57.7 s mean for C) |
| Output | `traces/C/huang-intrinsic-self-correction_run0.json` and `...-C-r0.jsonl` |

## Recording on `final` (about 2 minutes of video)

1. `git fetch --tags; git checkout final`, then `git rev-parse final` and show the hash on screen.
2. Check that `.env` has a key with free-tier quota left (the run needs 5 calls).
3. Run the command above. While it runs, say: A is one call, C is the pipeline with
   GraphRAG, the benchmark tool and up to 2 rounds of reflection on external evidence only.
4. When it prints `config=C steps=5 ...`, open the JSONL trace and show 3 lines:
   - `retrieval`: 5 chunks (Huang 2024, Kamoi 2024);
   - `tool`: benchmark lookups with `found: true` (CRITIC numbers, Gou et al. 2024);
   - `reflection_decision`: round 1 changed the draft, round 2 left it unchanged and the loop stopped.
5. Show the final answer: Summary / Strengths / Weaknesses by rubric axis / Questions.
6. One sentence on the limit seen in the trace: reflection cites CRITIC numbers about a different
   method as evidence against Huang et al. (Section 7, Box 1).

If the API is slow during recording, cut the waiting part of the video and say so.
