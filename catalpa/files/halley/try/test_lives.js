// node test_lives.js PAGE.html TABLE.json [SHOTDIR]: opens the page at phone width and plays its three tries, holding what the page shows against the builder's table.
// 0. before a guess: nothing a visitor can see gives the answer; the second and third tries are shut; the guess button does nothing until the slider has been moved.
// 1. the guess: every value the slider can take (101), each on a fresh load, through the page's own hook; then once by the buttons a visitor would press.
// 2. the odds: every pair of age and years the table allows (3,486) and the even wager at every age (83); then by the buttons and Halley's two cases.
// 3. the price: every pair of age and rate (720), each with its line on the fund's 7 years' purchase; then by the buttons. With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const T = JSON.parse(fs.readFileSync(table, 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const url = 'file://' + path.resolve(page); let bad = 0, n = 0; const note = s => { bad++; if (bad < 10) console.log('DIFFERS: ' + s); };
  // 0. before a guess
  await p.goto(url); await p.waitForTimeout(100); let bad0 = 0;
  const seen = await p.evaluate(() => document.body.innerText);
  for (const w of ['46', '242', '531', '57 and 58', 'even chance', '653', '661', 'years\' purchase']) if (seen.includes(w)) { bad0++; console.log('before a guess the page shows ' + w); }
  if (await p.isVisible('#after')) { bad0++; console.log('the later tries are open before a guess'); }
  if (!(await p.isVisible('#wait'))) { bad0++; console.log('nothing says that the later tries will open'); }
  if (!(await p.isDisabled('#lock0'))) { bad0++; console.log('the guess button is live before the slider has been moved'); }
  if (+(await p.inputValue('#guess0')) !== T.start) { bad0++; console.log('the slider does not start at ' + T.start); }
  await p.evaluate(() => window.__lives.lock0()); if (await p.isVisible('#told0')) { bad0++; console.log('a guess was taken before the slider was moved'); }
  if ((await p.evaluate(() => window.__lives.list())).includes('855')) { bad0++; console.log('the table\'s numbers are in the page before a guess'); }
  const box = await p.locator('#guess0').boundingBox(); if (!box || box.y + box.height > 900) { bad0++; console.log('the first control is not within the first screen (it ends at ' + (box ? Math.round(box.y + box.height) : 'nowhere') + ')'); }
  if (shots) await p.screenshot({ path: path.join(shots, 'lives-start.png'), fullPage: true });
  console.log(`0. before a guess: differs in ${bad0}`);
  // 1. the guess
  for (const k of Object.keys(T.say0)) {
    await p.goto(url); await p.evaluate(v => { window.__lives.set0(v); window.__lives.lock0(); }, +k); n++;
    const got = await p.evaluate(() => window.__lives.say0()); if (got !== T.say0[k]) note('guess ' + k + ': page "' + got + '", table "' + T.say0[k] + '"');
    if (await p.isVisible('#ask0')) note('guess ' + k + ': the slider is still there after the guess');
    if (!(await p.isVisible('#after'))) note('guess ' + k + ': the later tries did not open');
    if (await p.isVisible('#wait')) note('guess ' + k + ': the waiting line is still there');
    if (!(await p.isVisible('#curve1 svg'))) note('guess ' + k + ': the curve of the table is not drawn');
    if (!(await p.evaluate(() => window.__lives.list())).includes('1000, 855, 798')) note('guess ' + k + ': the table\'s numbers are not listed after the guess');
  }
  await p.goto(url); await p.click('#plus0'); await p.click('#plus0'); await p.click('#minus0'); const shown = await p.textContent('#val0'); await p.click('#lock0'); n++;
  const viaUI = await p.textContent('#say0'); const want = T.say0[String(T.start + 1)]; if (shown !== String(T.start + 1) || viaUI !== want) note('by the buttons: shown ' + shown + ', page "' + viaUI + '"');
  if (shots) await p.screenshot({ path: path.join(shots, 'lives-told.png'), fullPage: true });
  console.log(`1. the guess: ${n} plays, differs in ${bad}`); const b1 = bad;
  // 2. the odds
  const outs = await p.evaluate(cases => cases.map(c => { window.__lives.set1(c[0], c[1]); return [window.__lives.out1(), window.__lives.near1()]; }), T.say1.map(c => [c[0], c[1]]));
  T.say1.forEach((c, i) => { n++; if (outs[i][0] !== c[2]) note('odds ' + c[0] + ', ' + c[1] + ': page "' + outs[i][0] + '", table "' + c[2] + '"'); if (outs[i][1] !== T.near1[String(c[0])]) note('even wager ' + c[0] + ': page "' + outs[i][1] + '"'); });
  await p.click('#case25'); n++; const c25 = T.say1.find(c => c[0] === 25 && c[1] === 1); if ((await p.textContent('#out1')) !== c25[2]) note('Halley\'s case of 25: page "' + (await p.textContent('#out1')) + '"');
  await p.click('#case40'); await p.click('#plusX'); await p.click('#minusX'); await p.click('#plusN'); await p.click('#minusN'); n++;
  const c40 = T.say1.find(c => c[0] === 40 && c[1] === 7); if ((await p.textContent('#out1')) !== c40[2]) note('Halley\'s case of 40 by the buttons: page "' + (await p.textContent('#out1')) + '"');
  if ((await p.textContent('#valX')) !== '40' || (await p.textContent('#valN')) !== '7') note('odds by the buttons: the read-outs show ' + (await p.textContent('#valX')) + ' and ' + (await p.textContent('#valN')));
  await p.evaluate(() => window.__lives.set1(83, 50)); n++; const c83 = T.say1.find(c => c[0] === 83 && c[1] === 1); if ((await p.textContent('#out1')) !== c83[2] || (await p.textContent('#valN')) !== '1') note('at 83 the years are not held to one');
  await p.evaluate(() => window.__lives.set1(30, 30));
  if (shots) await p.screenshot({ path: path.join(shots, 'lives-odds.png'), fullPage: true });
  console.log(`2. the odds: ${T.say1.length + 3} plays, differs in ${bad - b1}`); const b2 = bad;
  // 3. the price
  const pr = await p.evaluate(cases => cases.map(c => { window.__lives.set2(c[0], c[1]); return [window.__lives.out2(), window.__lives.near2()]; }), T.say2.map(c => [c[0], c[1]]));
  T.say2.forEach((c, i) => { n++; if (pr[i][0] !== c[2]) note('price ' + c[0] + ' at ' + c[1] + ': page "' + pr[i][0] + '", table "' + c[2] + '"'); if (pr[i][1] !== c[3]) note('the fund\'s seven years\' purchase, ' + c[0] + ' at ' + c[1] + ': page "' + pr[i][1] + '"'); });
  await p.evaluate(() => window.__lives.set2(10, 6)); await p.click('#plusA'); await p.click('#minusA'); await p.click('#plusR'); await p.click('#minusR'); n++;
  const c10 = T.say2.find(c => c[0] === 10 && c[1] === 6); if ((await p.textContent('#out2')) !== c10[2]) note('price by the buttons: page "' + (await p.textContent('#out2')) + '"');
  if ((await p.textContent('#valA')) !== '10' || (await p.textContent('#valR')) !== '6') note('price by the buttons: the read-outs show ' + (await p.textContent('#valA')) + ' and ' + (await p.textContent('#valR')));
  if (shots) await p.screenshot({ path: path.join(shots, 'lives-price.png'), fullPage: true });
  console.log(`3. the price: ${T.say2.length + 1} plays, differs in ${bad - b2}`);
  console.log(`all: ${n} plays; the page differs from the table in ${bad}; before a guess ${bad0}; page errors [${errs.join('; ')}]`);
  await b.close(); process.exit(bad || bad0 || errs.length ? 1 : 0);
})();
