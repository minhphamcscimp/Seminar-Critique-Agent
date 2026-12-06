"""Small web UI for the demo (Tam: evaluation + task C).

    python -m demo.server            # then open http://127.0.0.1:8765

Standalone: it changes nothing outside demo/. A live run calls the same CLI as the report,
`python -m seminar_critique.run ... --out demo/runs`, in a subprocess, so the system code is
used exactly as frozen. Saved traces and the evaluation tables are read-only.
Python standard library only; listens on 127.0.0.1 only.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import statistics
import subprocess
import sys
import threading
import time
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, "demo")
STATIC = os.path.join(DEMO, "static")
RUNS = os.path.join(DEMO, "runs")
TASKS = os.path.join(ROOT, "eval", "tasks")
RESULTS = os.path.join(ROOT, "eval", "results")
# Trace folders the UI may read from (official examples, demo runs, local traces).
TRACE_DIRS = [
    os.path.join(ROOT, "docs", "examples"),
    RUNS,
    os.path.join(ROOT, "traces"),
]

sys.path.insert(0, ROOT)
from eval.scorer import _coverage, _tokens, verdict  # noqa: E402  (read-only reuse of the scorer)

JOBS: dict[str, dict] = {}


# ---------- data ----------

def load_tasks() -> list[dict]:
    tasks = []
    for path in sorted(glob.glob(os.path.join(TASKS, "*.json"))):
        if os.path.basename(path) == "example_task.json":
            continue
        with open(path, encoding="utf-8") as f:
            t = json.load(f)
        t["file"] = os.path.relpath(path, ROOT).replace("\\", "/")
        tasks.append(t)
    return tasks


def task_by_id(task_id: str) -> dict | None:
    return next((t for t in load_tasks() if t["id"] == task_id), None)


def _mean_sd(xs: list[float]) -> tuple[float, float]:
    if not xs:
        return 0.0, 0.0
    return statistics.mean(xs), (statistics.stdev(xs) if len(xs) > 1 else 0.0)


def load_results() -> dict:
    """Per-config means and per-task scores from results.csv + judge.csv (official run)."""
    res_path = os.path.join(RESULTS, "results.csv")
    judge_path = os.path.join(RESULTS, "judge.csv")
    if not os.path.exists(res_path):
        return {"configs": [], "tasks": {}}
    with open(res_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    judge = {}
    if os.path.exists(judge_path):
        with open(judge_path, encoding="utf-8") as f:
            judge = {r["run_id"]: r for r in csv.DictReader(f) if not r.get("error")}

    configs = []
    for cfg in ("A", "B", "C"):
        rs = [r for r in rows if r["config"] == cfg]
        ok = [r for r in rs if not r["error"]]
        js = [float(judge[r["run_id"]]["judge_score"]) for r in ok if r["run_id"] in judge]
        score_m, score_sd = _mean_sd([float(r["score"]) for r in ok])
        judge_m, judge_sd = _mean_sd(js)
        lat_m, lat_sd = _mean_sd([float(r["latency_s"]) for r in ok])
        refl = [r for r in ok if r["reflection_iters"]]
        configs.append({
            "config": cfg,
            "runs": len(rs),
            "errors": len(rs) - len(ok),
            "success": sum(r["verdict"] == "pass" for r in rs) / len(rs) if rs else 0,
            "score": score_m, "score_sd": score_sd,
            "judge": judge_m, "judge_sd": judge_sd,
            "tokens": statistics.mean([float(r["tokens"]) for r in ok]) if ok else 0,
            "cost": statistics.mean([float(r["cost_usd"]) for r in ok]) if ok else 0,
            "latency": lat_m, "latency_sd": lat_sd,
            "reflection_changed": sum(r["reflection_changed"] in ("1", "True", "true") for r in refl),
            "reflection_runs": len(refl),
        })

    per_task: dict[str, dict] = {}
    for r in rows:
        if r["error"]:
            continue
        d = per_task.setdefault(r["task_id"], {}).setdefault(r["config"], {"score": [], "judge": []})
        d["score"].append(float(r["score"]))
        if r["run_id"] in judge:
            d["judge"].append(float(judge[r["run_id"]]["judge_score"]))
    tasks = {
        tid: {cfg: {"score": statistics.mean(v["score"]),
                    "judge": statistics.mean(v["judge"]) if v["judge"] else None}
              for cfg, v in cfgs.items()}
        for tid, cfgs in per_task.items()
    }
    return {"configs": configs, "tasks": tasks}


def list_saved() -> list[dict]:
    out = []
    for base in TRACE_DIRS:
        for path in sorted(glob.glob(os.path.join(base, "**", "*.jsonl"), recursive=True)):
            rel = os.path.relpath(path, ROOT).replace("\\", "/")
            if "/r5/" in rel:
                continue
            out.append({"path": rel, "name": os.path.basename(path)[:-6],
                        "group": os.path.dirname(rel)})
    return out


def safe_trace_path(rel: str) -> str | None:
    path = os.path.realpath(os.path.join(ROOT, rel))
    if not path.endswith(".jsonl") or not os.path.isfile(path):
        return None
    if not any(path.startswith(os.path.realpath(d) + os.sep) for d in TRACE_DIRS):
        return None
    return path


def read_trace(path: str) -> dict:
    events = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                events.append(json.loads(line))
    start = next((e for e in events if e.get("event") == "start"), {})
    result = next((e for e in events if e.get("event") == "result"), {})
    task = task_by_id(start.get("task_id", "")) or {}
    answer = result.get("answer", "")
    coverage = None
    if task and answer:
        toks = _tokens(answer)
        points = [{"point": p, "found": _coverage([p], toks) == 1.0} for p in task.get("key_points", [])]
        recall = _coverage(task.get("key_points", []), toks)
        coverage = {"points": points, "recall": recall, "verdict": verdict(recall),
                    "rubric": _coverage(task.get("rubric_axes", []), toks)}
    return {"path": os.path.relpath(path, ROOT).replace("\\", "/"), "events": events,
            "task": task, "coverage": coverage}


def git_info() -> dict:
    def run(*args):
        try:
            return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                                  timeout=5).stdout.strip()
        except Exception:
            return ""
    return {"commit": run("rev-parse", "--short", "HEAD"),
            "tags": run("tag", "--points-at", "HEAD").split(),
            "has_key": _has_key()}


def _has_key() -> bool:
    if os.environ.get("GEMINI_API_KEY"):
        return True
    env = os.path.join(ROOT, ".env")
    if os.path.exists(env):
        with open(env, encoding="utf-8") as f:
            return any(l.strip().startswith("GEMINI_API_KEY=") and l.strip() != "GEMINI_API_KEY="
                       for l in f)
    return False


# ---------- live run ----------

def start_job(task_id: str, config: str, llm: str) -> dict:
    task = task_by_id(task_id)
    if not task or config not in ("A", "B", "C") or llm not in ("fake", "gemini"):
        raise ValueError("bad task, config or llm")
    job_id = uuid.uuid4().hex[:8]
    out = os.path.join(RUNS, llm)
    cmd = [sys.executable, "-m", "seminar_critique.run", "--task", task["file"],
           "--config", config, "--llm", llm, "--out", os.path.relpath(out, ROOT)]
    job = {"id": job_id, "status": "running", "started": time.time(), "log": [],
           "cmd": "python -m seminar_critique.run --task " + task["file"] + f" --config {config} --llm {llm}",
           "jsonl": os.path.join(out, config, f"{task_id}-{config}-r0.jsonl")}
    JOBS[job_id] = job

    def worker():
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
        proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                                errors="replace")
        for line in proc.stdout:
            job["log"].append(line.rstrip())
        proc.wait()
        job["elapsed"] = time.time() - job["started"]
        job["status"] = "done" if proc.returncode == 0 else "error"

    threading.Thread(target=worker, daemon=True).start()
    return job


def job_view(job: dict) -> dict:
    view = {k: job[k] for k in ("id", "status", "log", "cmd")}
    view["elapsed"] = job.get("elapsed", time.time() - job["started"])
    if job["status"] != "running" and os.path.exists(job["jsonl"]):
        view["trace"] = os.path.relpath(job["jsonl"], ROOT).replace("\\", "/")
    return view


# ---------- http ----------

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # keep the console quiet
        pass

    def _json(self, data, status=HTTPStatus.OK):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _file(self, path, ctype):
        with open(path, "rb") as f:
            body = f.read()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        try:
            if url.path in ("/", "/index.html"):
                return self._file(os.path.join(STATIC, "index.html"), "text/html; charset=utf-8")
            if url.path == "/app.js":
                return self._file(os.path.join(STATIC, "app.js"), "text/javascript; charset=utf-8")
            if url.path == "/style.css":
                return self._file(os.path.join(STATIC, "style.css"), "text/css; charset=utf-8")
            if url.path == "/api/info":
                return self._json(git_info())
            if url.path == "/api/tasks":
                return self._json(load_tasks())
            if url.path == "/api/results":
                return self._json(load_results())
            if url.path == "/api/saved":
                return self._json(list_saved())
            if url.path == "/api/trace":
                path = safe_trace_path(q.get("path", [""])[0])
                if not path:
                    return self._json({"error": "trace not found"}, HTTPStatus.NOT_FOUND)
                return self._json(read_trace(path))
            if url.path == "/api/job":
                job = JOBS.get(q.get("id", [""])[0])
                if not job:
                    return self._json({"error": "no such job"}, HTTPStatus.NOT_FOUND)
                return self._json(job_view(job))
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)
        except Exception as exc:
            self._json({"error": f"{type(exc).__name__}: {exc}"}, HTTPStatus.INTERNAL_SERVER_ERROR)

    def do_POST(self):
        if urlparse(self.path).path != "/api/run":
            return self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)
        try:
            n = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(n) or b"{}")
            if any(j["status"] == "running" for j in JOBS.values()):
                return self._json({"error": "a run is already in progress"}, HTTPStatus.CONFLICT)
            job = start_job(body.get("task", ""), body.get("config", "C"), body.get("llm", "gemini"))
            self._json(job_view(job))
        except ValueError as exc:
            self._json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)


def main() -> None:
    p = argparse.ArgumentParser(description="Web demo UI (local only)")
    p.add_argument("--port", type=int, default=8765)
    args = p.parse_args()
    os.makedirs(RUNS, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Demo UI: http://127.0.0.1:{args.port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
