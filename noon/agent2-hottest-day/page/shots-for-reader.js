// node shots-for-reader.js PAGE.html OUT-FOLDER : pictures of the page as a phone shows it, for a reader who is given only pictures:
// 01 the first screen; 02 the chart with its buttons and its sentence, as the page opens; 03 the same after "two waves" is pressed;
// 04 Helgoland's summer by a month's mean; 05 the Zugspitze's winter by a month's mean; 06 the paragraphs under "What the count found";
// 07 the row of dots after a tap on Helgoland's dot; 08... each folded part, opened; then the foot.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const file = path.resolve(process.argv[2]), out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + file); await p.waitForFunction(() => window.HotPage && document.getElementById('say').textContent.length > 10);
  const shot = async (name, sel1, sel2, pad) => {          // from the top of the first thing to the bottom of the second, the whole width
    const box = await p.evaluate(([a, c]) => { const x = document.querySelector(a).getBoundingClientRect(), y = document.querySelector(c).getBoundingClientRect(); return { top: x.top + window.scrollY, bottom: y.bottom + window.scrollY }; }, [sel1, sel2]);
    await p.screenshot({ path: path.join(out, name + '.png'), fullPage: true, clip: { x: 0, y: Math.max(0, box.top - (pad || 8)), width: 390, height: box.bottom - box.top + 2 * (pad || 8) } });
  };
  await p.screenshot({ path: path.join(out, '01-first-screen.png') });
  await shot('02-the-chart-as-the-page-opens', '#places', '#probe');
  await p.tap('#ways button[data-how="w2"]'); await p.waitForTimeout(150); await shot('03-after-two-waves-is-pressed', '#chart', '#probe');
  await p.tap('#places button[data-key="02115"]'); await p.tap('#ways button[data-how="r31"]'); await p.tap('#views button[data-view="summer"]'); await p.waitForTimeout(150); await shot('04-helgoland-summer-months-mean', '#places', '#probe');
  await p.tap('#places button[data-key="05792"]'); await p.tap('#views button[data-view="winter"]'); await p.waitForTimeout(150); await shot('05-zugspitze-winter-months-mean', '#places', '#probe');
  await shot('06-what-the-count-found', '#h-found', '#p-cold');
  await p.evaluate(() => window.HotPage.selectByName('Helgoland')); await p.waitForTimeout(150); await shot('07-every-station-helgoland-tapped', '#h-dots', '#dotsay');
  const folds = await p.$$eval('details', d => d.map(x => x.id)); let k = 8;
  for (const id of folds) { await p.evaluate(i => { document.querySelectorAll('details').forEach(d => { d.open = d.id === i; }); }, id); await p.waitForTimeout(100); await shot(String(k).padStart(2, '0') + '-fold-' + id, '#' + id, '#' + id, 4); k++; }
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = false; })); await shot(String(k).padStart(2, '0') + '-foot', 'p.foot', 'p.foot');
  console.log('pictures: ' + fs.readdirSync(out).filter(f => f.endsWith('.png')).sort().join(' ') + '; page errors: ' + (errs.length ? errs.join(' ;; ') : 'none'));
  await b.close();
})();
