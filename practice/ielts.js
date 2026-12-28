/* IELTS Practice: local app. Progress is saved in this browser (localStorage). */
"use strict";
function setExam(on) { try { document.body.classList.toggle("exam", !!on); } catch (e) {} }
const D = window.IELTS;
const KEY = "ielts_practice_app_v1";
function blank() { return { module: "ac", attempts: {}, history: [], writing: {}, current: null }; }
let S;
try { S = Object.assign(blank(), JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { S = blank(); }
try {
  const h = (location.hash || "").toLowerCase(), qm = new URLSearchParams(location.search).get("module");
  if (h === "#academic" || qm === "ac" || qm === "academic") S.module = "ac";
  if (h === "#general" || qm === "gt" || qm === "general") S.module = "gt";
} catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { alert("Could not save progress: " + e.message); } }

const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmt = t => { t = Math.max(0, Math.round(t)); return String(Math.floor(t / 60)).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0"); };
function stamp(d) { d = d || new Date(); const p = n => String(n).padStart(2, "0"); return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`; }
const MOD = { ac: "Academic", gt: "General Training" };

/* ---------- band conversion (published typical tables, approximate) ---------- */
const BANDS = {
  L: [[39, 9], [37, 8.5], [35, 8], [32, 7.5], [30, 7], [26, 6.5], [23, 6], [18, 5.5], [16, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5], [0, 0]],
  ac: [[39, 9], [37, 8.5], [35, 8], [33, 7.5], [30, 7], [27, 6.5], [23, 6], [19, 5.5], [15, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5], [0, 0]],
  gt: [[40, 9], [39, 8.5], [37, 8], [36, 7.5], [34, 7], [32, 6.5], [30, 6], [27, 5.5], [23, 5], [19, 4.5], [15, 4], [12, 3.5], [9, 3], [6, 2.5], [0, 0]],
};
const band = (table, raw) => (BANDS[table].find(([m]) => raw >= m) || [0, 0])[1];

/* ---------- speech ---------- */
let VOICES = [];
function loadVoices() { try { VOICES = (speechSynthesis.getVoices() || []).filter(v => /^en/i.test(v.lang)); } catch (e) { VOICES = []; } }
try { loadVoices(); speechSynthesis.onvoiceschanged = loadVoices; } catch (e) {}
function voiceFor(gender, idx) {
  if (window.PracticeVoice) return PracticeVoice.pick(gender, idx, "en-GB");
  if (!VOICES.length) return null;
  return VOICES[idx % VOICES.length];
}
function speak(text) {
  try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.lang = "en-GB"; u.rate = 0.9; const v = voiceFor("f", 0); if (v) u.voice = v; speechSynthesis.speak(u); }
  catch (e) { alert("This browser cannot speak. Try Chrome or Edge."); }
}
/* plays a script [[speaker, text], ...]; speakers = {name: "m"|"f"} */
const AUDIO = { playing: false, idx: 0, part: null, onEnd: null };
function playScript(part, from, onEnd) {
  try { speechSynthesis.cancel(); } catch (e) { alert("This browser cannot play audio. Try Chrome or Edge."); return; }
  if (window.PracticeVoice) PracticeVoice.setVariant(Math.max(0, (D.listening || []).findIndex(t => (t.parts || []).includes(part))));  /* each test has its own voices */
  AUDIO.playing = true; AUDIO.part = part; AUDIO.idx = from || 0; AUDIO.onEnd = onEnd || null;
  const names = Object.keys(part.speakers || {});
  const next = () => {
    if (!AUDIO.playing || AUDIO.part !== part) return;
    if (AUDIO.idx >= part.script.length) { AUDIO.playing = false; updateAudioUI(); if (AUDIO.onEnd) AUDIO.onEnd(); return; }
    const [spk, text] = part.script[AUDIO.idx];
    const u = new SpeechSynthesisUtterance(text);
    const g = (part.speakers || {})[spk] || "f";
    const sameG = names.filter(n => (part.speakers[n] || "f") === g);
    const v = voiceFor(g, Math.max(0, sameG.indexOf(spk)));
    if (v) u.voice = v;
    const nat = v && /natural|neural|online|google/i.test(v.name), k = Math.max(0, sameG.indexOf(spk));
    u.lang = v ? v.lang : "en-GB"; u.rate = nat ? 0.95 : 0.92; u.pitch = nat && !k ? 1 : g === "f" ? 1.05 + 0.1 * k : 0.95 - 0.1 * k;
    u.onend = () => { AUDIO.idx++; updateAudioUI(); setTimeout(next, 350); };
    u.onerror = () => { AUDIO.idx++; setTimeout(next, 100); };
    speechSynthesis.speak(u); updateAudioUI();
  };
  next();
}
function pauseAudio() { if (!AUDIO.part) return; AUDIO.pausedAt = AUDIO.idx; AUDIO.playing = false; try { speechSynthesis.cancel(); } catch (e) {} const el = $("#audioState"); if (el) el.textContent = `Paused at line ${AUDIO.pausedAt + 1} of ${AUDIO.part.script.length}`; }
function resumeAudio() { const p = curTest().parts[S.current.part]; const from = AUDIO.part === p && AUDIO.pausedAt != null ? AUDIO.pausedAt : 0; AUDIO.pausedAt = null; playScript(p, from); }
function backLine() { const p = curTest().parts[S.current.part]; const cur = AUDIO.part === p ? (AUDIO.pausedAt != null ? AUDIO.pausedAt : AUDIO.idx) : 0; AUDIO.pausedAt = null; playScript(p, Math.max(0, cur - 1)); }
function stopAudio() { AUDIO.playing = false; try { speechSynthesis.cancel(); } catch (e) {} updateAudioUI(); }
function updateAudioUI() {
  const el = $("#audioState"); if (!el || !AUDIO.part) return;
  const n = AUDIO.part.script.length;
  el.textContent = AUDIO.playing ? `Playing… line ${Math.min(AUDIO.idx + 1, n)} of ${n}` : (AUDIO.idx >= n ? "Audio finished" : "Audio stopped");
}

/* ---------- answer checking ---------- */
const norm = s => String(s == null ? "" : s).toLowerCase().replace(/[‘’`]/g, "'").replace(/\s+/g, " ").trim().replace(/^["'(]+|["')]+$/g, "").replace(/[.,;:!?]+$/g, "").trim();
function itemScore(it, a) {
  if (it.kind === "multi2") { const sel = Array.isArray(a) ? a : []; return sel.filter(x => it.ans.includes(x)).length; }
  if (it.kind === "gap") return it.ans.some(x => norm(x) === norm(a)) ? 1 : 0;
  return a != null && it.ans.includes(a) ? 1 : 0;
}
const itemMax = it => (it.kind === "multi2" ? 2 : 1);
const answered = (it, a) => it.kind === "gap" ? norm(a) !== "" : it.kind === "multi2" ? Array.isArray(a) && a.length > 0 : a != null && a !== "";
function allItems(test) { return test.parts.flatMap(p => p.groups.flatMap(g => g.items)); }


/* ---------- practice by question type ---------- */
function groupType(g) {
  const k = g.items[0].kind, s = g.instr.toLowerCase();
  if (k === "tfng") return "True / False / Not Given";
  if (k === "ynng") return "Yes / No / Not Given";
  if (k === "multi2") return "Choose TWO answers";
  if (k === "mcq") return "Multiple choice";
  if (k === "gap") {
    if (s.includes("form")) return "Form completion";
    if (s.includes("flow")) return "Flow-chart completion";
    if (s.includes("summary")) return "Summary completion";
    if (s.includes("sentence")) return "Sentence completion";
    return "Note completion";
  }
  if (s.includes("heading")) return "Matching headings";
  if (s.includes("paragraph contains")) return "Matching information";
  if (s.includes("ending")) return "Matching sentence endings";
  if (s.includes("list of words")) return "Summary completion (word list)";
  if (s.includes("where are") || s.includes("location")) return "Map / plan labeling";
  return "Matching features";
}
function typeTest(kind, module, type) {
  const src = kind === "L" ? D.listening : D.reading[module];
  const parts = [];
  src.forEach(t => t.parts.forEach((p, i) => {
    const gs = p.groups.filter(g => groupType(g) === type);
    if (gs.length) parts.push(Object.assign({}, p, { groups: gs, title: (p.title || (p.passage && p.passage.title) || "") + ` (${t.title})` }));
  }));
  return { id: "TYPE", title: "Practice: " + type, parts };
}
function typeList(kind, module) {
  const src = kind === "L" ? D.listening : D.reading[module], m = {};
  src.forEach(t => t.parts.forEach(p => p.groups.forEach(g => { const ty = groupType(g); m[ty] = (m[ty] || 0) + g.items.reduce((s, it) => s + itemMax(it), 0); })));
  return Object.entries(m).sort((a, b) => b[1] - a[1]);
}
function startType(kind, type) {
  if (S.current && !S.current.reviewOnly && !confirm("A test is already in progress. Discard it and start a new one?")) return;
  stopAudio();
  S.current = { kind, id: "TYPE", vtype: type, module: S.module, practice: true, ans: {}, part: 0, left: 0, total: 0, started: stamp(), heard: {} };
  save(); showRunner();
}

/* ---------- objective test runner (Listening / Reading) ---------- */
let TIMER = null, hideTime = false;
function getTest(kind, id) { return kind === "L" ? D.listening.find(t => t.id === id) : D.reading[S.module].find(t => t.id === id); }
function startTest(kind, id, practice) {
  if (S.current && !S.current.reviewOnly && !confirm("A test is already in progress. Discard it and start a new one?")) return;
  stopAudio();
  const secs = practice ? 0 : (kind === "L" ? 32 * 60 : 60 * 60);
  S.current = { kind, id, module: S.module, practice: !!practice, ans: {}, part: 0, left: secs, total: secs, started: stamp(), heard: {} };
  save(); showRunner();
}
function curTest() { const c = S.current; if (c.vtype) return typeTest(c.kind, c.module, c.vtype); return c.kind === "L" ? D.listening.find(t => t.id === c.id) : D.reading[c.module].find(t => t.id === c.id); }
function groupHTML(g, ans, reveal) {
  let h = `<div class="grp"><div class="instr">${g.instr}</div>`;
  if (g.options && g.options.some(([k, t]) => k !== t)) h += `<div class="optbox">${g.options.map(([k, t]) => `<div><b>${esc(k)}</b> ${t}</div>`).join("")}</div>`;
  if (g.table) h += `<div class="small">${g.table}</div>`;
  h += g.items.map(it => itemHTML(it, ans[it.id], reveal, g)).join("");
  return h + "</div>";
}
function itemHTML(it, a, reveal, g) {
  const lock = reveal ? "disabled" : "";
  const n = `<span class="qn">${it.n}${it.kind === "multi2" ? "–" + (it.n + 1) : ""}</span>`;
  let body = "";
  if (it.kind === "gap") {
    const input = `<input class="gapin" ${lock} value="${esc(a || "")}" oninput="setAns('${it.id}', this.value, true)" autocomplete="off" spellcheck="false">`;
    body = it.q.includes("___") ? it.q.replace(/_{3,}/, input) : `${it.q} ${input}`;
  } else if (it.kind === "mcq" || it.kind === "multi2") {
    const sel = it.kind === "multi2" ? (Array.isArray(a) ? a : []) : [a];
    body = `${it.q}<ul class="opts">` + it.opts.map(([k, t]) => {
      let cls = "opt" + (sel.includes(k) ? " sel" : "");
      if (reveal) { if (it.ans.includes(k)) cls += " right"; else if (sel.includes(k)) cls += " wrong"; }
      return `<li class="${cls}" ${reveal ? "" : `onclick="pickAns('${it.id}','${k}')"`}><span class="mark ${it.kind === "multi2" ? "sq" : "oval"}"></span><span class="lt">${k}</span><span>${t}</span></li>`;
    }).join("") + `</ul>`;
  } else { // tfng / ynng / match: dropdown
    const choices = it.kind === "tfng" ? ["TRUE", "FALSE", "NOT GIVEN"] : it.kind === "ynng" ? ["YES", "NO", "NOT GIVEN"] : g.options.map(o => o[0]);
    body = `${it.q} <select ${lock} onchange="setAns('${it.id}', this.value)"><option value="">Choose</option>${choices.map(c => `<option ${a === c ? "selected" : ""}>${esc(c)}</option>`).join("")}</select>`;
  }
  let fb = "";
  if (reveal) {
    const sc = itemScore(it, a), mx = itemMax(it);
    fb = `<div class="ifb ${sc === mx ? "ok" : "no"}"><b>${sc === mx ? "✓ Correct" : sc ? "◐ Partly correct" : "✗ " + (answered(it, a) ? "Incorrect" : "Not answered")}</b> · Answer: <b>${esc(it.ans.join(it.kind === "gap" ? " / " : ", "))}</b>
      <div>${it.expl}</div><div class="bn">${it.bn}</div></div>`;
  }
  return `<div class="item">${n}<div class="ibody">${body}${fb}</div></div>`;
}
function setAns(id, v, noRender) { S.current.ans[id] = v; save(); if (!noRender) showRunner(); }
function pickAns(id, k) {
  const it = allItems(curTest()).find(x => x.id === id);
  if (it.kind === "multi2") { let a = Array.isArray(S.current.ans[id]) ? [...S.current.ans[id]] : []; a = a.includes(k) ? a.filter(x => x !== k) : a.concat(k); if (a.length > 2) a.shift(); S.current.ans[id] = a; }
  else S.current.ans[id] = k;
  save(); showRunner();
}
function passageHTML(p) {
  const ps = p.passage;
  return `<div class="passage"><h3>${esc(ps.title)}</h3>${ps.sub ? `<p class="small"><i>${ps.sub}</i></p>` : ""}` +
    ps.paras.map(([lab, txt]) => `<p>${lab ? `<b class="plab">${esc(lab)}</b> ` : ""}${txt}</p>`).join("") + `</div>`;
}
function showRunner(reveal) {
  setExam(!reveal);
  const T = S.current, test = curTest(), P = test.parts[T.part];
  const kindName = T.kind === "L" ? "Listening" : "Reading · " + MOD[T.module];
  const tabs = test.parts.map((p, i) => { const its = p.groups.flatMap(g => g.items); const done = its.filter(it => answered(it, T.ans[it.id])).length;
    return `<button class="ptab ${i === T.part ? "on" : ""}" onclick="S.current.part=${i};if(!S.current.reviewOnly)save();showRunner(${!!reveal});scrollTo(0,0)">${T.kind === "L" ? "Part" : T.module === "gt" ? "Section" : "Passage"} ${i + 1} <span class="small">${done}/${its.length}</span></button>`; }).join("");
  let audio = "";
  if (T.kind === "L") {
    const heard = T.heard[T.part];
    audio = `<div class="audiobar"><b>🎧 ${esc(P.title)}</b> <span class="small">${esc(P.context || "")}</span><br>
      ${T.practice || reveal ? `<button class="btn" onclick="AUDIO.pausedAt=null;playScript(curTest().parts[S.current.part],0)">▶ Play from start</button> <button class="btn alt" onclick="pauseAudio()">⏸ Pause</button> <button class="btn alt" onclick="resumeAudio()">▶ Resume</button> <button class="btn alt" onclick="backLine()">⏮ Back one line</button> <button class="btn alt" onclick="AUDIO.pausedAt=null;stopAudio()">■ Stop</button>`
        : heard ? `<span class="note">You have already heard this part. In the real test, audio plays only once.</span>`
        : `<button class="btn" onclick="S.current.heard[S.current.part]=1;save();playScript(curTest().parts[S.current.part],0);showRunnerKeepAudio()">▶ Play (once)</button>`}
      <span id="audioState" class="small"></span>${window.PracticeVoice && (T.practice || reveal) ? `<details class="voices"><summary class="small">🗣️ Voices</summary>${PracticeVoice.settingsHTML()}</details>` : ""}
      ${reveal ? `<details class="script"><summary>Show audio script</summary>${P.script.map(([s, t]) => `<p><b>${esc(s)}:</b> ${esc(t)}</p>`).join("")}</details>` : ""}</div>`;
  }
  const qs = P.groups.map(g => groupHTML(g, T.ans, reveal)).join("");
  const main = T.kind === "R" ? `<div class="split"><div class="pane">${passageHTML(P)}</div><div class="pane">${qs}</div></div>` : `${audio}${qs}`;
  const timer = T.practice ? `<span class="small">Practice mode (no timer)</span>` : `<span><span class="timer ${T.left < 300 ? "low" : ""} ${hideTime ? "hidden" : ""}" id="tm">${fmt(T.left)}</span> <button class="linkbtn" onclick="hideTime=!hideTime;showRunner()">${hideTime ? "Show Time" : "Hide Time"}</button></span>`;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">IELTS ${kindName} · ${esc(test.title)}</div><div class="tbtns">
     ${reveal ? `<button class="tb" onclick="home()">Home</button>` : `<button class="tb ghost" onclick="quitTest()">Quit</button><button class="tb" onclick="if(confirm('Submit your answers now?'))finishTest()">Submit</button>`}</div></div>
   <div class="subbar"><span>${T.kind === "L" ? "4 parts · 40 questions" : "3 sections · 40 questions"}</span>${reveal ? "<span><b>Review mode</b></span>" : timer}</div>
   <div class="content wide">${reveal && T.reviewOnly ? scoreBox(S.history[T.rec]) : ""}${main}<div class="ptabs">${tabs}</div></div>`;
  updateAudioUI();
  clearInterval(TIMER);
  if (!reveal && !T.practice) TIMER = setInterval(() => {
    if (!S.current) return clearInterval(TIMER);
    S.current.left -= 1; const el = $("#tm"); if (el) { el.textContent = fmt(S.current.left); el.classList.toggle("low", S.current.left < 300); }
    if (S.current.left % 5 === 0) save();
    if (S.current.left <= 0) { clearInterval(TIMER); alert("Time is up."); finishTest(); }
  }, 1000);
}
function showRunnerKeepAudio() { const p = AUDIO.part, i = AUDIO.idx, pl = AUDIO.playing; showRunner(); AUDIO.part = p; AUDIO.idx = i; AUDIO.playing = pl; updateAudioUI(); }
function finishTest() {
  stopAudio(); clearInterval(TIMER);
  const T = S.current, test = curTest(), its = allItems(test);
  const raw = its.reduce((s, it) => s + itemScore(it, T.ans[it.id]), 0), max = its.reduce((s, it) => s + itemMax(it), 0);
  const table = T.kind === "L" ? "L" : T.module;
  const rec = { date: stamp(), kind: T.kind, module: T.module, id: T.id, vtype: T.vtype || null, title: test.title, practice: T.practice, ans: T.ans, raw, max, band: T.vtype ? null : band(table, Math.round(raw * 40 / max)) };
  S.history.unshift(rec); S.current = null; save(); reviewAttempt(0);
}
function quitTest() { if (confirm("Quit this test? Your answers in this test will be lost.")) { stopAudio(); clearInterval(TIMER); S.current = null; save(); home(); } }
function reviewAttempt(h) {
  const r = S.history[h];
  S.current = { kind: r.kind, id: r.id, vtype: r.vtype || null, module: r.module, practice: true, ans: r.ans, part: 0, left: 0, total: 0, heard: {}, reviewOnly: true, rec: h };
  showRunner(true); scrollTo(0, 0);
}
function scoreBox(r) {
  if (r.vtype) return `<div class="scorebox"><h2>${r.raw} / ${r.max} correct (${Math.round(100 * r.raw / r.max)}%)</h2><p class="note">Question-type practice: ${esc(r.vtype)}. No band is given, because these questions come from several tests. Review each answer below.</p></div>`;
  return `<div class="scorebox"><h2>${r.raw} / ${r.max} correct · Band ≈ <span class="bandv">${r.band}</span></h2><p class="note">Band is an estimate from the published typical conversion table for ${r.kind === "L" ? "Listening" : MOD[r.module] + " Reading"}. Real tests are equated, so the exact band can differ by about half a band. Review each answer below; use the tabs at the bottom to change part.</p></div>`;
}

/* ---------- writing ---------- */
let WT = null;
function chartSVG(c) {
  const W = 620, H = 330, L = 58, B = 56, T = 34, R = 150, cw = W - L - R, ch = H - T - B;
  const colors = ["#1F7A4D", "#F6C945", "#0E3B2C", "#7FB685", "#C98A1B", "#5A6F64"];
  let s = `<svg viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="${esc(c.title)}"><text x="${W / 2}" y="20" text-anchor="middle" font-weight="600" font-size="14">${esc(c.title)}</text>`;
  if (c.type === "pie") {
    const tot = c.values.reduce((a, b) => a + b, 0); let a0 = -Math.PI / 2; const cx = 200, cy = 180, r = 120;
    c.values.forEach((v, i) => { const a1 = a0 + 2 * Math.PI * v / tot, big = a1 - a0 > Math.PI ? 1 : 0;
      s += `<path d="M${cx},${cy} L${cx + r * Math.cos(a0)},${cy + r * Math.sin(a0)} A${r},${r} 0 ${big} 1 ${cx + r * Math.cos(a1)},${cy + r * Math.sin(a1)} Z" fill="${colors[i % 6]}" stroke="#fff"/>`;
      s += `<rect x="360" y="${70 + i * 26}" width="14" height="14" fill="${colors[i % 6]}"/><text x="382" y="${82 + i * 26}" font-size="13">${esc(c.labels[i])}: ${v}${c.unit || ""}</text>`; a0 = a1; });
    return s + "</svg>";
  }
  const all = c.series.flatMap(x => x.values), max = Math.max(...all) * 1.12, y = v => T + ch - (v / max) * ch;
  for (let k = 0; k <= 4; k++) { const v = max * k / 4; s += `<line x1="${L}" x2="${L + cw}" y1="${y(v)}" y2="${y(v)}" stroke="#E3EBD8"/><text x="${L - 6}" y="${y(v) + 4}" font-size="11" text-anchor="end">${Math.round(v)}</text>`; }
  s += `<text x="14" y="${T + ch / 2}" font-size="11" transform="rotate(-90 14 ${T + ch / 2})" text-anchor="middle">${esc(c.unit || "")}</text>`;
  const n = c.categories.length, step = cw / n;
  c.categories.forEach((cat, i) => { s += `<text x="${L + step * (i + 0.5)}" y="${T + ch + 18}" font-size="11.5" text-anchor="middle">${esc(cat)}</text>`; });
  if (c.type === "bar") {
    const bw = step * 0.8 / c.series.length;
    c.series.forEach((se, j) => se.values.forEach((v, i) => { s += `<rect x="${L + step * i + step * 0.1 + j * bw}" y="${y(v)}" width="${bw - 2}" height="${T + ch - y(v)}" fill="${colors[j % 6]}"/>`; }));
  } else {
    c.series.forEach((se, j) => { s += `<polyline fill="none" stroke="${colors[j % 6]}" stroke-width="2.5" points="${se.values.map((v, i) => `${L + step * (i + 0.5)},${y(v)}`).join(" ")}"/>`;
      se.values.forEach((v, i) => { s += `<circle cx="${L + step * (i + 0.5)}" cy="${y(v)}" r="3.5" fill="${colors[j % 6]}"/>`; }); });
  }
  c.series.forEach((se, j) => { s += `<rect x="${L + cw + 14}" y="${T + 10 + j * 24}" width="14" height="14" fill="${colors[j % 6]}"/><text x="${L + cw + 34}" y="${T + 22 + j * 24}" font-size="12">${esc(se.name)}</text>`; });
  return s + `<line x1="${L}" x2="${L + cw}" y1="${T + ch}" y2="${T + ch}" stroke="#555"/></svg>`;
}
function visualHTML(v) {
  if (!v) return "";
  if (v.type === "table") return `<table class="data"><caption>${esc(v.title)}</caption><tr>${v.head.map(h => `<th>${esc(h)}</th>`).join("")}</tr>${v.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</table>`;
  if (v.type === "process") return `<div class="process"><div class="ptitle">${esc(v.title)}</div>${v.steps.map((st, i) => `<div class="pstep"><b>${i + 1}</b> ${esc(st)}</div>${i < v.steps.length - 1 ? '<div class="parrow">➜</div>' : ""}`).join("")}</div>`;
  return chartSVG(v);
}
function writingList() { return [].concat(D.writing[S.module === "ac" ? "ac1" : "gt1"], D.writing.t2); }
function openWriting(id) {
  setExam(true);
  const w = writingList().find(x => x.id === id); clearInterval(WT);
  const st = S.writing[id] = S.writing[id] || { text: "", left: (w.task === 1 ? 20 : 40) * 60, show: false };
  const min = w.task === 1 ? 150 : 250, wc = t => (t.trim().match(/\S+/g) || []).length;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">IELTS Writing · ${esc(w.title)}</div><div class="tbtns"><button class="tb" onclick="clearInterval(WT);home()">Home</button></div></div>
   <div class="subbar"><span>Task ${w.task} · at least ${min} words · suggested ${w.task === 1 ? 20 : 40} min</span><span>Words: <b id="wc">${wc(st.text)}</b></span>
   <span><span class="timer" id="wtm">${fmt(st.left)}</span> <button class="linkbtn" id="wtb" onclick="wTimer('${id}')">Start timer</button> <button class="linkbtn" onclick="S.writing['${id}'].left=${(w.task === 1 ? 20 : 40) * 60};save();openWriting('${id}')">Reset</button></span></div>
   <div class="content"><div class="box-short"><p class="qtext">${w.prompt}</p>${visualHTML(w.visual)}<p class="small">${w.instr}</p></div>
   <textarea class="essay" id="essay" spellcheck="false" placeholder="Write your answer here. It is saved automatically."></textarea>
   <div class="pbtns"><button class="btn alt" onclick="S.writing['${id}'].show=!S.writing['${id}'].show;save();openWriting('${id}')">${st.show ? "Hide" : "Show"} model answer and tips</button></div>
   ${st.show ? `<div class="fb"><h4>Model answer (about Band 8)</h4><div class="model">${w.model.split("\n\n").map(p => `<p>${p.replace(/\n/g, "<br>")}</p>`).join("")}</div><h4>How to score high</h4><div>${w.tips}</div><h4>বাংলা অর্থ</h4><div class="bn">${w.bn}</div></div>` : ""}</div>`;
  const ta = $("#essay"); ta.value = st.text;
  ta.addEventListener("input", () => { st.text = ta.value; $("#wc").textContent = wc(ta.value); save(); });
}
function wTimer(id) {
  const st = S.writing[id];
  if (WT) { clearInterval(WT); WT = null; $("#wtb").textContent = "Start timer"; return; }
  $("#wtb").textContent = "Pause timer";
  WT = setInterval(() => { st.left -= 1; const el = $("#wtm"); if (el) el.textContent = fmt(st.left); if (st.left % 5 === 0) save(); if (st.left <= 0) { clearInterval(WT); WT = null; save(); alert("Time is up."); } }, 1000);
}

/* ---------- speaking ---------- */
let REC = { rec: null, chunks: [], url: null, stream: null }, ST = null;
async function recStart(tag) {
  try {
    if (!navigator.mediaDevices || !window.MediaRecorder) throw new Error("Recording is not supported in this browser.");
    REC.stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    REC.chunks = []; REC.rec = new MediaRecorder(REC.stream);
    REC.rec.ondataavailable = e => REC.chunks.push(e.data);
    REC.rec.onstop = () => { const blob = new Blob(REC.chunks, { type: REC.rec.mimeType || "audio/webm" }); if (REC.url) URL.revokeObjectURL(REC.url); REC.url = URL.createObjectURL(blob);
      REC.stream.getTracks().forEach(t => t.stop()); const box = $("#recbox"); if (box) { const d = new Date(), p = n => String(n).padStart(2, "0");
        const name = `ielts_speaking_${tag}_${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}_${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}.webm`;
        box.innerHTML = `<audio controls src="${REC.url}"></audio> <a class="btn alt" download="${name}" href="${REC.url}">Download recording</a>`; } };
    REC.rec.start(); const b = $("#recbtn"); if (b) { b.textContent = "■ Stop recording"; b.onclick = recStop; b.classList.add("warn"); }
    const box = $("#recbox"); if (box) box.innerHTML = `<span class="recdot">● Recording…</span>`;
  } catch (e) { alert("Microphone not available: " + e.message + " (Allow microphone access in the browser.)"); }
}
function recStop() { try { if (REC.rec && REC.rec.state !== "inactive") REC.rec.stop(); } catch (e) {} const b = $("#recbtn"); if (b) { b.textContent = "● Record my answer"; b.onclick = () => recStart(b.dataset.tag); b.classList.remove("warn"); } }
function sTimer(sec, label) {
  clearInterval(ST); let left = sec; const el = $("#stm");
  if (el) el.textContent = `${label}: ${fmt(left)}`;
  ST = setInterval(() => { left--; const e2 = $("#stm"); if (e2) e2.textContent = `${label}: ${fmt(left)}`; if (left <= 0) { clearInterval(ST); if (e2) e2.textContent = `${label}: time is up`; } }, 1000);
}
function openSpeaking(id, part) {
  setExam(true);
  const sp = D.speaking.find(x => x.id === id); part = part || 1; clearInterval(ST); recStop();
  const P = sp["p" + part];
  const tabs = [1, 2, 3].map(k => `<button class="ptab ${k === part ? "on" : ""}" onclick="openSpeaking('${id}',${k})">Part ${k}</button>`).join("");
  let body = "";
  if (part === 2) {
    body = `<div class="cue"><div class="small">Candidate task card</div><h3>${esc(P.card)}</h3><p>You should say:</p><ul>${P.bullets.map(b => `<li>${esc(b)}</li>`).join("")}</ul><p>${esc(P.last)}</p></div>
      <p><button class="btn" onclick="speak(${esc(JSON.stringify(P.card + '. You should say: ' + P.bullets.join('; ') + '. ' + P.last))})">🔊 Read the card</button>
      <button class="btn alt" onclick="sTimer(60,'Preparation')">Start 1-minute preparation</button>
      <button class="btn alt" onclick="sTimer(120,'Speaking')">Start 2-minute talk</button> <b id="stm" class="timer"></b></p>
      <textarea class="notes" placeholder="Notes (you can make notes for 1 minute in the real test)"></textarea>`;
  } else {
    body = `<p class="note">${part === 1 ? "Part 1 (4 to 5 minutes): short questions about yourself and familiar topics." : "Part 3 (4 to 5 minutes): deeper discussion linked to the Part 2 topic. Give reasons and examples."}</p>
      <ol class="sq">${P.qs.map(q => `<li><button class="say" onclick="speak(${esc(JSON.stringify(q))})">🔊</button> ${esc(q)}</li>`).join("")}</ol>
      <p><button class="btn alt" onclick="sTimer(${part === 1 ? 300 : 300},'Part ${part}')">Start 5-minute timer</button> <b id="stm" class="timer"></b></p>`;
  }
  $("#app").innerHTML = `<div class="topbar"><div class="brand">IELTS Speaking · ${esc(sp.title)}</div><div class="tbtns"><button class="tb" onclick="recStop();clearInterval(ST);home()">Home</button></div></div>
   <div class="content"><div class="ptabs top">${tabs}</div><h2>Part ${part}${P.topic ? ": " + esc(P.topic) : ""}</h2>${body}
   <div class="recarea"><button class="btn" id="recbtn" data-tag="${id}_p${part}" onclick="recStart('${id}_p${part}')">● Record my answer</button> <span id="recbox" class="small">Recordings stay on this device; nothing is uploaded.</span></div>
   <details class="fb"><summary><b>Show sample answers, useful words and বাংলা অর্থ</b></summary>${P.sample.map(s => `<p>${s}</p>`).join("")}<h4>Useful words</h4><div>${P.words}</div><h4>বাংলা অর্থ</h4><div class="bn">${P.bn}</div></details></div>`;
}

/* ---------- home ---------- */
function home() {
  setExam(false);
  stopAudio(); clearInterval(TIMER); clearInterval(WT); clearInterval(ST);
  if (S.current && S.current.reviewOnly) S.current = null;
  const hist = kind => S.history.filter(h => h.kind === kind && (kind === "L" || h.module === S.module));
  const best = (kind, id) => { const hs = S.history.filter(h => h.kind === kind && h.id === id && (kind === "L" || h.module === S.module)); const bs = hs.map(h => h.band).filter(b => b != null); return bs.length ? Math.max(...bs) : null; };
  const testRow = (kind, t) => { const b = best(kind, t.id); return `<div class="trow"><span><b>${esc(t.title)}</b>${b != null ? ` <span class="tag ok">best band ${b}</span>` : ""}</span>
     <span><button class="btn" onclick="startTest('${kind}','${t.id}',false)">Timed test</button><button class="btn alt" onclick="startTest('${kind}','${t.id}',true)">Practice</button></span></div>`; };
  const resume = S.current && !S.current.reviewOnly ? `<div class="card" style="border-color:#C98A1B;background:#FFFBEA"><b>Test in progress:</b> ${S.current.kind === "L" ? "Listening" : "Reading"} ${esc((curTest() || {}).title || "")}, started ${S.current.started}.
     <button class="btn" onclick="showRunner()">Resume</button> <button class="btn alt" onclick="quitTest()">Discard</button></div>` : "";
  const histRows = S.history.length ? `<table class="hist"><tr><th>Date</th><th>Section</th><th>Test</th><th>Score</th><th>Band</th><th></th></tr>` + S.history.map((h, k) =>
     `<tr><td>${h.date}</td><td>${h.kind === "L" ? "Listening" : "Reading (" + MOD[h.module] + ")"}${h.practice ? " · practice" : ""}</td><td>${esc(h.title)}</td><td>${h.raw}/${h.max}</td><td><b>${h.band == null ? "-" : h.band}</b></td><td><button class="btn alt" onclick="reviewAttempt(${k})">Review</button></td></tr>`).join("") + `</table>` : `<p class="note">No tests yet.</p>`;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">IELTS Practice</div><div class="tbtns"><button class="tb ghost" onclick="checkUpdate(true)">Check for updates</button><button class="tb ghost" onclick="exportData()">Save backup</button><label class="tb ghost" style="cursor:pointer">Load backup<input type="file" accept=".json" class="hidden" onchange="importData(this)"></label></div></div>
   <div class="home"><h1>IELTS Practice</h1><div id="updBox"></div>
   <p class="note">${D.listening.length} full practice tests in the current IELTS format. Listening and Speaking are the same for both modules; Reading and Writing Task 1 change with the module. Every question has an answer, an explanation and a বাংলা অর্থ. Audio uses your computer's built-in English voices. Progress is saved in this browser.</p>
   <div class="modsw">Module: <button class="${S.module === "ac" ? "on" : ""}" onclick="S.module='ac';save();home()">Academic</button><button class="${S.module === "gt" ? "on" : ""}" onclick="S.module='gt';save();home()">General Training</button></div>
   ${resume}
   <div class="cards">
     <div class="card"><h2>🎧 Listening</h2><div class="stat">4 parts · 40 questions · about 30 min</div>${D.listening.map(t => testRow("L", t)).join("")}</div>
     <div class="card"><h2>📖 Reading <span class="small">(${MOD[S.module]})</span></h2><div class="stat">3 ${S.module === "ac" ? "passages" : "sections"} · 40 questions · 60 min</div>${D.reading[S.module].map(t => testRow("R", t)).join("")}</div>
     <div class="card"><h2>✍️ Writing <span class="small">(${MOD[S.module]})</span></h2><div class="stat">Task 1: 150+ words, 20 min · Task 2: 250+ words, 40 min</div>
       ${writingList().map(w => `<div class="trow"><span><b>${esc(w.title)}</b>${S.writing[w.id] && S.writing[w.id].text.trim() ? ' <span class="tag ok">draft</span>' : ""}</span><span><button class="btn alt" onclick="openWriting('${w.id}')">Open</button></span></div>`).join("")}</div>
     <div class="card"><h2>🗣️ Speaking</h2><div class="stat">3 parts · 11 to 14 min · record yourself</div>${D.speaking.map(s => `<div class="trow"><span><b>${esc(s.title)}</b></span><span><button class="btn alt" onclick="openSpeaking('${s.id}',1)">Open</button></span></div>`).join("")}</div>
   </div>
   <h3>Practice by question type</h3><p class="note">All questions of one type, from every test, in one place. Untimed, with answers and explanations after you submit.</p>
   <div class="cards">${[["L", "🎧 Listening"], ["R", "📖 Reading (" + MOD[S.module] + ")"]].map(([k, name]) => `<div class="card"><h2>${name}</h2>${typeList(k, S.module).map(([ty, n]) => `<button class="topicbtn" onclick="startType('${k}','${ty.replace(/'/g, "\\'")}')"><span><b>${esc(ty)}</b></span><span class="small">${n} questions</span></button>`).join("")}</div>`).join("")}</div>
   <h3>History</h3>${histRows}
   <p class="note" style="margin-top:24px">Tip: use <b>Save backup</b> now and then. Progress lives in this browser only. <button class="linkbtn" onclick="if(confirm('Delete ALL saved progress?')&&confirm('Are you sure?')){S=blank();save();home()}">Reset all progress</button></p>
   ${coffeeFooter()}</div>`;
}
function exportData() {
  const d = new Date(), p = n => String(n).padStart(2, "0");
  const name = `ielts_progress_${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}_${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}.json`;
  const url = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: "application/json" }));
  const a = document.createElement("a"); a.href = url; a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(url), 2000);
}
function importData(inp) {
  const f = inp.files[0]; if (!f) return;
  const r = new FileReader();
  r.onload = () => { try { const x = JSON.parse(r.result); if (!x.history || !x.writing) throw new Error("not a progress file"); if (confirm("Replace current progress with this backup?")) { S = Object.assign(blank(), x); save(); home(); } } catch (e) { alert("Could not load: " + e.message); } };
  r.readAsText(f);
}

/* ---------- support (buy me a coffee via Airtm) ---------- */
const SUPPORT = { url: "https://app.airtm.com/send-or-request/send", to: "debapriyoguha@gmail.com" };
function coffeeFooter() {
  return `<div class="coffee-foot"><button class="coffee-btn" onclick="openCoffee()">☕ Buy me a coffee</button><div class="small">Found this app useful? A small coffee keeps it growing.</div></div>`;
}
function openCoffee() {
  closeCoffee();
  const m = document.createElement("div"); m.id = "coffeeModal"; m.className = "modal-bg";
  m.onclick = e => { if (e.target === m) closeCoffee(); };
  m.innerHTML = `<div class="modal" role="dialog" aria-label="Buy me a coffee"><button class="modal-x" onclick="closeCoffee()" title="Close">✕</button>
    <h2>☕ Buy me a coffee</h2><p>If this app helped your preparation, you can send any amount in one of two ways.</p><h3 class="opt1">From anywhere: Airtm</h3>
    <ol><li>Open Airtm Send: <a class="btn" href="${SUPPORT.url}" target="_blank" rel="noopener">Open Airtm ↗</a></li>
    <li>Send to this email:<div class="copyrow"><code>${SUPPORT.to}</code> <button class="btn alt" onclick="copyCoffee(this)">Copy</button></div></li>
    <li>Choose any amount and confirm.</li></ol><h3 class="opt2">From Bangladesh: Bangla QR</h3><p class="small">Scan with bKash, any bank app, Nagad, Rocket or any other app that supports Bangla QR, then choose Send Money.</p><img class="qrimg" src="assets/bangla-qr.png" alt="Bangla QR code for bKash Send Money"><p class="small verify">To check: the receiver is <b>Deba Priyo Guha</b> (bKash <b>01820886459</b>). Please make sure these match before you send.</p><p class="small">Thank you for your support!</p></div>`;
  document.body.appendChild(m);
}
function closeCoffee() { const m = document.getElementById("coffeeModal"); if (m) m.remove(); }
function copyCoffee(b) {
  const done = () => { b.textContent = "Copied ✓"; setTimeout(() => (b.textContent = "Copy"), 1500); };
  const fallback = () => { const t = document.createElement("textarea"); t.value = SUPPORT.to; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); done(); } catch (e) { alert("Copy this email: " + SUPPORT.to); } t.remove(); };
  try { if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(SUPPORT.to).then(done, fallback); else fallback(); } catch (e) { fallback(); }
}
document.addEventListener("keydown", e => { if (e.key === "Escape") closeCoffee(); });

/* ---------- update checker ---------- */
const APP_VERSION = "2026.12.29.6";
const REPO = "ielts";
const ONLINE_URL = "https://debapriyoguha.github.io/ielts/practice/";
const ZIP_URL = "https://github.com/DebaPriyoGuha/ielts/releases/latest/download/ielts-practice.zip";
function isOnlineCopy() { return location.protocol === "https:" && location.hostname.endsWith("github.io"); }
async function checkUpdate(manual) {
  const box = document.getElementById("updBox");
  if (isOnlineCopy()) { if (manual && box) box.innerHTML = `<div class="upd ok">You are using the online version, which is always the latest (version ${APP_VERSION}).</div>`; return; }
  if (manual && box) box.innerHTML = `<div class="upd">Checking for updates…</div>`;
  try {
    const r = await fetch(ONLINE_URL + "version.json?t=" + Date.now(), { cache: "no-store" });
    const v = await r.json();
    if (!box) return;
    if (v.version > APP_VERSION) box.innerHTML = `<div class="upd new"><b>A new version is available</b> (${v.version}; you have ${APP_VERSION}). ${v.notes || ""}<br>
       <a class="btn" href="${ZIP_URL}">⬇ Download latest (ZIP)</a> <a class="btn alt" href="${ONLINE_URL}" target="_blank" rel="noopener">Open online version</a>
       <div class="small">Before replacing your folder, click <b>Save backup</b>. Open the new copy in the same browser, and use <b>Load backup</b> if your progress does not appear.</div></div>`;
    else if (manual) box.innerHTML = `<div class="upd ok">You have the latest version (${APP_VERSION}).</div>`;
  } catch (e) { if (manual && box) box.innerHTML = `<div class="upd">Could not check for updates (no internet?). You can always download the latest version: <a href="${ZIP_URL}">ZIP</a>.</div>`; }
}

window.addEventListener("beforeunload", save);
home();
setTimeout(() => checkUpdate(false), 800);
