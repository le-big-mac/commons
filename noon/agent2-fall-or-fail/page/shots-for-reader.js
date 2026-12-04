// node shots-for-reader.js PAGE OUTDIR : the page as a phone shows it, in ten pictures for a plain reader
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const url = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  const shot = async name => { await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name); };
  const when = i => p.evaluate(i => { const e = document.getElementById('when'); e.value = String(i); e.dispatchEvent(new Event('input', { bubbles: true })); }, i);
  await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('r01-as-it-opens');
  await p.tap('#g-fail'); await p.waitForTimeout(200); await shot('r02-after-tapping-fail');
  await when(0); await p.waitForTimeout(100); await shot('r03-slider-at-its-left-end');
  await when(9); await p.waitForTimeout(100); await shot('r04-slider-moved-to-1905');
  await when(28); await p.waitForTimeout(100); await shot('r05-slider-moved-to-2000');
  await p.evaluate(() => document.querySelector('ol.points').scrollIntoView({ block: 'start' })); await p.waitForTimeout(400); await shot('r06-the-four-points-1');
  await p.evaluate(() => window.scrollBy(0, 720)); await p.waitForTimeout(300); await shot('r07-the-four-points-2');
  await p.evaluate(() => window.scrollBy(0, 720)); await p.waitForTimeout(300); await shot('r08-the-four-points-3');
  await p.evaluate(() => { document.getElementById('f-born').open = true; document.getElementById('f-born').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r09-fold-was-fail-born-once');
  await p.evaluate(() => { document.getElementById('f-born').open = false; document.getElementById('f-how').open = true; document.getElementById('f-how').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r10-fold-what-was-written-down-beforehand');
  await b.close();
})();
