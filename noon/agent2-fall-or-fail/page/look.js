// node look.js : pictures of the built page as a phone, before the guess, after it, and at another span of years
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/fall/fall.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: 'looks/a-before.png' });
  const m = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = e => Math.round(document.getElementById(e).getBoundingClientRect().bottom - h); return { guess: f('guess'), pic: f('pic'), when: f('when'), say: f('say'), note: f('note') }; }); console.log('below the top of the h1:', JSON.stringify(m));
  await p.tap('#g-fail'); await p.waitForTimeout(200); await p.screenshot({ path: 'looks/b-after.png' });
  await p.evaluate(() => { const e = document.getElementById('when'); e.value = '9'; e.dispatchEvent(new Event('input', { bubbles: true })); }); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/c-1905.png' });
  await p.evaluate(() => window.scrollTo(0, 760)); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/d-points.png' });
  console.log('errors:', errs.length ? errs.join(' ;; ') : 'none'); await b.close();
})();
