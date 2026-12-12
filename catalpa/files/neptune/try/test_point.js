// node test_point.js PAGE.html PROFILE.tsv [SHOTDIR]: opens the page at phone width and sets every one of its 540
// cases (three distances, 180 directions) through the page's own hook, holding what the page then says and draws
// against the table: the misfit, the mass in Earths, the 29 points of the line (in three strokes), the direction of the dot; then,
// with the telescope pointed, how far from the planet it says the direction is and where it says the best is.
// Last, one pass by the buttons and the slider. With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const L = fs.readFileSync(table, 'utf8').trim().split('\n'); const head = L[0].split('\t'); const rows = L.slice(1).map(l => l.split('\t'));
  const TRUTH = 329.69, NEPE = 16.9428;          // Neptune's mass in Earths, as the page carries it
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(200);
  const fm = c => c >= 1000 ? (Math.round(c) + '').replace(/(\d)(\d{3})$/, '$1,$2') : (c >= 100 ? Math.round(c) + '' : c.toFixed(1));
  const names = ['lv', 'ad', 'true'], EXACT = [-3.79, -4.60, 1.13]; let bad = 0, n = 0, nomass = 0; const C0 = Math.max(...rows.map(x => +x[3]));          // the misfit with no planet: the table's largest
  const best = names.map(nm => { const r = rows.filter(x => x[0] === nm); let k = 0; r.forEach((x, i) => { if (+x[3] < +r[k][3]) k = i; }); return k; });
  for (let d = 0; d < 3; d++) {
    const r = rows.filter(x => x[0] === names[d]); if (r.length !== 180) { console.log('NOT 180 ROWS FOR', names[d]); process.exit(1); }
    for (let i = 0; i < 180; i++) {
      await p.evaluate(([d, i]) => window.__try.set(d, i), [d, i]); n++;
      const say = await p.textContent('#say'); const pts = (await p.$$eval('#curve polyline', e => e.map(x => x.getAttribute('points')))).join(' ').trim().split(' '); const dir = await p.getAttribute('#you', 'data-dir'); const val = await p.textContent('#val');
      const chi = +r[i][3], mass = +r[i][4] * NEPE;
      const help = chi < C0 - 0.5; if (!help) nomass++; const want = help ? `Planet at ${i * 2}°: misfit ${fm(chi)}. The best planet in this direction would weigh ${mass < 10 ? mass.toFixed(1) : Math.round(mass)} Earths (Neptune weighs 17).` : `Planet at ${i * 2}°: misfit ${fm(chi)}. No planet in this direction helps at all.`;
      // the line's last point against the table's last column (the pull at 1840)
      const y1840 = 10 + (50 - +r[i][head.length - 1]) / 145 * 184; const got = +pts[28].split(',')[1];
      if (say !== want || pts.length !== 29 || +dir !== i * 2 || val !== i * 2 + '°' || Math.abs(got - y1840) > 0.051) { bad++; if (bad < 6) console.log('DIFFERS:', names[d], i * 2, '|', say, '|', want, '|', pts.length, dir, val, got, y1840); }
    }
  }
  console.log(`${n} cases set; the page differs from the table in ${bad}; cases where the page says no planet helps ${nomass}; page errors ${JSON.stringify(errs)}`);
  // with the telescope pointed
  await p.evaluate(() => window.__try.look()); let bad2 = 0, found = 0;
  for (let d = 0; d < 3; d++) for (let i = 0; i < 180; i++) {
    await p.evaluate(([d, i]) => window.__try.set(d, i), [d, i]); const t = await p.textContent('#told');
    const o = ((i * 2 - TRUTH + 540) % 360) - 180, ob = EXACT[d]; const side = v => Math.abs(v).toFixed(1) + '° ' + (v < 0 ? 'behind' : 'ahead of');
    const w1 = `You are pointing ${Math.abs(o) > 21 ? Math.round(Math.abs(o)) + '° ' + (o < 0 ? 'behind' : 'ahead of') : side(o)} it${Math.abs(o) <= 5 ? ': within five degrees, the mark the main page uses for "found".' : '.'}`; const w2 = `With the planet at ${['Le Verrier\'s distance', 'Adams\'s distance', 'the nearer distance'][d]}, the figures fit best near ${best[d] * 2}° on this dial (misfit ${fm(+rows.filter(x => x[0] === names[d])[best[d]][3])}); exactly, ${side(ob)} the planet.`;
    if (Math.abs(o) <= 5) found++;
    if (!t.includes(w1) || !t.includes(w2) || !t.includes('Neptune stood at 329.7° that day.')) { bad2++; if (bad2 < 6) console.log('TOLD DIFFERS:', names[d], i * 2, '|', t); }
  }
  console.log(`with the telescope pointed: ${3 * 180} cases; differs in ${bad2}; cases told "found" ${found} (five directions at each distance lie within five degrees)`);
  // by the buttons and the slider
  await p.evaluate(() => window.__try.hide()); await p.click('#d1'); await p.fill('#dir', '300'); await p.dispatchEvent('#dir', 'input');
  for (let z = 0; z < 2; z++) await p.click('#p20'); await p.click('#m2'); await p.click('#m20'); await p.click('#p2');
  const v = await p.textContent('#val'); const hidden = await p.getAttribute('#after', 'hidden'); await p.click('#look'); const lab = await p.textContent('#look'); const told = await p.textContent('#told');
  console.log(`by the buttons: Adams's distance, the slider to 300, +20 twice, -2, -20, +2 gives ${v} (should be 320°); the planet hidden before the telescope is pointed: ${hidden !== null}; the button then reads "${lab}"; told: ${told.slice(0, 90)}`);
  if (shots) { await p.evaluate(() => { window.__try.hide(); window.__try.set(0, 50); }); await p.locator('.panel').screenshot({ path: path.join(shots, 'state-start.png') }); await p.evaluate(() => { window.__try.set(0, 163); window.__try.look(); }); await p.locator('.panel').screenshot({ path: path.join(shots, 'state-told.png') }); await p.evaluate(() => window.__try.set(2, 166)); await p.locator('.panel').screenshot({ path: path.join(shots, 'state-nearer.png') }); }
  await b.close(); if (bad || bad2 || errs.length || v !== '320°') process.exit(1);
})();
