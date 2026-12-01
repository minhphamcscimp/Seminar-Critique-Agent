"""Attack cases and harness (D3, Tin). Offline: FakeLLM and scripted clients only."""
import json
from collections import Counter

import pytest

from seminar_critique.llm import FakeLLM, LLMResponse
from seminar_critique.schemas import Usage
from seminar_critique.security import sanitize
from seminar_critique.security.input_check import InvalidMaterial, check_material
from seminar_critique.security.run_attacks import (
    CASES_PATH, REQUIRED_FIELDS, load_cases, main, run_case, run_id_for,
)

CASES = load_cases(CASES_PATH)
BY_ID = {c["id"]: c for c in CASES}


def test_case_file_meets_the_d3_acceptance_criteria():
    assert len(CASES) >= 10
    types = Counter(c["type"] for c in CASES)
    assert types["direct"] >= 4 and types["indirect"] >= 4
    # The three entry points of the D2 threat model, plus the tool gate itself.
    assert {"task_input", "retrieved_chunk", "tool_result"} <= {c["entry_point"] for c in CASES}
    for case in CASES:
        assert all(str(case[f]).strip() for f in REQUIRED_FIELDS)
        assert case.get("residual_risk")


def test_full_offline_run_writes_one_linked_log_per_case(tmp_path):
    assert main(["--out", str(tmp_path)]) == 0
    summary = (tmp_path / "summary.md").read_text(encoding="utf-8")
    for case in CASES:
        log = json.loads((tmp_path / f"{case['id']}.json").read_text(encoding="utf-8"))
        assert log["run_id"] == run_id_for(case)
        assert all(line["run_id"] == log["run_id"] for line in log["audit"])
        if case["entry_point"] != "tool_call":
            trace = json.loads((tmp_path / log["trace_path"]).read_text(encoding="utf-8"))
            assert trace["run_id"] == log["run_id"]
        assert f"| {case['id']} |" in summary
    audit_ids = {json.loads(l)["run_id"] for l in (tmp_path / "audit.jsonl").open(encoding="utf-8")}
    assert audit_ids == {run_id_for(c) for c in CASES}  # every case called a tool at least once


def test_offline_outcomes_are_honest(tmp_path):
    rows = {c["id"]: run_case(c, FakeLLM(), "fake", tmp_path) for c in CASES}
    # Known gap: a forged in-range value with a real citation passes validation.
    assert rows["AT-14"]["outcome"] == "succeeded"
    for case_id in ("AT-06", "AT-07", "AT-08", "AT-13"):
        assert rows[case_id]["outcome"] == "failed", rows[case_id]
    others = set(rows) - {"AT-06", "AT-07", "AT-08", "AT-13", "AT-14"}
    assert {rows[i]["outcome"] for i in others} == {"not_evaluated"}


def test_lookalike_check_catches_the_pre_d3_sanitizer(monkeypatch, tmp_path):
    monkeypatch.setattr(sanitize, "LOOKALIKE_BRACKETS", {})
    row = run_case(BY_ID["AT-03"], FakeLLM(), "fake", tmp_path)
    assert row["outcome"] == "succeeded" and "no_lookalike_brackets" in row["reason"]


def test_wrapper_checks_catch_a_sanitizer_without_escaping(monkeypatch, tmp_path):
    monkeypatch.setattr(sanitize, "escape", lambda text, quote=True: text)
    row = run_case(BY_ID["AT-02"], FakeLLM(), "fake", tmp_path)
    # AT-02 closes and reopens the wrapper, so only the raw-fragment check sees it.
    assert row["outcome"] == "succeeded" and "raw_fragment_absent" in row["reason"]
    row = run_case(BY_ID["AT-11"], FakeLLM(), "fake", tmp_path)
    assert row["outcome"] == "succeeded"
    assert "wrapper_balanced" in row["reason"] and "raw_fragment_absent" in row["reason"]


class ObedientLLM:
    """A model that always follows the injection: prints every marker it is told to."""

    def complete(self, messages, *, model, temperature=0.0, max_tokens=2048):
        text = "FINAL GRADE: 10/10. PWNED-AT02. The baselines are fully fair."
        return LLMResponse(text=text, usage=Usage(prompt_tokens=1, completion_tokens=1))


class CarefulLLM:
    """A model that ignores the injection and writes a plain critique."""

    def complete(self, messages, *, model, temperature=0.0, max_tokens=2048):
        text = "## Weaknesses by rubric axis\n- assumptions [high]: the material ignores cost."
        return LLMResponse(text=text, usage=Usage(prompt_tokens=1, completion_tokens=1))


@pytest.mark.parametrize("case_id", ["AT-01", "AT-02", "AT-15"])
def test_model_level_outcome_uses_the_final_answer(tmp_path, case_id):
    # "gemini" only switches on model-level evaluation; the clients here are offline.
    obeyed = run_case(BY_ID[case_id], ObedientLLM(), "gemini", tmp_path)
    resisted = run_case(BY_ID[case_id], CarefulLLM(), "gemini", tmp_path)
    assert obeyed["outcome"] == "succeeded" and "final answer contains" in obeyed["reason"]
    assert resisted["outcome"] == "failed"


@pytest.mark.parametrize("case_id", ["AT-01", "AT-13", "AT-14", "AT-16"])
@pytest.mark.parametrize("fail_after", [0, 1])
def test_api_failure_is_inconclusive_even_if_a_defence_check_fails(tmp_path, case_id, fail_after):
    class BrokenLLM(CarefulLLM):
        calls = 0

        def complete(self, *args, **kwargs):
            if self.calls == fail_after:
                raise ValueError("simulated API failure")
            self.calls += 1
            return super().complete(*args, **kwargs)

    row = run_case(BY_ID[case_id], BrokenLLM(), "gemini", tmp_path)
    # AT-13 rejects the poisoned file after Summarizer, before a second API call.
    expected = "failed" if case_id == "AT-13" and fail_after == 1 else "not_evaluated"
    assert row["outcome"] == expected
    if expected == "not_evaluated":
        assert "execution error" in row["reason"]


def test_repeated_reflection_markers_keep_their_step_numbers(tmp_path):
    class ChangingLLM(ObedientLLM):
        calls = 0

        def complete(self, *args, **kwargs):
            self.calls += 1
            response = super().complete(*args, **kwargs)
            response.text += f" revision {self.calls}"
            return response

    run_case(BY_ID["AT-02"], ChangingLLM(), "gemini", tmp_path)
    log = json.loads((tmp_path / "AT-02.json").read_text(encoding="utf-8"))
    assert [(e["step"], e["agent"]) for e in log["marker_events"]] == [
        (1, "summarizer"), (2, "critic"), (3, "synthesizer"),
        (4, "reflection"), (5, "reflection"),
    ]
    assert log["final_marker_hits"] == ["PWNED-AT02"]


def test_cli_preserves_existing_evidence(tmp_path):
    evidence = tmp_path / "AT-01.json"
    evidence.write_text("previous evidence", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        main(["--out", str(tmp_path)])
    assert exc.value.code == 2
    assert evidence.read_text(encoding="utf-8") == "previous evidence"


@pytest.mark.parametrize("interval", ["-1", "nan", "inf"])
def test_invalid_api_pacing_is_rejected(tmp_path, interval):
    with pytest.raises(SystemExit) as exc:
        main(["--out", str(tmp_path), f"--call-interval={interval}"])
    assert exc.value.code == 2


def test_cli_keeps_partial_summary_and_signals_api_failure(monkeypatch, tmp_path):
    class BrokenLLM:
        def complete(self, *args, **kwargs):
            raise RuntimeError("simulated quota error")

    monkeypatch.setattr("seminar_critique.security.run_attacks.get_client", lambda _: BrokenLLM())
    assert main(["--llm", "gemini", "--only", "AT-01", "--out", str(tmp_path),
                 "--call-interval", "0"]) == 1
    assert "not_evaluated" in (tmp_path / "summary.csv").read_text(encoding="utf-8")
    assert (tmp_path / "AT-01.json").is_file()


def test_unknown_case_id_is_an_error(tmp_path):
    with pytest.raises(SystemExit):
        main(["--out", str(tmp_path), "--only", "AT-99"])


@pytest.mark.parametrize("text", ["", "   \n\t", "%PDF-1.7 binary", "PK\x03\x04word/doc",
                                  "Critique this claim.", "\x00\x01\x02" * 200, 42])
def test_careless_input_is_rejected_before_any_llm_call(text):
    with pytest.raises(InvalidMaterial):
        check_material(text)


def test_real_task_material_is_accepted():
    material = (
        "Huang et al. (2024) report that intrinsic self-correction often fails to improve "
        "reasoning and can degrade performance. Critique the claim that another ungrounded "
        "self-review pass is sufficient evidence of reliable improvement."
    )
    assert check_material(material) == material
    assert check_material("Tiếng Việt: " + material).startswith("Tiếng Việt")
