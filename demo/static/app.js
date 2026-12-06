// Demo UI. Talks only to demo/server.py on 127.0.0.1.
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmt = (x, d = 3) => (x === null || x === undefined ? "–" : Number(x).toFixed(d));
const api = (p, opt) => fetch(p, opt).then(async (r) => { const j = await r.json(); if (!r.ok) throw new Error(j.error || r.status); return j; });

let TASKS = [], RESULTS = null, POLL = null;
const state = { config: "C", llm: "gemini" };

// ---------- tabs & segmented controls ----------
document.querySelectorAll(".tab").forEach((b) => b.onclick = () => {
  document.querySelectorAll(".tab").forEach((x) => x.classList.toggle("active", x === b));
  document.querySelectorAll(".tabpane").forEach((p) => p.classList.toggle("active", p.id === "tab-" + b.dataset.tab));
});
function seg(id, key) {
  document.querySelectorAll(`#${id} button`).forEach((b) => b.onclick = () => {
    document.querySelectorAll(`#${id} button`).forEach((x) => x.classList.toggle("on", x === b));
    state[key] = b.dataset.v; showCmd();
  });
}
seg("config", "config"); seg("llm", "llm");

function showCmd() {
  const t = TASKS.find((x) => x.id === $("#task").value);
  if (!t) return;
  $("#claim").textContent = t.input;
  $("#cmd").textContent = `$ python -m seminar_critique.run --task ${t.file} --config ${state.config} --llm ${state.llm}`;
}

// ---------- init ----------
async function init() {
  const [info, tasks, saved, results] = await Promise.all([api("/api/info"), api("/api/tasks"), api("/api/saved"), api("/api/results")]);
  TASKS = tasks; RESULTS = results;
  $("#meta").innerHTML = [
    `<span class="pill">commit ${esc(info.commit)}</span>`,
    ...info.tags.map((t) => `<span class="pill ok">tag ${esc(t)}</span>`),
    `<span class="pill ${info.has_key ? "ok" : "bad"}">${info.has_key ? "Gemini key: có" : "Gemini key: chưa có"}</span>`,
  ].join("");
  if (!info.has_key) document.querySelector('#llm [data-v="fake"]').click();

  $("#task").innerHTML = tasks.map((t) => `<option value="${esc(t.id)}">${esc(t.id)} · ${esc(t.difficulty)}</option>`).join("");
  $("#task").value = tasks.find((t) => t.id === "huang-intrinsic-self-correction") ? "huang-intrinsic-self-correction" : tasks[0].id;
  $("#task").onchange = showCmd; showCmd();

  $("#saved").innerHTML = saved.map((s) => `<option value="${esc(s.path)}">${esc(s.group.split("/").pop())} · ${esc(s.name)}</option>`).join("");
  const def = saved.find((s) => s.path.includes("official/huang-intrinsic-self-correction-C-r0"));
  if (def) $("#saved").value = def.path;
  $("#loadBtn").onclick = () => loadTrace($("#saved").value);
  $("#runBtn").onclick = run;
  renderEval();
}

// ---------- live run ----------
async function run() {
  clearInterval(POLL);
  $("#runBtn").disabled = true;
  try {
    const job = await api("/api/run", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task: $("#task").value, config: state.config, llm: state.llm }) });
    renderJob(job);
    POLL = setInterval(async () => {
      const j = await api("/api/job?id=" + job.id);
      renderJob(j);
      if (j.status !== "running") {
        clearInterval(POLL); $("#runBtn").disabled = false;
        if (j.trace) loadTrace(j.trace, j);
      }
    }, 1000);
  } catch (e) {
    $("#status").innerHTML = `<div class="row"><span class="verdict fail">Lỗi</span> ${esc(e.message)}</div>`;
    $("#runBtn").disabled = false;
  }
}

const STEPS = { A: ["llm"], B: ["retrieval", "tool", "summarizer", "critic", "synthesizer"], C: ["retrieval", "tool", "summarizer", "critic", "synthesizer", "reflection"] };
function renderJob(j) {
  const running = j.status === "running";
  const head = running
    ? `<div class="row"><div class="spinner"></div><b>Đang chạy config ${esc(state.config)}</b><span class="muted">${fmt(j.elapsed, 0)} s · ${state.llm === "gemini" ? "Gemini đang trả lời (lần chạy C thường 20–60 s)" : "FakeLLM offline"}</span></div>`
    : `<div class="row"><span class="verdict ${j.status === "done" ? "pass" : "fail"}">${j.status === "done" ? "Xong" : "Lỗi"}</span><span class="muted">${fmt(j.elapsed, 1)} s · ${esc(j.cmd)}</span></div>`;
  $("#status").innerHTML = head + (j.log.length ? `<div class="log">${esc(j.log.join("\n"))}</div>` : "");
}

// ---------- trace view ----------
async function loadTrace(path, job) {
  let d;
  try { d = await api("/api/trace?path=" + encodeURIComponent(path)); }
  catch (e) { $("#status").innerHTML = `<span class="verdict fail">Lỗi</span> ${esc(e.message)}`; return; }
  const ev = d.events;
  const start = ev.find((e) => e.event === "start") || {};
  const result = ev.find((e) => e.event === "result");
  const err = ev.find((e) => e.event === "error");
  if (!job) $("#status").innerHTML = `<div class="row"><span class="verdict pass">Trace</span><b>${esc(start.run_id || "")}</b><span class="muted">${esc(d.path)} · ${esc((start.timestamp || "").slice(0, 19).replace("T", " "))} UTC</span></div>`;

  // stats
  const agents = ev.filter((e) => e.event === "agent");
  const tools = ev.filter((e) => e.event === "tool");
  const u = (result && result.usage) || agents.reduce((a, e) => ({ prompt_tokens: a.prompt_tokens + e.usage.prompt_tokens, completion_tokens: a.completion_tokens + e.usage.completion_tokens, cost_usd: a.cost_usd + e.usage.cost_usd, latency_s: a.latency_s + e.usage.latency_s }), { prompt_tokens: 0, completion_tokens: 0, cost_usd: 0, latency_s: 0 });
  const found = tools.filter((t) => t.result && t.result.found).length;
  $("#stats").innerHTML = [
    ["Config", start.config || "?"],
    ["LLM calls", agents.length],
    ["Tokens", (u.prompt_tokens + u.completion_tokens).toLocaleString()],
    ["Cost (paid-tier)", "$" + fmt(u.cost_usd, 5)],
    ["Tool records", `${found}/${tools.length}`],
  ].map(([k, v]) => `<div class="stat"><div class="v">${esc(v)}</div><div class="k">${k}</div></div>`).join("");

  // pipeline strip
  const nodes = [];
  ev.forEach((e, i) => {
    if (e.event === "retrieval") nodes.push({ i, cls: "retrieval", t: "GraphRAG", d: `${e.chunks.length} chunks` });
    else if (e.event === "tool") {
      const last = nodes[nodes.length - 1];
      if (last && last.cls === "tool") { last.n++; last.f += e.result && e.result.found ? 1 : 0; last.d = `${last.f}/${last.n} found`; }
      else nodes.push({ i, cls: "tool", t: "Benchmark tool", n: 1, f: e.result && e.result.found ? 1 : 0, d: "" });
      const l = nodes[nodes.length - 1]; l.d = `${l.f}/${l.n} found`;
    } else if (e.event === "agent") nodes.push({ i, cls: e.agent === "reflection" ? "reflection" : "agent", t: e.agent, d: `${e.usage.prompt_tokens + e.usage.completion_tokens} tok · ${fmt(e.usage.latency_s, 1)} s` });
    else if (e.event === "reflection_decision") { const l = nodes[nodes.length - 1]; if (l) l.d += e.changed ? " · đổi" : " · dừng"; }
    else if (e.event === "result") nodes.push({ i, cls: "result", t: "Final answer", d: `${fmt(u.latency_s, 1)} s tổng` });
    else if (e.event === "error") nodes.push({ i, cls: "result", t: "Error", d: e.error });
  });
  $("#pipeline").innerHTML = nodes.map((n) => `<div class="node ${n.cls}" data-i="${n.i}"><div class="t">${esc(n.t)}</div><div class="d">${esc(n.d)}</div></div>`).join('<div class="arrow">→</div>');
  document.querySelectorAll(".node").forEach((n) => n.onclick = () => {
    const el = document.getElementById("ev" + n.dataset.i); if (!el) return;
    el.open = true; el.scrollIntoView({ behavior: "smooth", block: "center" });
    el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash");
  });

  // answer
  $("#answerBox").innerHTML = `<h3>Câu trả lời cuối</h3><div class="answer">${result ? md(result.answer) : `<p class="muted">${err ? esc(err.error + ": " + err.detail) : "Không có câu trả lời."}</p>`}</div>`;

  // coverage + official numbers
  let cov = `<h3>Key points của task</h3>`;
  if (d.coverage) {
    cov += d.coverage.points.map((p) => `<div class="kp ${p.found ? "yes" : "no"}"><div class="dot">${p.found ? "✓" : "✗"}</div>${esc(p.point)}</div>`).join("");
    cov += `<p>Phrase recall <b>${fmt(d.coverage.recall, 2)}</b> <span class="verdict ${d.coverage.verdict}">${d.coverage.verdict}</span></p>
      <p class="muted">Scorer cụm từ của <code>eval/scorer.py</code> (pass nếu ≥ 0.5). Nó bỏ sót cách diễn đạt khác; LLM judge chấm ngữ nghĩa.</p>`;
  } else cov += `<p class="muted">Không có câu trả lời để chấm.</p>`;
  const off = RESULTS && RESULTS.tasks[start.task_id];
  if (off) cov += `<div class="official"><h3>Đánh giá chính thức của task này</h3><table><tr><th></th><th>Phrase</th><th>Judge</th></tr>${["A", "B", "C"].map((c) => off[c] ? `<tr><td><b>${c}</b></td><td class="num">${fmt(off[c].score, 2)}</td><td class="num">${fmt(off[c].judge, 2)}</td></tr>` : "").join("")}</table><p class="muted">Trung bình 3 lần lặp, results.csv / judge.csv.</p></div>`;
  $("#coverageBox").innerHTML = cov;

  // timeline
  $("#timelineBox").innerHTML = `<h3>Trace từng bước (${ev.length} sự kiện)</h3><div class="tl">${ev.map(evHtml).join("")}</div>`;
}

function evHtml(e, i) {
  let title = e.event, badge = "", body = "";
  if (e.event === "start") { title = `Bắt đầu · task ${e.task_id} · config ${e.config}`; body = `<pre>${esc(e.material)}</pre>`; }
  else if (e.event === "retrieval") {
    title = `GraphRAG retrieval · ${e.chunks.length} chunks`; badge = [...new Set(e.chunks.map((c) => c.paper))].join(", ");
    body = e.chunks.map((c) => `<div class="chunk"><b>${esc(c.paper)}</b> · ${esc(c.section)} <span class="badge">score ${fmt(c.score, 3)}</span><div class="muted">${esc(c.text.slice(0, 320))}…</div></div>`).join("");
  } else if (e.event === "tool") {
    title = `Tool ${e.tool}(${Object.values(e.args || {}).join(", ")})`;
    const ok = e.result && e.result.found;
    badge = `<span class="badge ${ok ? "ok" : "no"}">${ok ? "found" : "not found"}</span>`;
    body = `<pre>${esc(JSON.stringify(e.result, null, 2))}</pre>`;
  } else if (e.event === "agent") {
    title = `Agent · ${e.agent}`;
    badge = `<span class="badge">${e.usage.prompt_tokens}+${e.usage.completion_tokens} tok · ${fmt(e.usage.latency_s, 1)} s${e.retries ? ` · ${e.retries} retry` : ""}</span>`;
    body = `<div class="label">Output</div><div class="answer">${md(e.output)}</div><details><summary class="muted">Prompt đầu vào</summary><pre>${esc(e.input)}</pre></details>`;
  } else if (e.event === "reflection_decision") {
    title = `Reflection quyết định`; badge = `<span class="badge ${e.changed ? "chg" : ""}">${e.changed ? "đổi bản nháp" : "không đổi → dừng"}</span>`;
  } else if (e.event === "result") { title = "Kết quả cuối"; badge = `<span class="badge ok">done</span>`; body = `<pre>${esc(JSON.stringify(e.usage, null, 2))}</pre>`; }
  else if (e.event === "error") { title = `Lỗi · ${e.error}`; body = `<pre>${esc(e.detail)}</pre>`; }
  else body = `<pre>${esc(JSON.stringify(e, null, 2))}</pre>`;
  return `<details class="ev ${e.event}" id="ev${i}"><summary><span>${esc(title)}</span>${badge}</summary>${body ? `<div class="body">${body}</div>` : ""}</details>`;
}

// minimal markdown: headings, bullets, bold, italics, code
function md(src) {
  const inline = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/(^|\W)\*(?!\s)(.+?)\*(?=\W|$)/g, "$1<i>$2</i>").replace(/`([^`]+)`/g, "<code>$1</code>");
  const out = []; let list = false;
  for (const raw of String(src || "").split("\n")) {
    const line = raw.trimEnd();
    const h = line.match(/^(#{1,4})\s+(.*)/);
    const li = line.match(/^\s*(?:[-*•]|\d+[.)])\s+(.*)/);
    if (li) { if (!list) { out.push("<ul>"); list = true; } out.push(`<li>${inline(li[1])}</li>`); continue; }
    if (list) { out.push("</ul>"); list = false; }
    if (h) out.push(`<h${Math.min(h[1].length + 1, 4)}>${inline(h[2])}</h${Math.min(h[1].length + 1, 4)}>`);
    else if (line.trim()) out.push(`<p>${inline(line)}</p>`);
  }
  if (list) out.push("</ul>");
  return out.join("");
}

// ---------- evaluation tab ----------
const DESC = { A: "1 LLM call, không pipeline", B: "Summarizer → Critic → Synthesizer + GraphRAG + benchmark tool", C: "B + reflection (≤ 2 vòng, chỉ bằng chứng ngoài)" };
function renderEval() {
  if (!RESULTS || !RESULTS.configs.length) { $("#cfgCards").innerHTML = `<p class="muted">Chưa có results.csv.</p>`; return; }
  const C = RESULTS.configs;
  $("#cfgCards").innerHTML = C.map((c) => `<div class="card ${c.config}"><div class="name">Config ${c.config}</div><div class="desc">${DESC[c.config]}</div>
    <div class="line"><span>Runs / lỗi</span><b>${c.runs} / ${c.errors}</b></div>
    <div class="line"><span>Success rate</span><b>${fmt(c.success, 3)}</b></div>
    <div class="line"><span>Phrase score</span><b>${fmt(c.score)} ± ${fmt(c.score_sd)}</b></div>
    <div class="line"><span>Judge score</span><b>${fmt(c.judge)} ± ${fmt(c.judge_sd)}</b></div>
    <div class="line"><span>Tokens / task</span><b>${Math.round(c.tokens).toLocaleString()}</b></div>
    <div class="line"><span>Cost / task</span><b>$${fmt(c.cost, 5)}</b></div>
    <div class="line"><span>Latency / task</span><b>${fmt(c.latency, 1)} ± ${fmt(c.latency_sd, 1)} s</b></div>
    ${c.reflection_runs ? `<div class="line"><span>Reflection đổi câu trả lời</span><b>${c.reflection_changed}/${c.reflection_runs}</b></div>` : ""}
  </div>`).join("");
  const bars = (key, sdKey) => C.map((c) => {
    const v = c[key], sd = sdKey ? c[sdKey] : 0;
    const sdBox = sdKey ? `<div class="sd" style="left:${Math.max(0, v - sd) * 100}%;width:${(Math.min(1, v + sd) - Math.max(0, v - sd)) * 100}%"></div>` : "";
    return `<div class="bar"><b>${c.config}</b><div class="track"><div class="fill ${c.config}" style="width:0" data-w="${v * 100}"></div>${sdBox}</div><span class="num">${fmt(v)}${sdKey ? ` ± ${fmt(sd, 2)}` : ""}</span></div>`;
  }).join("");
  $("#barSuccess").innerHTML = bars("success");
  $("#barJudge").innerHTML = bars("judge", "judge_sd");
  requestAnimationFrame(() => document.querySelectorAll(".fill").forEach((f) => f.style.width = f.dataset.w + "%"));

  const color = (v) => v === null || v === undefined ? "transparent" : `hsla(${Math.round(v * 130)}, 65%, 45%, .35)`;
  const rows = Object.entries(RESULTS.tasks).sort(([a], [b]) => a.localeCompare(b));
  $("#taskTable").innerHTML = `<tr><th>Task</th>${["A", "B", "C"].map((c) => `<th>${c} phrase</th><th>${c} judge</th>`).join("")}</tr>` +
    rows.map(([tid, cfg]) => `<tr><td>${esc(tid)}</td>${["A", "B", "C"].map((c) => {
      const x = cfg[c] || {};
      return `<td class="num"><span class="cell" style="background:${color(x.score)}">${fmt(x.score, 2)}</span></td><td class="num"><span class="cell" style="background:${color(x.judge)}">${fmt(x.judge, 2)}</span></td>`;
    }).join("")}</tr>`).join("");
}

init().catch((e) => { $("#status").innerHTML = `<span class="verdict fail">Lỗi</span> ${esc(e.message)}`; });
