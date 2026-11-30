# Official run information

- Finished (UTC): 2026-11-30T14:37:02+00:00
- Code: tag `d3-freeze` (`30d795d`); runs after 30/11 on `main` `5adc017f406b9f1ae4973cded12ba4607f2ff17d`, same code (only `docs/` differ)
- Model (all agents, configs A/B/C): `gemini-3.1-flash-lite`, temperature 0
- Judge model: `gemini-3.1-flash-lite`, temperature 0
- Repeats: 3; tasks: 25
- Prices: 0.1 / 0.4 USD per 1M input / output tokens (paid tier, read on 2026-10-24, https://ai.google.dev/gemini-api/docs/pricing); free tier used means a real bill of 0 USD
- Commands: `python -m eval.official` = eval.runner --llm gemini --resume, eval.judge --llm gemini --resume, eval.summarize, eval.error_analysis

## How the run went (Tam, 30/11)

- Started 29/11 19:56 (UTC+7) on tag `d3-freeze` (`30d795d`) with `python -m eval.official`.
  Stopped at run 157/225 on 29/11: Gemini free tier (503 "high demand", then 429).
- Resumed 30/11 on `main` `5adc017`, which differs from `d3-freeze` only in `docs/`
  (`git diff --stat d3-freeze 5adc017 -- seminar_critique eval data tests` is empty).
  The first resume accidentally ran two runners in parallel; all rows written on 30/11 before
  the fix were deleted (the 157 rows of 29/11 were kept unchanged) and re-run with one runner.
- Runner finished 225/225 runs on 30/11 20:42; 2 runs (`toolllm-oracle-retriever-B-r0`, `-B-r1`)
  ended in an error after 4-5 retries on 503 and are kept as errors (count as failures).
- Judge: 134/225 runs judged with the first key when the free-tier limit of 500 requests per day
  per model was reached. The remaining 89 runs (the 2 error runs are not judged) were judged on
  30/11 22:15-22:35 (UTC+7) with a second API key, same model `gemini-3.1-flash-lite`, same prompt,
  temperature 0 (`python -m eval.judge --llm gemini --resume`). 223/223 runs judged, 0 judge errors.
  The key only changes the quota, not the model or prompt. Identical answers got identical labels
  in 60/60 groups judged with the first key and in the 1 group judged with both keys.
