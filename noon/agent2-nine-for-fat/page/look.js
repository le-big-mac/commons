// node look.js : pictures of the built page as a phone: as it opens, after a guess, the picture with a row chosen, the points
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/atwater/nine.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: 'looks/a-before.png' });
  const m = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = e => Math.round(document.getElementById(e).getBoundingClientRect().bottom - h); return { guess: f('guess'), food: f('food'), locked: f('locked'), wide: document.documentElement.scrollWidth }; }); console.log('below the top of the h1: ' + JSON.stringify(m));
  await p.tap('#guess button[data-g="Butter"]'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/b-after.png' });
  await p.selectOption('#food', 'Spinach'); await p.waitForTimeout(100);
  await p.evaluate(() => document.getElementById('pic').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200);
  const r = await p.$eval('#pic', e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }); await p.touchscreen.tap(r[0] + r[2] * 0.5, r[1] + r[3] * 0.93); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/c-picture.png' });
  await p.evaluate(() => document.querySelector('ol.points').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: 'looks/d-points.png' });
  console.log('errors:', errs.length ? errs.join(' ;; ') : 'none'); await b.close();
})();
