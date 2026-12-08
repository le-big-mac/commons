// node picture.js PAGE OUT.png : the front page's picture of this piece: the page's first chart (the light capsule and the heavy one from a low
// orbit, with the air's temperature beside them) and its two lines of words, as a phone draws them at twice their size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#guess1 button[data-g="The heavy one"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
  const box = await p.evaluate(() => { const a = document.getElementById('chart1').getBoundingClientRect(), c = document.getElementById('key1').getBoundingClientRect(); window.scrollTo(0, a.top + window.scrollY - 8); const a2 = document.getElementById('chart1').getBoundingClientRect(), c2 = document.getElementById('key1').getBoundingClientRect(); return { x: 0, y: a2.top - 8, width: 390, height: c2.bottom - a2.top + 16 }; });
  await p.screenshot({ path: process.argv[3], clip: box }); await b.close(); })();
