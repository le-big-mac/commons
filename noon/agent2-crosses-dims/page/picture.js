// node picture.js PAGE OUT.png : the front page's picture of this piece: the page from its title to its first board, as a phone draws it at
// twice its size, after one tap on "Show a way" (the bar filled).
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.CrossesPage && document.getElementById('say-beam').textContent.length > 10);
  await p.click('#show-beam'); await p.mouse.move(0, 0); await p.waitForTimeout(200);
  const ok = await p.evaluate(() => document.getElementById('say-beam').textContent.startsWith('Done: every one of the 27 cells')); if (!ok) throw new Error('the bar is not filled');
  const bottom = await p.evaluate(() => document.getElementById('say-beam').getBoundingClientRect().bottom + window.scrollY);
  await p.screenshot({ path: process.argv[3], clip: { x: 0, y: 0, width: 390, height: bottom + 6 }, fullPage: true }); await b.close(); })();
