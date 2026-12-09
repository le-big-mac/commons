// node picture.js PAGE OUT.png : the front page's picture of this piece: the field with real bee 3's last trip, and the strip of her trips, as a phone draws them at twice their size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.evaluate(() => document.querySelector('#strip rect.hit[data-k="24"]').dispatchEvent(new MouseEvent('click', { bubbles: true }))); await p.waitForFunction(() => document.body.getAttribute('data-playing') === '0', null, { timeout: 30000 });
  const box = await p.evaluate(() => { const a = document.getElementById('field').getBoundingClientRect(), c = document.getElementById('strip').getBoundingClientRect(); return { x: 0, y: a.top + window.scrollY - 6, width: 390, height: c.bottom - a.top + 12 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
