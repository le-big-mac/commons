// node picture.js PAGE OUT.png : the front page's picture of this piece: Helgoland's summer with the longest day and the
// warmest day marked (by the smooth curve of two waves), as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HotPage && document.getElementById('say').textContent.length > 10);
  await p.click('#places button[data-key="02115"]'); await p.click('#views button[data-view="summer"]'); await p.mouse.move(0, 0); await p.waitForTimeout(200);
  const box = await p.evaluate(() => { const a = document.getElementById('chart').getBoundingClientRect(); return { x: 0, y: a.top + window.scrollY - 1, width: 390, height: a.height + 6 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
