# Demo web UI (Tam: evaluation + task C)

A small local web page for the demo. It is **standalone**: nothing outside `demo/` was changed,
and the system code is used exactly as tagged.

```powershell
python -m demo.server
```

Then open <http://127.0.0.1:8765>. Stop with Ctrl+C. Standard library only, no extra install.

## What it shows

**Tab "Chạy demo"**
- Pick a task, config A/B/C and the LLM (Gemini, or the offline FakeLLM), then press Run.
  The server runs the same CLI as the report in a subprocess:
  `python -m seminar_critique.run --task <task> --config <cfg> --llm <llm> --out demo/runs/<llm>`.
  Output goes to `demo/runs/` (git-ignored), not to `traces/`.
- Or open a saved trace (`docs/examples/official/`, `docs/examples/`, `demo/runs/`, `traces/`)
  without any API call. Use this if the API is slow during recording.
- The page shows the pipeline steps (GraphRAG, benchmark tool, Summarizer, Critic,
  Synthesizer, reflection with its change/stop decision), tokens, cost and latency, the final
  answer, which task key points the phrase scorer (`eval/scorer.py`) finds, and the official
  A/B/C scores of that task.

**Tab "Kết quả đánh giá"**
- Per-config numbers re-computed from `eval/results/results.csv` and `judge.csv`
  (same as `summary.md`), bars for success rate and judge score, and a per-task table.

## Notes
- Listens on 127.0.0.1 only; reads only the trace folders above.
- A Gemini run of config C makes about 5 API calls (20-60 s, longer if the API returns 503).
- The key comes from `.env` (`GEMINI_API_KEY`), as for the CLI.
