// node shots-for-reader.js PAGE.html OUT-FOLDER : pictures of the page as a phone shows it, for a reader who is given pictures:
// 01 the first screen; 02 from the chart to the drawing of the bar, as the page opens; 03 the same after 3417 is typed (a bite in
// row 3); 04 the paragraphs under "What the count found" with the second chart, a bin tapped; 05... each folded part, opened; the foot.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const file = path.resolve(process.argv[2]), out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + file); await p.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10);
  const shot = async (name, sel1, sel2, pad) => {
    const box = await p.evaluate(([a, c]) => { const x = document.querySelector(a).getBoundingClientRect(), y = document.querySelector(c).getBoundingClientRect(); return { top: x.top + window.scrollY, bottom: y.bottom + window.scrollY }; }, [sel1, sel2]);
    await p.screenshot({ path: path.join(out, name + '.png'), fullPage: true, clip: { x: 0, y: Math.max(0, box.top - (pad || 8)), width: 390, height: box.bottom - box.top + 2 * (pad || 8) } });
  };
  await p.screenshot({ path: path.join(out, '01-first-screen.png') });
  await shot('02-chart-to-bar-as-the-page-opens', '#dots', '#p-axis');
  await p.evaluate(() => window.TwoPage.pick(3417)); await p.waitForTimeout(150); await shot('03-after-3417-is-typed', '#dots', '#p-axis');
  await p.evaluate(() => window.TwoPage.bin(30)); await p.waitForTimeout(100); await shot('04-what-the-count-found', '#h-found', '#p-wrong');
  const folds = await p.$$eval('details', d => d.map(x => x.id)); let k = 5;
  for (const id of folds) { await p.evaluate(i => { document.querySelectorAll('details').forEach(d => { d.open = d.id === i; }); }, id); await p.waitForTimeout(100); await shot(String(k).padStart(2, '0') + '-fold-' + id, '#' + id, '#' + id, 4); k++; }
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = false; })); await shot(String(k).padStart(2, '0') + '-foot', 'p.foot', 'p.foot');
  console.log('pictures: ' + fs.readdirSync(out).filter(f => f.endsWith('.png')).sort().join(' ') + '; page errors: ' + (errs.length ? errs.join(' ;; ') : 'none'));
  await b.close();
})();
