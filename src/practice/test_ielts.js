// Headless logic test for the IELTS app (fake DOM)
const fs = require('fs'), path = require('path'), vm = require('vm');
const APP = [path.join(__dirname, '..', 'IELTS Practice App'), path.join(__dirname, '..', '..', 'practice'), path.join(__dirname, '..')].find(p => fs.existsSync(path.join(p, 'index.html')));
const mk = () => ({ innerHTML: '', textContent: '', style: {}, classList: { add(){}, remove(){}, toggle(){} }, addEventListener(){}, querySelector: () => mk(), prepend(){}, remove(){}, appendChild(){} });
const store = {};
const ctx = { document: { querySelector: () => mk(), createElement: () => mk(), addEventListener(){}, getElementById: () => null, body: mk() },
  localStorage: { getItem: k => store[k] || null, setItem: (k, v) => store[k] = v }, speechSynthesis: { getVoices: () => [], cancel(){}, speak(){} },
  setInterval: () => 0, clearInterval(){}, setTimeout(){}, alert(){}, confirm: () => true, scrollTo(){}, addEventListener(){}, console, URL: {}, Blob: function(){} };
ctx.window = ctx; vm.createContext(ctx);
for (const f of ['data.js', 'ielts.js']) vm.runInContext(fs.readFileSync(path.join(APP, f), 'utf8'), ctx, { filename: f });
console.log(JSON.stringify(vm.runInContext(`(() => {
  const errs = [], ids = new Set(); const tests = [];
  D.listening.forEach(t => tests.push(['L', 'ac', t])); ['ac', 'gt'].forEach(m => D.reading[m].forEach(t => tests.push(['R', m, t])));
  for (const [kind, mod, t] of tests) {
    S.module = mod; startTest(kind, t.id, false);
    let raw = 0, max = 0;
    for (const it of allItems(t)) {
      if (ids.has(it.id)) errs.push('dup ' + it.id); ids.add(it.id);
      const key = it.kind === 'multi2' ? it.ans.slice() : it.ans[0];
      raw += itemScore(it, key); max += itemMax(it);
      if (it.kind === 'gap' && itemScore(it, ' ' + it.ans[0].toUpperCase() + '. ') !== 1) errs.push('gap normalize ' + it.id);
      if (it.kind !== 'gap' && it.kind !== 'multi2' && itemScore(it, '__wrong') !== 0) errs.push('wrong scored ' + it.id);
    }
    if (raw !== 40 || max !== 40) errs.push(t.id + ' key gives ' + raw + '/' + max);
    for (let p = 0; p < t.parts.length; p++) { S.current.part = p; try { showRunner(false); showRunner(true); } catch (e) { errs.push('render ' + t.id + ' ' + e.message); } }
    allItems(t).forEach(it => S.current.ans[it.id] = it.kind === 'multi2' ? it.ans.slice() : it.ans[0]);
    finishTest(); if (S.history[0].raw !== 40 || S.history[0].band !== 9) errs.push('finish ' + t.id + ' ' + S.history[0].raw + ' band ' + S.history[0].band);
    try { reviewAttempt(0); home(); } catch (e) { errs.push('review ' + e.message); }
  }
  for (const m of ['ac', 'gt']) { S.module = m; writingList().forEach(w => { try { openWriting(w.id); S.writing[w.id].show = true; openWriting(w.id); } catch (e) { errs.push('writing ' + w.id + ' ' + e.message); } }); }
  D.speaking.forEach(s => [1, 2, 3].forEach(p => { try { openSpeaking(s.id, p); } catch (e) { errs.push('speaking ' + s.id + p + ' ' + e.message); } }));
  const bands = [[40, 'L'], [30, 'L'], [23, 'L'], [30, 'ac'], [30, 'gt']].map(([r, t]) => t + r + '=' + band(t, r));
  return { errs, tests: tests.length, items: ids.size, bands };
})()`, ctx)));
