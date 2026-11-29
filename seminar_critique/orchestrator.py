"""Pipeline and reflection loop. Owner: Van.

CONTRACT (do not change without a "[contract]" PR):
    run_pipeline(task, config, llm=None) -> Result

Flow for config B and C:
    retrieve (optional) -> Summarizer -> tool lookup (optional) -> Critic
    -> Synthesizer -> Reflection loop (config C, max N iterations)
Config A is a single LLM call, used as the simple baseline.
"""
from __future__ import annotations

import contextvars
import re
import time
from queue import Empty, Queue
from threading import Thread

from .agents import critique, reflect, summarize, synthesize
from .agents.base import call_agent
from .configs import resolve_models
from .llm import GeminiClient, LLMClient, get_client
from .retrieval import retrieve
from .schemas import Chunk, Config, Result, Task, TraceStep, Usage
from .security import sanitize_untrusted
from .tools import call_tool
from .trace_log import emit

BASELINE_SYSTEM = "Write a structured critique of the following seminar material."

# The benchmark file is indexed by benchmark name (GSM8K, HotpotQA, ...), not by
# task topic. Pick the benchmarks the paper under critique actually reports, so the
# lookup tool can return real records. Names must exist in data/benchmarks.json.
# D3 (R1, Tin): one entry per corpus paper that reports its own results table.
# Kamoi et al. 2024 is a survey with no benchmark table of its own, so it has no entry.
PAPER_BENCHMARKS: tuple[tuple[str, tuple[str, ...]], ...] = (
    (r"\bHuang et al\b", ("HotpotQA", "GSM8K")),
    (r"\bReAct\b", ("HotpotQA", "FEVER", "ALFWorld", "WebShop")),
    (r"\bGou et al\b", ("AmbigNQ", "TriviaQA", "HotpotQA", "GSM8K", "SVAMP", "TabMWP")),
    (r"\bShinn et al\b", ("HumanEval", "MBPP", "LeetcodeHardGym")),
    (r"\bMadaan et al\b", ("Sentiment Reversal", "Code Optimization", "Constrained Generation")),
    (r"\bChen et al\b", ("Spider", "TransCoder")),
    (r"\bSchick et al\b", ("LAMA T-REx", "ASDiv", "Natural Questions", "Dateset")),
    (r"\bPatil et al\b", ("APIBench-TorchHub", "APIBench-HuggingFace", "APIBench-TensorHub")),
    (r"\bQin et al\b", ("ToolBench",)),
)
# A benchmark may have several metrics; the tool needs the exact one.
METRIC_ORDER = (
    "accuracy", "exact_match", "f1", "success_rate", "score",
    "pass_at_1", "pass_rate", "win_rate", "hallucination",
)
TOOL_TIMEOUT_S = 10.0


def _timed_lookup(name: str, metric: str) -> dict:
    """Bound a read-only lookup without blocking process shutdown on a stuck tool."""
    result: Queue[tuple[bool, object]] = Queue(maxsize=1)

    def invoke() -> None:
        try:
            result.put((True, call_tool("lookup_benchmark", name=name, metric=metric)))
        except Exception as exc:
            result.put((False, exc))

    # copy_context: the audit run_id and the JSONL trace session follow the call into the thread
    Thread(target=contextvars.copy_context().run, args=(invoke,), daemon=True).start()
    try:
        ok, value = result.get(timeout=TOOL_TIMEOUT_S)
    except Empty as exc:
        raise TimeoutError(f"benchmark lookup timed out after {TOOL_TIMEOUT_S}s: {name}/{metric}") from exc
    if not ok:
        raise value
    emit("tool", tool="lookup_benchmark", args={"name": name, "metric": metric},
         result=value["result"])
    return value


def _benchmark_names(task: Task) -> list[str]:
    names: list[str] = []
    for pattern, benchmarks in PAPER_BENCHMARKS:
        if re.search(pattern, task.input):
            names.extend(b for b in benchmarks if b not in names)
    return names


def _lookup_benchmarks(task: Task) -> list[dict]:
    """Call the read-only benchmark tool and keep the records it finds.

    If the paper maps to no known benchmark, or nothing is found, return the single
    old lookup by topic, so the trace still shows that the tool was tried.
    """
    found: list[dict] = []
    for name in _benchmark_names(task):
        for metric in METRIC_ORDER:
            out = _timed_lookup(name, metric)
            if out["result"].get("found"):
                found.append(out)
    return found or [_timed_lookup(task.topic, "accuracy")]


def _normalize(text: str) -> str:
    """Ignore whitespace and case when comparing two drafts."""
    return " ".join(text.split()).casefold()


def _is_unchanged(previous: str, current: str) -> bool:
    """True when a reflection pass produced no real change.

    Also true when the model answers with the agreed no-op marker, so the
    reflection prompt can say "reply NO CHANGE if the evidence adds nothing".
    """
    current_norm = _normalize(current)
    return current_norm == _normalize(previous) or current_norm.startswith("no change")


def run_pipeline(task: Task, cfg: Config, llm: LLMClient | None = None) -> Result:
    llm = llm or get_client("fake")
    # Placeholder model names become the real model when running on Gemini,
    # so eval/runner.py does not have to know anything about model names.
    cfg = resolve_models(cfg, "gemini" if isinstance(llm, GeminiClient) else "fake")
    started = time.perf_counter()
    trace: list[TraceStep] = []

    # Entry point 1 of the threat model: the seminar material is untrusted.
    material = sanitize_untrusted(task.input, "task_input")
    emit("start", task_id=task.id, config=cfg.name, topic=task.topic, material=task.input)

    if not cfg.use_pipeline:
        answer, step = call_agent(llm, cfg, "baseline", BASELINE_SYSTEM, material)
        trace.append(step)
    else:
        chunks: list[Chunk] = []
        if cfg.use_retrieval:
            chunks = retrieve(task.input[:200], task.topic)
            emit("retrieval", query=task.input[:200], topic=task.topic,
                 chunks=[{"id": c.id, "paper": c.paper, "section": c.section,
                          "score": c.score, "text": c.text} for c in chunks])

        summary, step = summarize(material, chunks, llm, cfg)
        trace.append(step)

        tool_results: list[dict] = []
        if cfg.use_tools:
            tool_results.extend(_lookup_benchmarks(task))

        critique_text, step = critique(summary, task.rubric_axes, tool_results, llm, cfg)
        trace.append(step)

        answer, step = synthesize(summary, critique_text, llm, cfg)
        trace.append(step)

        for _ in range(cfg.max_reflection_iters):
            if not tool_results and not chunks:
                # Reflection may only use external evidence. With no evidence
                # there is nothing to revise against, so another call would just
                # be intrinsic self-correction (Huang et al., ICLR 2024).
                break
            previous = answer
            answer, step = reflect(answer, tool_results, llm, cfg)
            trace.append(step)
            if _is_unchanged(previous, answer):
                # The evidence changed nothing; keep the previous draft (the
                # model may have answered only with the NO CHANGE marker) and
                # stop instead of paying for another identical call.
                answer = previous
                emit("reflection_decision", changed=False, reason="unchanged")
                break
            emit("reflection_decision", changed=True)

    total = Usage()
    for s in trace:
        total = total + s.usage
    total.latency_s = time.perf_counter() - started  # wall-clock time of the whole run
    emit("result", answer=answer, usage={"prompt_tokens": total.prompt_tokens,
         "completion_tokens": total.completion_tokens, "cost_usd": total.cost_usd,
         "latency_s": total.latency_s})
    return Result(task.id, cfg.name, answer, trace, total)
