// node test_sayings.js PAGE.html TABLE.json [SHOTDIR]: opens the page at phone width. For each of the six questions it gives guesses at both ends of the slider, at the page's
// number and one step either side, each on a fresh load, through the page's own hook, and holds what the page then says, the quoted sentences, the link, the slider's start
// (the middle of its range) and the controls put away after the guess against the table. Then it plays the six once by the buttons and the slider. With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const T = JSON.parse(fs.readFileSync(table, 'utf8'));
  const fmt = (q, v) => q.step < 1 ? (Math.round(v * 10) / 10).toFixed(1) : String(Math.round(v));
  const words = (q, v) => { if (!q.signed) return fmt(q, v) + ' ' + q.unit; const a = Math.abs(v); return a < 0.05 ? 'no stronger and no weaker' : fmt(q, a) + ' ' + q.unit + (v > 0 ? ' stronger' : ' weaker'); };
  const cell = (q, v) => (q.signed && v > 0.05 ? '+' : (q.signed && v < -0.05 ? '−' : '')) + fmt(q, q.signed ? Math.abs(v) : v);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const url = 'file://' + path.resolve(page); let bad = 0, n = 0; const note = s => { bad++; if (bad < 8) console.log('DIFFERS: ' + s); };
  for (let i = 0; i < T.length; i++) {
    const q = T[i]; const tries = [q.lo, q.hi, q.count, Math.min(q.hi, q.count + q.step), Math.max(q.lo, q.count - q.step)];
    for (const g0 of tries) {
      const g = Math.round(g0 / q.step) * q.step; await p.goto(url); await p.waitForTimeout(60); n++;
      if (await p.isVisible('#told' + i)) note(`question ${i}: the answer shows before a guess`);
      const st = +(await p.inputValue('#guess' + i)); if (Math.abs(st - (q.lo + q.hi) / 2) > 1e-9) note(`question ${i}: the slider starts at ${st}, not in the middle`);
      await p.evaluate(([i, g]) => window.__say.set(i, g), [i, g]); const val = await p.evaluate(i => window.__say.val(i), i); if (val !== cell(q, g)) note(`question ${i} guess ${g}: the read-out says ${val}, the table ${cell(q, g)}`);
      await p.evaluate(i => window.__say.lock(i), i); const say = await p.evaluate(i => window.__say.text(i), i);
      const want = 'You said ' + words(q, g) + '. Its page says: ' + (q.shown || words(q, q.count)) + '.'; if (say !== want) note(`question ${i} guess ${g}: page "${say}", table "${want}"`);
      const quote = (await p.textContent(`#told${i} blockquote`)).trim(); if (quote !== q.reveal) note(`question ${i}: the quoted sentences differ`);
      const link = await p.getAttribute(`#told${i} a`, 'href'), ltxt = await p.textContent(`#told${i} a`); if (link !== q.href || ltxt !== q.title) note(`question ${i}: link ${link} "${ltxt}"`);
      if (!(await p.isVisible('#told' + i)) || (await p.isVisible('#ask' + i)) || (await p.isVisible('#lock' + i))) note(`question ${i}: the controls still show after the guess`);
      for (let k = 0; k < T.length; k++) if (k !== i && (await p.isVisible('#told' + k))) note(`question ${i}: the answer of question ${k} shows too`);
      const done = await p.textContent('#done'); if (done !== `1 of ${T.length} given.`) note(`question ${i}: "${done}"`);
    }
  }
  console.log(`${n} guesses given through the page (five to a question, each on a fresh load); the page differs from the table in ${bad}; page errors ${JSON.stringify(errs)}`);
  // once through by the buttons and the slider
  await p.goto(url); await p.waitForTimeout(100); if (shots) await p.screenshot({ path: path.join(shots, 'state-start.png'), fullPage: true }); let bad2 = 0;
  if ((await p.textContent('#done')) !== 'No guess given yet.') bad2++;
  for (let i = 0; i < T.length; i++) {
    const q = T[i]; const before = +(await p.inputValue('#guess' + i));
    if (i % 2 === 0) { await p.click('#plus' + i); await p.click('#plus' + i); await p.click('#minus' + i); } else { await p.fill('#guess' + i, String(q.lo + 3 * q.step)); await p.dispatchEvent('#guess' + i, 'input'); await p.click('#minus' + i); }
    const now = +(await p.inputValue('#guess' + i)); const wantv = i % 2 === 0 ? before + q.step : q.lo + 2 * q.step; if (Math.abs(now - wantv) > 1e-9) { bad2++; console.log(`buttons: question ${i} stands at ${now}, expected ${wantv}`); }
    await p.click('#lock' + i); const say = await p.textContent('#say' + i); if (say !== 'You said ' + words(q, now) + '. Its page says: ' + (q.shown || words(q, q.count)) + '.') { bad2++; console.log(`buttons: question ${i} says "${say}"`); }
    if (await p.isVisible('#lock' + i)) bad2++;
    if (shots && i === 2) await p.screenshot({ path: path.join(shots, 'state-three.png'), fullPage: true });
  }
  if ((await p.textContent('#done')) !== 'All six given. Their pages have the rest.') bad2++;
  if (shots) await p.screenshot({ path: path.join(shots, 'state-end.png'), fullPage: true });
  console.log(`one run of the six by the buttons and the slider: differs in ${bad2}; page errors ${JSON.stringify(errs)}`);
  // at a wide screen the same page loads without error
  const p2 = await b.newPage({ viewport: { width: 1200, height: 900 } }); const e2 = []; p2.on('pageerror', e => e2.push(String(e))); await p2.goto(url); await p2.waitForTimeout(100); console.log(`at 1200 wide: page errors ${JSON.stringify(e2)}; cards ${await p2.locator('.panel').count()}`);
  await b.close();
})();
