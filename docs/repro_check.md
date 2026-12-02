# Reproducibility check (clean checkout)

Owner: Minh. Each entry = clone into an empty folder, new virtual environment, follow the README only.
The final entry (on tag `final`) is the one the report refers to.

## 2026-11-26, branch `feature/minh-d3`, commit `1e5254e` (pinned requirements)

| | Run 1 | Run 2 |
|---|---|---|
| Machine / OS | Windows (laptop), PowerShell | Linux container |
| Python | 3.14.5 | 3.13.18 |
| Install (`python -m pip install -r requirements.txt`) | 65 s, some wheels from pip cache | 11 s |
| `python -m pytest` | 95 passed, 1 warning | 95 passed |
| Demo `python -m seminar_critique.run --task eval/tasks/example_task.json --config C` (FakeLLM) | OK: steps=5, cost_usd=0, trace `traces/C/example-01_run0.json` | OK |
| `python -m eval.summarize` on the committed `results.csv` | `summary.md` regenerated, no diff | no diff |
| Live run (Gemini) | not run (offline check only) | not run |

Problems found and fixes:

1. **Windows Application Control blocks `pip.exe` in `.venv`** ("An Application Control policy has
   blocked this file"). Fix: call `python -m pip`, `python -m pytest`. Written in the README.
2. **`python eval/summarize.py` fails** with `ModuleNotFoundError: seminar_critique`. Fix: run it as a
   module, `python -m eval.summarize`. Written in the README.
3. **The README Quick start overwrote the real results.** `python -m eval.runner --repeats 3` defaults
   to FakeLLM and writes `eval/results/results.csv`. Fix: README now passes
   `--out eval/results/results_fake.csv` for offline runs (file ignored by git) and warns about it.
4. **Quick start had no venv / `.env` / Python version step.** Added.
5. Not a failure: only the 7 direct dependencies are pinned; sub-dependencies resolved to slightly
   newer versions on the new venv (for example `anyio` 4.16.0 vs 4.15.1). Tests still pass.

pytest warning on Python 3.14 only: `backoff` uses `asyncio.iscoroutinefunction`, deprecated and
removed in Python 3.16. No effect on 3.11-3.15.

## 2026-11-26, rebuilding `data/chunks.jsonl` from the arXiv PDFs

`python -m seminar_critique.retrieval.ingest --no-download --out data/chunks_new.jsonl`, then
`python -m seminar_critique.retrieval.compare_chunks data/chunks.jsonl data/chunks_new.jsonl`,
on Windows (Python 3.14.5) and Linux (Python 3.13.18) with the same 10 PDFs.

- With the D2 ingest code, 9 of 10 papers rebuild to exactly the committed chunks. Only ReAct (yao2023)
  differed, because of the control-character guard added the same day. Both machines gave the same output,
  and two runs on Linux gave byte-identical files.
- The comparison showed wrong section labels from the D2 parser in 5 papers. They were fixed in `ingest.py`
  and `data/chunks.jsonl` was rebuilt (299 chunks before and after):

| Paper | D2 label problem | Cause | After the fix |
|---|---|---|---|
| huang2024 | Sections 3-5 missing; fake "5 GPT-4", "6 Self-Consistency", "7 Standard Prompting (ours)" | table rows taken as headings; numbering then blocked the real 4 and 5 | Sections 1-7 as in the paper |
| yao2023 | "Section 2 EV\x03)URQW..." (broken font), Section 3 missing | figure text taken as heading; small-caps titles not bold; 19-letter hyphenated word rejected | Sections 1-6 with 3.1-3.3 |
| qin2024 | "Section 3 APIs & API" | figure axis "1 2 3" taken as heading numbers | Section 3 EXPERIMENTS |
| gou2024 | 4.2 missing | small-caps title not bold | 4.2 MATHEMATICAL PROGRAM SYNTHESIS |
| chen2024 | fake "5.8 Wrong COUNT columns" | table value after 5.2.3 | removed |

Still open (known limitation): shinn2023, schick2023 and patil2023 print their section numbers in a way
the text extraction loses, so only named sections (Introduction, Related Work, Limitations, Conclusion)
are found; kamoi2024 keeps only some subsections. A parser based on the PDF outline (`get_toc()`, present
in 8 of the 10 PDFs) would fix this.

## 2026-11-30, `main` at `6771306` (after tag `d3-freeze` = `30d795d`)

Offline check only (no API key). Windows run by Minh on his laptop, Linux run in a container, same day.

| | Run 1 | Run 2 |
|---|---|---|
| Machine / OS | Windows 11 (10.0.26200), Windows PowerShell 5.1 | Linux container |
| Python | 3.14.5 | 3.13.18 |
| Clone + new `.venv` (`python -m venv .venv`, `Activate.ps1`) | OK, `Activate.ps1` not blocked | OK |
| Install (`python -m pip install -r requirements.txt`) | 85 s, all wheels from pip cache; `pip check`: no broken requirements | 9 s |
| `python -m pytest` | 208 passed, 1 warning, 39 s (42 s wall clock) | 208 passed, 6.5 s |
| Demo `python -m seminar_critique.run --task eval/tasks/example_task.json --config C` (FakeLLM) | OK: steps=5, tokens=1870, cost_usd=0, latency 0.71 s; JSON + JSONL trace in `traces/C/` | OK: same steps/tokens/cost, latency 0.38 s |
| `python -m eval.summarize` on the committed `results.csv`, then `git status --short` | `summary.md` regenerated, `git status` empty | `git status` empty |
| Live run (Gemini) | not run (offline check only) | not run |

Notes:

1. No new problem found; the 26/11 README fixes (`python -m pip`, `python -m pytest`, `python -m eval.summarize`) were enough.
2. All 7 pinned packages and every sub-dependency installed at the same version on both machines
   (for example `anyio` 4.16.0, `numpy` 2.5.5, `onnxruntime` 1.32.0). Windows adds `colorama`, a
   Windows-only dependency of `pytest` and `tqdm`. The sub-dependency drift seen on 26/11 is gone.
3. Same known warning on Python 3.14: `backoff` uses `asyncio.iscoroutinefunction` (removed in 3.16).
4. `pytest` is slower on Windows (39 s vs 6.5 s) with the same 208 tests passing; first run in a new
   `.venv`, not investigated further.
5. Windows prints trace paths with `\`; the files are the same.

## 2026-12-02, preliminary checkout at `46f664e` (NOT tag `final`)

Detached, clean Git worktree in `C:\Work\BK\sca-van-finalcheck` on Windows with a
fresh Python 3.13.3 virtual environment. Installed the pinned `requirements.txt`
using `python -m pip install -r requirements.txt` (installation time not recorded).
`python -m pytest -q`: **222 passed in 26.05 s**. Offline config C smoke test on
`eval/tasks/example_task.json`: 5 steps, 1,870 tokens, $0, 0.847 s; produced JSON
and JSONL traces. `python -m eval.summarize` regenerated `eval/results/summary.md`
with **no diff**; `git status --porcelain=v1` was empty after the commands. No
Gemini key was present in the checkout environment, so no live run was claimed.
This verifies X offline only; it does **not** fill the final-tag check below.

## Final check on tag `final` (to do 04-05/12)

| | Result |
|---|---|
| Date / OS / Python | |
| Commit (`git rev-parse final`) | |
| Install time | |
| `python -m pytest` | |
| Demo 1 task live (`--llm gemini`) | |
| `python -m eval.summarize` reproduces `summary.md` | |
| Problems and fixes | |
