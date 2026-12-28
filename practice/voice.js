/* Shared listening voices for the practice apps: picks the most natural English voice the device has,
   gives each speaker its own voice, and lets the user choose a female and a male voice (saved in this browser). */
(function () {
  const KF = "practice_voice_f", KM = "practice_voice_m";
  let ALL = [], VARIANT = 0;  /* VARIANT = model test number, so each test sounds different */
  const FEM = /zira|hazel|susan|aria|jenny|libby|sonia|maisie|female|samantha|karen|catherine|linda|eva|emma|natasha|clara|ava|michelle|ana|serena|moira|tessa|fiona|victoria|allison|joanna|kendra|salli|amy|olivia|ruth|nova|shimmer|google uk english female|google us english/i;
  const MAL = /david|mark|george|guy|ryan|thomas|male|daniel|james|richard|william|brian|christopher|eric|roger|steffan|andrew|liam|alfie|elliot|oliver|arthur|matthew|joey|justin|aaron|fred|alex|google uk english male/i;
  function load() { try { ALL = (speechSynthesis.getVoices() || []).filter(v => /^en[-_]/i.test(v.lang)); } catch (e) { ALL = []; } }
  try { load(); speechSynthesis.addEventListener ? speechSynthesis.addEventListener("voiceschanged", load) : (speechSynthesis.onvoiceschanged = load); } catch (e) {}
  /* higher = more natural: neural/online voices first, then Google, then the right accent, then local voices */
  function quality(v, accent) {
    let q = 0; const n = v.name;
    if (/natural|neural|online|premium|enhanced|wavenet/i.test(n)) q += 50;
    if (/google/i.test(n)) q += 30;
    if (accent && v.lang.replace("_", "-").toLowerCase().startsWith(accent.toLowerCase())) q += 15;
    if (/en-(us|gb)/i.test(v.lang.replace("_", "-"))) q += 5;
    if (/espeak|robot|compact|novelty|whisper|zarvox|bells|bubbles|cellos|organ|trinoids|bad news|good news|boing|albert|jester/i.test(n)) q -= 80;
    return q;
  }
  function genderOf(v) { const n = v.name; if (/female/i.test(n)) return "f"; if (/\bmale\b/i.test(n)) return "m"; if (FEM.test(n)) return "f"; if (MAL.test(n)) return "m"; return "?"; }
  function ranked(gender, accent) {
    const list = ALL.slice().sort((a, b) => quality(b, accent) - quality(a, accent));
    const same = list.filter(v => genderOf(v) === gender), unknown = list.filter(v => genderOf(v) === "?");
    return same.concat(unknown, list.filter(v => !same.includes(v) && !unknown.includes(v)));
  }
  /* voice for a speaker: gender "f"|"m", idx = 0 for the first speaker of that gender, 1 for the second... */
  function pick(gender, idx, accent) {
    if (!ALL.length) load();
    if (!ALL.length) return null;
    const saved = localStorage.getItem(gender === "m" ? KM : KF);
    const g = gender === "m" ? "m" : "f", list = ranked(g, accent);
    if (saved && !idx) { const v = ALL.find(x => x.name === saved); if (v) return v; }
    /* rotate only among the good voices of this gender (within 20 points of the best), so no test gets a robotic voice */
    const best = quality(list[0], accent), good = list.filter(v => genderOf(v) === g && quality(v, accent) >= best - 20);
    const sameG = list.filter(v => genderOf(v) === g && quality(v, accent) > -20);
    const pool = good.length >= 2 ? good : sameG.length ? sameG : list;  /* never give a female voice to a male speaker when a male voice exists */
    return pool[((idx || 0) + VARIANT) % pool.length];
  }
  /* speak one utterance with the right voice; returns the utterance (set onend before calling if needed) */
  function say(text, opts) {
    opts = opts || {};
    const u = new SpeechSynthesisUtterance(String(text).replace(/<[^>]+>/g, " "));
    const v = pick(opts.gender || "f", opts.idx || 0, opts.accent || "en-US");
    if (v) { u.voice = v; u.lang = v.lang; } else u.lang = opts.accent || "en-US";
    const natural = v && /natural|neural|online|google/i.test(v.name);
    u.rate = opts.rate || (natural ? 0.95 : 0.9);
    if (!natural && opts.idx) u.pitch = (opts.gender === "m" ? 0.95 : 1.05) + (opts.gender === "m" ? -0.08 : 0.08) * opts.idx;
    if (opts.onend) u.onend = opts.onend;
    if (opts.onerror) u.onerror = opts.onerror;
    speechSynthesis.speak(u);
    return u;
  }
  /* play a script [[speaker, text], ...] with speakers {name: "f"|"m"}; returns a stop() function */
  function playScript(script, speakers, accent, onEnd) {
    try { speechSynthesis.cancel(); } catch (e) { alert("This browser cannot play audio. Try Chrome or Edge."); return () => {}; }
    let stopped = false, i = 0; const names = Object.keys(speakers || {});
    const next = () => {
      if (stopped) return; if (i >= script.length) { if (onEnd) onEnd(); return; }
      const [spk, text] = script[i]; const g = (speakers || {})[spk] || "f";
      const idx = Math.max(0, names.filter(n => (speakers[n] || "f") === g).indexOf(spk));
      say(text, { gender: g, idx, accent, onend: () => { i++; setTimeout(next, 300); }, onerror: () => { i++; setTimeout(next, 100); } });
    };
    next();
    return () => { stopped = true; try { speechSynthesis.cancel(); } catch (e) {} };
  }
  /* small settings control: two dropdowns (female, male voice) + a tip if no natural voice exists */
  function settingsHTML() {
    if (!ALL.length) load();
    const opt = (g) => { const saved = localStorage.getItem(g === "m" ? KM : KF) || "";
      return `<option value="">Best available</option>` + ranked(g, "en").map(v => `<option value="${v.name.replace(/"/g, "&quot;")}" ${v.name === saved ? "selected" : ""}>${v.name} (${v.lang})</option>`).join(""); };
    const hasNatural = ALL.some(v => /natural|neural|online|google/i.test(v.name));
    return `<div class="voice-set"><label>🗣️ Female voice <select onchange="PracticeVoice.choose('f', this.value)">${opt("f")}</select></label>
      <label>Male voice <select onchange="PracticeVoice.choose('m', this.value)">${opt("m")}</select></label>
      <button type="button" onclick="PracticeVoice.test()">▶ Test</button>
      ${hasNatural ? "" : `<div class="voice-tip">Tip: for more natural voices, open this page in Microsoft Edge (Natural voices) or Google Chrome while online.</div>`}</div>`;
  }
  function choose(g, name) { if (name) localStorage.setItem(g === "m" ? KM : KF, name); else localStorage.removeItem(g === "m" ? KM : KF); }
  function test() { try { speechSynthesis.cancel(); } catch (e) {} playScript([["A", "Hello. This is the first speaker."], ["B", "And this is the second speaker."]], { A: "f", B: "m" }, "en"); }
  const css = document.createElement("style");
  css.textContent = ".voice-set{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:14px;margin:8px 0}.voice-set select{max-width:240px;font:inherit;padding:3px 6px;border-radius:8px}.voice-set button{font:inherit;padding:3px 10px;border-radius:8px;border:1px solid #c3c8d4;background:#fff;cursor:pointer}.voice-tip{flex-basis:100%;color:#6b5a00;background:#FFF8DC;border-radius:8px;padding:6px 10px}";
  (document.head || document.documentElement).appendChild(css);
  window.PracticeVoice = { setVariant: n => { VARIANT = Math.max(0, n | 0); }, pick, say, playScript, settingsHTML, choose, test, voices: () => ALL.slice() };
})();
