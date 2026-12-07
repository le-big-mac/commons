// node picture.js PAGE OUT.png : the front page's picture of this piece: the page's second bin half-way through a run with slippery discs, and
// beside it the chart of that run so far, the first run (grey) and water's curve (dashed), as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  const wait = (a, v) => p.waitForFunction(([x, y]) => document.body.getAttribute(x) === y, [a, v], { timeout: 300000 });
  await p.goto('file://' + path.resolve(process.argv[2])); await wait('data-settled', '1'); await p.click('#guess1 button[data-g="Just as fast"]'); await wait('data-done', '1'); await wait('data-try', 'ready');
  await p.click('#kinds button[data-k="4"]'); await p.waitForFunction(() => { const m = /^(\d+) discs left$/.exec(document.getElementById('binsay2').textContent); return m && +m[1] <= 470; }, null, { timeout: 300000 });
  await p.evaluate(() => document.getElementById('stage2').scrollIntoView({ block: 'start' })); await p.locator('#stage2').screenshot({ path: process.argv[3] }); await b.close(); })();
