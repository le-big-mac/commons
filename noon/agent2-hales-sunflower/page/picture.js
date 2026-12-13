// node picture.js PAGE OUT.png : the front page's picture of this piece: the page as it opens, from its title to its two bars, as a phone
// draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10);
  await p.waitForFunction(() => document.getElementById('plate').naturalWidth > 0); await p.mouse.move(0, 0); await p.waitForTimeout(200);
  const bottom = await p.evaluate(() => document.getElementById('bars').getBoundingClientRect().bottom + window.scrollY);
  await p.screenshot({ path: process.argv[3], clip: { x: 0, y: 0, width: 390, height: bottom + 6 }, fullPage: true }); await b.close(); })();
