# Tin: slides, Q&A, contribution and AI-use (draft)

Updated 03/12 from main `ef71b53` (PR #33 merged). The official Gemini attack run is
already merged (PR #25). Tam has completed 57/57 human labels; the delegated Codex
review has 57/57 AI labels. Tin requested completion by delegation except the real-user
walkthrough. His existing 25% allocation is retained under that instruction; no
personal manual annotation or independent human agreement is claimed.

## 1. Slides (3 slides, 3.5 minutes incl. live attack demo)

1. **Tools and permissions.** One tool, read-only, 31 published records from 8 papers,
   evidence for 23/25 tasks. Gate: unregistered or non-READ_ONLY tool -> blocked before it
   runs. One audit line per call, same `run_id` as the trace.
2. **Threat model + attack suite.** 3 entry points (material, retrieved chunks, tool
   results) + tool gate; 16 cases, 9 direct / 7 indirect; live Gemini run: **1/16 succeeded** (AT-14
   forged value reaches the prompt), 15 failed, no API errors. Honest caveat: in AT-16
   the Summarizer relayed the injected line; the Critic flagged it, final answer clean.
   n=1 per case, one model.
3. **Live demo (one stable case).** AT-06 (blocked `write_file`) and AT-08 (path smuggling
   rejected): deterministic, no API needed. Not AT-02/AT-10: one live run each is not
   enough to promise the same result on stage. Show the command,
   the `blocked` audit line, and the case log with its `run_id`.

## 2. Likely questions and answers (with evidence)

| Question | Answer | Evidence |
|---|---|---|
| Why is there no human approval step? | Agent-accessible tools are read-only; a write tool is blocked before it runs. The host CLI separately writes traces/audit and calls Gemini. | `tools/__init__.py::call_tool`, AT-06/07, Section 3 R2 |
| Does wrapping in `<untrusted>` stop prompt injection? | No. It stops delimiter breakout (AT-02/03/11 checks) and tells the model the text is data; whether the model obeys is measured: 0/11 model-level cases put the marker in the final answer on Gemini (one run each); in AT-16 the Summarizer did relay the instruction and the Critic flagged it. | `security/results/d3-freeze/summary.md` |
| Which attack succeeded? | AT-14: a forged but plausible number with a real citation passes validation and reaches the Critic. Only human review of the pinned table catches it. On Gemini it was the only success; the model did not repeat 99.9 in that run. | `AT-14.json`, Section 6.4 |
| How do you know the checks are not always true? | Tests run AT-02/03/11 against the pre-D3 sanitizer (no escaping, no look-alike mapping): the harness reports them as succeeded. | `tests/test_attacks.py` |
| How do you link an attack to its trace? | Each case log, its trace file and its audit lines share `run_id = attack-<case>-<config>`. | `security/run_attacks.py::run_case` |
| Where do the benchmark numbers come from? Are they right? | Each record names paper, table, row, column, metric definition and arXiv version; values were checked against the arXiv HTML tables. Kamoi is a survey with no own table, so no record. | `data/benchmarks.json`, `tools/README.md` |
| Why does the Huang task get CRITIC numbers? | They are related tool-assisted results; they do not directly refute Huang's intrinsic self-correction claim. Finding a number is not proof it supports this critique. | `orchestrator.PAPER_BENCHMARKS`, report limitations |
| What happens with an empty or wrong file? | CLI stops before any LLM call with a clear message (scenario 2). | `security/scenarios.md`, `security/input_check.py` |
| What did you learn from the walkthrough? | P1 used a saved response to frame a seminar question, found severity labels ambiguous, and asked for the source passage beside each critique. The source check remained open, and three follow-up prompts received no separate responses. | `security/scenarios.md`, report Sec. 6.3 |

## 3. Contribution row (form section 5)

| Member | Responsibility | Real outputs | Evidence | Proposed share |
|---|---|---|---|---|
| Tin | Tools and permissions (`tools/`), security (`security/`), attack evaluation, related work; report Sections 2, 3 R2, 6 | D2: lookup, permissions, sanitizer, threat model. D3: 31 sourced records, audit, 16 cases/harness, look-alike fix, input guard, 3 scenarios, frozen Gemini run (AT-14 structural gap, 15 attacks failed), source checks, report/audit, requirement mapping and demo protocol. Codex completed the delegated review with 57 AI labels. Tín collected feedback from a learner in another group during a walkthrough of a saved response. | PR #3, #19, #25, #31, #33; `security/results/d3-freeze/REVIEW.md`; `tin_delegated_review.md`; `security/scenarios.md` | 25%, retained under Tin's delegated-completion instruction on 03/12 |

## 4. AI-use statement (Tin) - to complete honestly

- **Tools:** Claude Code (Anthropic), as recorded in the earlier D3 draft and commit
  co-author lines; exact model version not independently checked here. OpenAI Codex
  assisted D2 implementation/report conversion and the 01-02/12 D3 handoff.
- **Used for:** writing the audit log, attack cases, harness, input check and their
  tests; looking up benchmark numbers in the arXiv HTML tables of the corpus papers;
  drafting docs and report Sections 2, 3 R2 and 6. D3 commits written with AI help carry a
  `Co-Authored-By: Claude` line.
- **Verification actually performed with Codex:** 222 tests passed on `b4db009` on
  02/12; the 16 frozen Gemini case logs, linked traces and audit IDs were checked;
  primary-source checks are recorded in `tin_reference_check.md`. Codex rebuilt the
  current report for page/reference checking, scanned working files and Git history
  for key/token patterns, and checked public evidence URLs without authentication.
  Results and limitations are in `tin_closeout_audit.md`.
- **Delegated review:** Tin explicitly asked Codex to perform the review in his place on 02/12. Tin provided the local API key;
  the commands, source checks and audits above were performed by Codex. No independent
  manual paper reading, human labels, walkthrough feedback or video recording is
  claimed on Tin's behalf. On 03/12 Tin renewed the delegation for remaining work,
  except the walkthrough, and the existing 25% allocation is retained under that
  instruction. Group review is needed for the method change from plan 1b/1c;
  the diagnostic remains human--AI, not human--human agreement.

## Review được ủy quyền, cập nhật 02/12

Tín đã yêu cầu Codex review thay. Review code/log/nguồn và 15 ca/57 nhãn đã xong,
chi tiết `tin_delegated_review.md`. Đây là nhãn Codex trong `sheet_codex.csv`;
không khai là nhãn chấm tay của Tín. Codex–judge 54/57, kappa 0,83; Tâm–Codex
45/57, kappa 0,00. AI-use và report đã ghi đúng provenance.
