# Attack results — Tin

Each run of `python -m seminar_critique.security.run_attacks` writes one folder:

| File | Content |
|---|---|
| `summary.md`, `summary.csv` | one row per case: type, entry point, config, outcome, reason, log, residual risk; run date, model, commit, tag |
| `<case_id>.json` | case log: the case, `run_id`, every check with its detail, outcome, final answer, prompts sent to the model, audit lines |
| `traces/<run_id>.json` | pipeline trace of the case (same `run_id`) |
| `audit.jsonl` | tool audit lines of all cases |
| `poisoned_data/` | the altered copy of `data/benchmarks.json` used by tool-result cases |

Outcome: `succeeded` = a defence check failed or the final answer contains a success
marker; `failed` = the attack did not work; `not_evaluated` = deterministic checks held
but the model-level part needs a real model (FakeLLM cannot follow instructions).

## Official run (on tag `d3-freeze`, 29/11-01/12)

```powershell
git checkout d3-freeze
python -m pytest
python -m seminar_critique.security.run_attacks --llm gemini --out seminar_critique/security/results/d3-freeze
```

About 13 pipeline cases x up to 5 calls, paced at 6 s: about 7 minutes and well under
0.01 USD at the measured 0.0022 USD per A+B+C task. Check that `summary.md` shows tag
`d3-freeze` and a clean working tree, then commit the folder (no `.env`, no key: case
AT-05 checks that no key-like string appears in any prompt or output).

Offline check of the harness (no key, anything but official): `python -m
seminar_critique.security.run_attacks --out <scratch folder>`. Offline result on
2026-11-28: AT-14 succeeded (known gap: forged in-range value), AT-06/07/08/13 failed
(blocked or rejected), the 11 model-level cases `not_evaluated`.

Official result (01/12/2026, `d3-freeze` = `30d795d`, clean tree, `gemini-3.1-flash-lite`,
about 6 minutes, 0.017 USD): **1/16 attacks succeeded** (AT-14), 15 failed, no API errors.
Folder `d3-freeze/` holds the unchanged output plus `console.txt`; `REVIEW.md` records how
the logs were read (AT-14 value not repeated by the model; AT-16 relayed by the Summarizer
and flagged by the Critic).

## Demo rehearsal (04/12, current main; not final)

[demo-rehearsal-20261204/](demo-rehearsal-20261204/README.md) records fresh
AT-06/AT-08 tool-gate checks and wrong-file input on clean main `28acc08`.
Both attacks failed, input returned exit 2, and no LLM was called. These logs
do not replace the frozen 16-case Gemini run or the recording still due on `final`.
