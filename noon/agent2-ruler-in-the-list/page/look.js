// node look.js : pictures of the built page as a phone: as it opens, after a guess, the tool, the chart
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/coast/ruler.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: 'looks/a-before.png' });
  const m = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = e => Math.round(document.getElementById(e).getBoundingClientRect().bottom - h); return { guess: f('guess'), locked: f('locked'), wide: document.documentElement.scrollWidth }; }); console.log('below the top of the h1: ' + JSON.stringify(m));
  await p.tap('#guess button[data-g="ESP"]'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/b-after.png' });
  await p.evaluate(() => document.getElementById('pic').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await p.screenshot({ path: 'looks/c-tool.png' });
  await p.evaluate(() => { const r = document.getElementById('r'); r.value = '10'; r.dispatchEvent(new Event('input', { bubbles: true })); }); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/d-tool-512.png' });
  await p.evaluate(() => { const r = document.getElementById('r'); r.value = '1'; r.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('.slide').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/e-tool-1.png' });
  await p.evaluate(() => document.getElementById('chart').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); const r = await p.$eval('#chart', e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }); await p.touchscreen.tap(r[0] + r[2] * 0.5, r[1] + r[3] * 0.9); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/f-chart.png' });
  console.log('errors: ' + (errs.length ? errs.join(' ;; ') : 'none')); await b.close();
})();
