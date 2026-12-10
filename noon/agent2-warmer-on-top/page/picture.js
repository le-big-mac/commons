// node picture.js PAGE OUT.png : the front page's picture of this piece: the Zugspitze's months and hours after a guess, as a phone draws them at twice their size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#guesses button[data-v="16"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
  const box = await p.evaluate(() => { const a = document.getElementById('pair-say').getBoundingClientRect(), c = document.getElementById('tip').getBoundingClientRect(); return { x: 0, y: a.top + window.scrollY - 10, width: 390, height: c.bottom - a.top + 20 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
