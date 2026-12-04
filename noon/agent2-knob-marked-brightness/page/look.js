// node look.js : pictures of the built page as a phone: as it opens, after the guess, set as a studio sets it, and with Brightness far up
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/knob/knob.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: 'looks/a-before.png' });
  const m = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = e => Math.round(document.getElementById(e).getBoundingClientRect().bottom - h); return { guess: f('guess'), pic: f('pic'), bri: f('bri'), con: f('con'), locked: f('locked') }; }); console.log('below the top of the h1: ' + JSON.stringify(m));
  const set = (id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = String(v); e.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
  await p.tap('#g-bri'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/b-after.png' });
  await set('bri', 0); await set('con', 12); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/c-set.png' });
  await set('bri', 16); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/d-lifted.png' });
  await set('bri', -8); await set('con', 20); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/e-crushed.png' });
  console.log('errors:', errs.length ? errs.join(' ;; ') : 'none'); await b.close();
})();
