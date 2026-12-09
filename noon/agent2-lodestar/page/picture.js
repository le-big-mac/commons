// node picture.js PAGE OUT.png : the front page's picture of this piece: the page as it opens, the sentence for the Guards in the north under
// the sky of 1574 and under it the pole, the Pole Star on its round, the Guard and the rule's dashed line, as a phone draws them at twice their size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const box = await p.evaluate(() => { const a = document.getElementById('dial').getBoundingClientRect(), c = document.getElementById('pos-say').getBoundingClientRect(); return { x: 0, y: c.top + window.scrollY - 2, width: 390, height: a.bottom - c.top + 8 }; });
  await p.screenshot({ path: process.argv[3], clip: box, fullPage: true }); await b.close(); })();
