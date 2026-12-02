// shots-for-reader.js PAGE OUTDIR : what a reader with a phone sees: the first screen; after pressing "any drop"; after moving the hour to three in
// the afternoon; after setting the second slider to one hour on; the whole page with every fold open; and the page's words as text.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]); const out = process.argv[3];
  const c = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2 }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(200);
  await p.screenshot({ path: path.join(out, '1-first-screen.png') });
  await p.locator('#kind button[data-q="1"]').click(); await p.waitForTimeout(100); await p.screenshot({ path: path.join(out, '2-after-pressing-any-drop.png') });
  await p.locator('#kind button[data-q="0"]').click(); await p.locator('#hour').focus(); for (let k = 0; k < 8; k++) await p.keyboard.press('ArrowRight'); await p.waitForTimeout(100); await p.screenshot({ path: path.join(out, '3-hour-moved-to-3pm.png') });
  await p.locator('#back').click(); await p.locator('#wait').focus(); for (let k = 0; k < 3; k++) await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(100); await p.evaluate(() => window.scrollTo(0, 0)); await p.screenshot({ path: path.join(out, '4-second-slider-one-hour-on.png') });
  await p.locator('#back').click(); await p.evaluate(() => window.scrollTo(0, 0)); await p.screenshot({ path: path.join(out, '5-whole-page-folds-shut.png'), fullPage: true });
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(100);
  fs.writeFileSync(path.join(out, 'page-words.txt'), await p.evaluate(() => document.body.innerText));
  const h = await p.evaluate(() => document.documentElement.scrollHeight); let k = 0;
  for (let y = 0; y < h; y += 1500) { await p.screenshot({ path: path.join(out, '6-folds-open-part-' + (++k) + '.png'), fullPage: true, clip: { x: 0, y, width: 390, height: Math.min(1500, h - y) } }); }
  console.log('pictures written; the page with every fold open is ' + h + ' px high, in ' + k + ' parts'); await b.close(); })();
