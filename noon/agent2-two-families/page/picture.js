// node picture.js PAGE OUT.png : the front page's picture of this piece: every width as a dot, the two bands, as the page opens,
// as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10);
  await p.mouse.move(0, 0); await p.waitForTimeout(200);
  const box = await p.evaluate(() => { const a = document.getElementById('dots').getBoundingClientRect(); return { x: 0, y: a.top + window.scrollY - 1, width: 390, height: a.height + 6 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
