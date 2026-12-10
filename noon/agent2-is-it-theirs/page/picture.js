// node picture.js PAGE OUT.png : the front page's picture of this piece: the page as it opens, the first of the ten with its two buttons,
// as a phone draws them at twice their size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const box = await p.evaluate(() => { const a = document.querySelector('.card').getBoundingClientRect(), h = document.querySelector('h1').getBoundingClientRect(); return { x: 0, y: Math.max(0, h.top + window.scrollY - 8), width: 390, height: a.bottom - h.top + 16 }; });
  if (!(box.height > 100 && box.height < 700)) throw new Error('the picture\'s box is not as expected: ' + JSON.stringify(box));
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
