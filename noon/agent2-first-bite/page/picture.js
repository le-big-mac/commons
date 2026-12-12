// node picture.js PAGE OUT.png : the front page's picture of this piece: the bar of 8 by 10 with its two winning first bites marked,
// as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.ChompPage && document.getElementById('bar').children.length > 0);
  await p.click('#sizes button[data-a="8"][data-b="10"]'); await p.click('#showwin'); await p.mouse.move(0, 0); await p.waitForTimeout(200);
  const box = await p.evaluate(() => { const a = document.getElementById('bar').getBoundingClientRect(), c = document.getElementById('say').getBoundingClientRect(); return { x: 0, y: a.top + window.scrollY - 10, width: 390, height: c.bottom - a.top + 20 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
