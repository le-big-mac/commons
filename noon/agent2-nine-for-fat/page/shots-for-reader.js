// node shots-for-reader.js PAGE OUTDIR : the page as a phone shows it, in eleven pictures for a plain reader
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const url = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  const shot = async name => { await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name); };
  const top = async sel => { await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'start' }), sel); await p.waitForTimeout(300); };
  await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('r01-as-it-opens');
  await p.tap('#guess button[data-g="Butter"]'); await p.waitForTimeout(200); await shot('r02-after-tapping-butter');
  await p.selectOption('#food', 'Spinach'); await p.waitForTimeout(100); await shot('r03-spinach-chosen-in-the-list');
  await p.selectOption('#food', 'Cod'); await p.waitForTimeout(100); await shot('r04-cod-chosen-in-the-list');
  await top('ol.points'); await shot('r05-the-points-1');
  await p.evaluate(() => window.scrollBy(0, 700)); await p.waitForTimeout(300); await shot('r06-the-points-2');
  await top('#ways'); await shot('r07-the-three-buttons-and-the-picture-as-it-opens');
  const r = await p.$eval('#pic', e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }); await p.touchscreen.tap(r[0] + r[2] * 0.5, r[1] + r[3] * 0.925); await p.waitForTimeout(200); await shot('r08-after-tapping-the-row-vegetables');
  await p.tap('#ways button[data-w="0"]'); await p.waitForTimeout(200); await shot('r09-after-tapping-the-button-fibre-left-out');
  await p.tap('#ways button[data-w="2"]'); await p.waitForTimeout(200); await top('#say-row'); await shot('r10-after-tapping-fibre-at-2-and-what-stands-under-the-picture');
  await p.evaluate(() => { document.getElementById('f-count').open = true; document.getElementById('f-not').open = true; document.getElementById('f-count').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r11-the-two-folds-opened');
  await b.close();
})();
