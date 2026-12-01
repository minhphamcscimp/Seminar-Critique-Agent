# Number check: report v1 vs results (Tam, 01/12)

Report checked: `docs/report/final/*.tex` on `main` `44454bd` (after PR #29).
Every evaluation number was re-computed by script from `eval/results/results.csv`,
`judge.csv` and `summary.md` and compared with the text. Slides are not in the repo yet; check
them against this list when Minh shares them.

| Where | Numbers | Result |
| --- | --- | --- |
| Sec. 5, Table "Main results" | runs, errors, success rate, phrase score mean +/- SD, judge score mean +/- SD, rubric coverage, tokens, cost, latency for A/B/C | match |
| Sec. 5, Table "Paired differences" | B-A and C-B on phrase and judge score, better/equal/worse | match |
| Sec. 5, Figure per task | 150 bars (25 tasks x 3 configs x 2 scores) | match (0 mismatches > 0.0005) |
| Sec. 5, Box 1 | `huang-intrinsic-self-correction-C-r0`: phrase 0.75 pass, judge 4/4 | match |
| Sec. 5, text | 4.85 calls per C run; 1.85 +/- 0.36 reflection calls; 64/75 changed; 2 errors; 83 retries; SD over repeats <= 0.013; 3.7 records per run; 23/25 tasks with evidence | match |
| Sec. 5, judge reliability | 211/223 judge passes; Tam vs judge 48/57 labels, 13/15 verdicts, kappa 0.00 | match (`agreement.md`) |
| Sec. 5, error analysis | 482 misses: 71% / 23% / 6%; 101 of 113 and 28 in B/C; 75/75, 30/73, 30/75 claim mentions; 44/73, 41/75 summary critiques | match |
| Sec. 5, operating envelope; Appendix budget | 0.00164 USD and 57.7 +/- 44.7 s per C critique; 0.218 + 0.030 = 0.248 USD; about 0.05 USD and 31 min per week; about 100 critiques/day | match |
| Abstract, Sec. 9 | success 78.7% / 45.3% / 48.0%; phrase 0.580 / 0.401 / 0.383; judge 0.960 / 0.777 / 0.787; C-B = -0.013 +/- 0.075; 64/75 (85%); rubric 0.99 vs 0.05 | match |
| Sec. 3, Sec. 7 | 23/25 tasks with evidence; 1.85 +/- 0.36 calls; 64/75 changed; 71% paraphrase; 95% judge pass | match |

Not checked here (other owners): attack numbers (Sec. 6, Tin), retrieval numbers (Sec. 3 R3, Minh).
Check script and output: re-run `python -m eval.summarize` and compare; the per-figure check is
the snippet in this session's history (reads `fig_pertask.tex`, compares to per-task means).
