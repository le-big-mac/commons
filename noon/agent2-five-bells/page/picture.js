// node picture.js PAGE OUT.png : the front page's picture of this piece: the ship's day with the time at half past six in the evening, the
// British way, as a phone draws it at twice its size (one bell where the plain count would have five).
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#guess button[data-g="Half past two"]'); await p.waitForTimeout(100);
  await p.evaluate(() => { const r = document.getElementById('t'); r.value = '37'; r.dispatchEvent(new Event('input', { bubbles: true })); document.getElementById('say-now').style.display = 'none'; }); await p.waitForTimeout(100);
  await p.locator('#tool').screenshot({ path: process.argv[3] }); await b.close(); })();
