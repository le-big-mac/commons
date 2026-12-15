// node test_weigh.js PAGE.html TABLE.json [SHOTDIR]: opens the page at phone width and plays its three tries, holding what the page shows against the builder's table.
// 0. before a guess: his figure for the resting place stands nowhere in the text a visitor can see, the second try is shut, and the guess button does nothing while the slider stands at its start.
// 1. the resting place: guesses near both ends of the slider, at his figure and a step either side, and at the plain average, each on a fresh load, through the page's own hook; then once by the buttons.
// 2. each of the nine resting places: the read-out, the distance and the density.  3. the adding, both ways and back.  With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const T = JSON.parse(fs.readFileSync(table, 'utf8'));
  const f1 = v => (Math.round(v * 10) / 10).toFixed(1), f2 = v => (Math.round(v * 100) / 100).toFixed(2), f3 = v => (Math.round(v * 1000) / 1000).toFixed(3);
  const ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const url = 'file://' + path.resolve(page); let bad = 0, n = 0; const note = s => { bad++; if (bad < 10) console.log('DIFFERS: ' + s); };
  // 0. before a guess
  await p.goto(url); await p.waitForTimeout(100); let bad0 = 0;
  const seen = await p.evaluate(() => document.body.innerText);
  for (const w of [f1(T.rest), f2(T.pick[0].rest), '28.3', '24.9']) if (seen.includes(w)) { bad0++; console.log('before a guess the page shows ' + w); }
  if (await p.isVisible('#after')) { bad0++; console.log('the second try is open before a guess'); }
  if (!(await p.isVisible('#wait'))) { bad0++; console.log('nothing says that the second try will open'); }
  if (!(await p.isDisabled('#lock0'))) { bad0++; console.log('the guess button is live while the slider stands at its start'); }
  if (Math.abs(+(await p.inputValue('#guess0')) - T.start) > 1e-9) { bad0++; console.log('the slider does not start at ' + T.start); }
  await p.evaluate(() => window.__weigh.lock0()); if (await p.isVisible('#told0')) { bad0++; console.log('a guess was taken with the slider at its start'); }
  if (!(await p.isVisible('#card2')) || !(await p.isVisible('#slip'))) { bad0++; console.log('the third try is not open from the start'); }
  if (shots) await p.screenshot({ path: path.join(shots, 'weigh-start.png'), fullPage: true });
  console.log(`0. before a guess: differs in ${bad0}`);
  // 1. the resting place
  const say = g => { const d = Math.round((g - T.rest) * 10) / 10; return 'You said ' + f1(g) + '. He reckoned ' + f1(T.rest) + (Math.abs(d) < 0.05 ? ': the same.' : ': yours is ' + f1(Math.abs(d)) + (d > 0 ? ' higher.' : ' lower.')); };
  for (const g0 of [T.lo + T.step, T.hi, T.rest, T.rest + T.step, T.rest - T.step, 24.8]) {
    const g = Math.round(g0 * 10) / 10; await p.goto(url); await p.waitForTimeout(60); n++;
    if (await p.isVisible('#told0')) note('the answer shows before a guess');
    await p.evaluate(g => window.__weigh.set0(g), g); const val = await p.evaluate(() => window.__weigh.val0()); if (val !== f1(g)) note(`guess ${g}: the read-out says ${val}`);
    if (await p.isDisabled('#lock0')) note(`guess ${g}: the guess button is still shut`);
    await p.evaluate(() => window.__weigh.lock0()); const s = await p.evaluate(() => window.__weigh.say0()); if (s !== say(g)) note(`guess ${g}: page "${s}", table "${say(g)}"`);
    if (!(await p.isVisible('#told0')) || (await p.isVisible('#ask0')) || (await p.isVisible('#lock0'))) note('the controls still show after the guess');
    if (!(await p.isVisible('#after')) || (await p.isVisible('#wait'))) note('the second try does not open after the guess');
    const rule = await p.textContent('#told0 p:nth-of-type(2)'); if (!rule.includes('is 28.3') || !rule.includes('is ' + f1(T.rest)) || !rule.includes('24.9')) note('the rule\'s sentence: ' + rule);
  }
  console.log(`1. the resting place: ${n} guesses given through the page, each on a fresh load; differs in ${bad}`);
  await p.goto(url); await p.waitForTimeout(80); let bad1 = 0;
  await p.click('#plus0'); await p.click('#plus0'); await p.click('#minus0'); let now = +(await p.inputValue('#guess0')); if (Math.abs(now - (T.start + T.step)) > 1e-9) { bad1++; console.log('buttons: the slider stands at ' + now); }
  await p.click('#minus0'); if (!(await p.isDisabled('#lock0'))) { bad1++; console.log('buttons: back at the start the guess button is live'); }
  await p.fill('#guess0', '23.2'); await p.dispatchEvent('#guess0', 'input'); await p.click('#lock0'); if ((await p.textContent('#say0')) !== say(23.2)) { bad1++; console.log('by the slider: ' + await p.textContent('#say0')); }
  if (shots) await p.screenshot({ path: path.join(shots, 'weigh-after-guess.png'), fullPage: true });
  console.log(`   once by the buttons and the slider: differs in ${bad1}`);
  // 2. the nine resting places
  let bad2 = 0;
  if ((await p.textContent('#val1')) !== '1') { bad2++; console.log('the choice does not start at the first'); }
  for (const q of T.pick) {
    await p.evaluate(k => window.__weigh.pick(k), q.k);
    const out = await p.evaluate(() => window.__weigh.pickout()), dn = await p.evaluate(() => window.__weigh.pickdens());
    const want = 'The ' + ORD[q.k - 1] + ' resting place, from turning points ' + q.k + ' to ' + (q.k + 2) + ': ' + f2(q.rest) + '. That is ' + f2(q.motion) + ' divisions from the ' + f2(T.stood) + ' where the arm had stood.';
    const wantd = 'Density of the Earth: ' + f2(q.dens) + ' times that of water';
    if (out !== want) { bad2++; console.log(`resting place ${q.k}: page "${out}", table "${want}"`); }
    if (dn !== wantd) { bad2++; console.log(`resting place ${q.k}: page "${dn}", table "${wantd}"`); }
  }
  await p.evaluate(() => window.__weigh.pick(1)); for (let i = 0; i < 10; i++) await p.click('#plus1'); if ((await p.textContent('#val1')) !== '9') { bad2++; console.log('the + button runs past the ninth'); }
  for (let i = 0; i < 10; i++) await p.click('#minus1'); if ((await p.textContent('#val1')) !== '1') { bad2++; console.log('the - button runs past the first'); }
  await p.fill('#pick', '5'); await p.dispatchEvent('#pick', 'input'); if (!(await p.textContent('#pickdens')).includes(f2(T.pick[4].dens))) { bad2++; console.log('the slider at five'); }
  console.log(`2. the nine resting places: differs in ${bad2}`);
  // 3. the adding
  let bad3 = 0; const lst = d => d.map(f2).join(' ');
  const want3 = slip => 'The six average ' + f2(slip ? T.m6s : T.m6) + (slip ? ', his printed figure' : '') + '; the 23 average ' + f2(T.m23) + '; all 29 average ' + f3(slip ? T.m_slip : T.m_true) + '.';
  if ((await p.textContent('#meanout')) !== want3(false)) { bad3++; console.log('as printed: ' + await p.textContent('#meanout')); }
  if ((await p.textContent('#list6')) !== lst(T.d29.slice(0, 6)) || (await p.textContent('#list23')) !== lst(T.d29.slice(6))) { bad3++; console.log('the lists as printed differ'); }
  await p.click('#slip'); const d2 = T.d29.slice(); d2[2] = 5.88;
  if ((await p.textContent('#meanout')) !== want3(true)) { bad3++; console.log('with the slip: ' + await p.textContent('#meanout')); }
  if ((await p.textContent('#list6')) !== lst(d2.slice(0, 6))) { bad3++; console.log('the list with the slip differs'); }
  if (shots) await p.screenshot({ path: path.join(shots, 'weigh-end.png'), fullPage: true });
  await p.click('#slip'); if ((await p.textContent('#meanout')) !== want3(false)) { bad3++; console.log('back again: ' + await p.textContent('#meanout')); }
  console.log(`3. the adding, both ways and back: differs in ${bad3}`);
  const p2 = await b.newPage({ viewport: { width: 1200, height: 900 } }); const e2 = []; p2.on('pageerror', e => e2.push(String(e))); await p2.goto(url); await p2.waitForTimeout(100);
  console.log(`at 1200 wide: page errors ${JSON.stringify(e2)}; panels ${await p2.locator('.panel').count()}`);
  console.log(`all: the page differs from the table in ${bad0 + bad + bad1 + bad2 + bad3}; page errors ${JSON.stringify(errs)}`);
  await b.close();
})();
