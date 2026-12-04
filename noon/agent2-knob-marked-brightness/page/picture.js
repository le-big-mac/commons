// node picture.js PAGE OUT.png : the front page's picture of this piece: the photograph and the strip after a guess, with black lifted
// (Brightness +14, Contrast 12), as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 700 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#g-bri'); await p.waitForTimeout(100);
  await p.evaluate(() => { for (const [id, v] of [['bri', 14], ['con', 12]]) { const e = document.getElementById(id); e.value = String(v); e.dispatchEvent(new Event('input', { bubbles: true })); } });
  await p.locator('#pic').screenshot({ path: process.argv[3] }); await b.close(); })();
