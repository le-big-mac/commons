// node test_dip.js PAGE.html TABLE.json [SHOTDIR]: opens the page at phone width and plays its three tries, holding what the page shows against the builder's table.
// 0. before a guess: nothing a visitor can see gives the answer; the second and third tries are shut; the guess button does nothing until the slider has been moved.
// 1. the guess: every value the slider can take (31), each on a fresh load, through the page's own hook; then once by the buttons a visitor would press.
// 2. the measuring: thirty pairs of height and angle, and once by the buttons.  3. the air: each of the five buttons.  With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const T = JSON.parse(fs.readFileSync(table, 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const url = 'file://' + path.resolve(page); let bad = 0, n = 0; const note = s => { bad++; if (bad < 10) console.log('DIFFERS: ' + s); };
  // 0. before a guess
  await p.goto(url); await p.waitForTimeout(100); let bad0 = 0;
  const seen = await p.evaluate(() => document.body.innerText);
  for (const w of ['34', '36', '33.', 'over one Moon', 'half a degree', '1.2 Moon', '7,156', '6,371']) if (seen.includes(w)) { bad0++; console.log('before a guess the page shows ' + w); }
  if (await p.isVisible('#after')) { bad0++; console.log('the later tries are open before a guess'); }
  if (!(await p.isVisible('#wait'))) { bad0++; console.log('nothing says that the later tries will open'); }
  if (!(await p.isDisabled('#lock0'))) { bad0++; console.log('the guess button is live before the slider has been moved'); }
  if (Math.abs(+(await p.inputValue('#guess0')) - T.start) > 1e-9) { bad0++; console.log('the slider does not start at ' + T.start); }
  await p.evaluate(() => window.__dip.lock0()); if (await p.isVisible('#told0')) { bad0++; console.log('a guess was taken before the slider was moved'); }
  const box = await p.locator('#guess0').boundingBox(); if (!box || box.y + box.height > 900) { bad0++; console.log('the first control is not within the first screen (it ends at ' + (box ? Math.round(box.y + box.height) : 'nowhere') + ')'); }
  if (shots) await p.screenshot({ path: path.join(shots, 'dip-start.png'), fullPage: true });
  console.log(`0. before a guess: differs in ${bad0}`);
  // 1. the guess
  for (const k of Object.keys(T.say0)) {
    await p.goto(url); await p.evaluate(v => { window.__dip.set0(v); window.__dip.lock0(); }, +k); n++;
    const got = await p.evaluate(() => window.__dip.say0()); if (got !== T.say0[k]) note('guess ' + k + ': page "' + got + '", table "' + T.say0[k] + '"');
    if (await p.isVisible('#ask0')) note('guess ' + k + ': the slider is still there after the guess');
    if (!(await p.isVisible('#after')) || !(await p.isVisible('#sky0 svg'))) note('guess ' + k + ': the later tries or the picture did not open');
    if (await p.isVisible('#wait')) note('guess ' + k + ': the waiting line is still there');
  }
  await p.goto(url); await p.click('#plus0'); await p.click('#plus0'); await p.click('#minus0'); const shown = await p.textContent('#val0'); await p.click('#lock0'); n++;
  const viaUI = await p.textContent('#say0'); const want = T.say0[(T.start + T.step).toFixed(1)]; if (shown !== (T.start + T.step).toFixed(1) || viaUI !== want) note('by the buttons: shown ' + shown + ', page "' + viaUI + '"');
  if (shots) await p.screenshot({ path: path.join(shots, 'dip-told.png'), fullPage: true });
  console.log(`1. the guess: ${n} plays, differs in ${bad}`); const b1 = bad;
  // 2. the measuring
  for (const c of T.say1) {
    await p.evaluate(x => window.__dip.set1(x.h, x.a), c); n++;
    const o = await p.evaluate(() => window.__dip.out1()), q = await p.evaluate(() => window.__dip.near1());
    if (o !== c.out) note('measuring ' + c.h + ' m, ' + c.a + ': page "' + o + '", table "' + c.out + '"'); if (q !== c.near) note('measuring ' + c.h + ' m, ' + c.a + ' (a minute either way): page "' + q + '", table "' + c.near + '"');
  }
  await p.evaluate(() => window.__dip.set1(350, 34)); await p.click('#plusH'); await p.click('#minusH'); await p.click('#minusA'); await p.click('#plusA'); n++;
  const mid = T.say1.find(c => c.h === 350 && c.a === 34); if ((await p.textContent('#out1')) !== mid.out) note('measuring by the buttons: page "' + (await p.textContent('#out1')) + '"');
  if ((await p.textContent('#valH')) !== '350' || (await p.textContent('#valA')) !== '34.0') note('measuring by the buttons: the read-outs show ' + (await p.textContent('#valH')) + ' and ' + (await p.textContent('#valA')));
  console.log(`2. the measuring: ${T.say1.length + 1} plays, differs in ${bad - b1}`); const b2 = bad;
  // 3. the air
  for (let i = 0; i < T.say2.length; i++) {
    await p.click('#air' + i); n++; const o = await p.textContent('#out2'); if (o !== T.say2[i]) note('air ' + i + ': page "' + o + '", table "' + T.say2[i] + '"');
    const on = await p.evaluate(j => document.getElementById('air' + j).classList.contains('on'), i); if (!on) note('air ' + i + ': its button is not marked');
    if ((await p.textContent('#air' + i)) !== T.airs[i]) note('air ' + i + ': the button says "' + (await p.textContent('#air' + i)) + '"');
  }
  if (shots) await p.screenshot({ path: path.join(shots, 'dip-air.png'), fullPage: true });
  console.log(`3. the air: ${T.say2.length} plays, differs in ${bad - b2}`);
  console.log(`all: ${n} plays; the page differs from the table in ${bad}; before a guess ${bad0}; page errors [${errs.join('; ')}]`);
  await b.close(); process.exit(bad || bad0 || errs.length ? 1 : 0);
})();
