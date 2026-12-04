// node look.js PAGE OUTDIR : a first look at the page as a phone: pictures as it opens, after a guess, mid slow push; the places of things
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const page = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await p.goto(page, { waitUntil: 'load' }); await p.waitForTimeout(400);
  const place = async () => p.evaluate(() => { const r = id => { const e = document.getElementById(id).getBoundingClientRect(); return [Math.round(e.top), Math.round(e.bottom)]; }; return { q: r('q'), pic: r('pic'), strip: r('strip'), say: r('say'), moves: r('moves'), grip: r('grip'), wide: document.documentElement.scrollWidth }; });
  console.log('as it opens:', JSON.stringify(await place())); await p.screenshot({ path: out + '/look-1-opens.png' });
  await p.click('#g-slow'); await p.waitForTimeout(200); console.log('after a guess:', JSON.stringify(await place())); await p.screenshot({ path: out + '/look-2-guessed.png' });
  await p.click('#m-slow'); await p.waitForTimeout(2500);
  console.log('mid slow push:', JSON.stringify(await p.evaluate(() => { const s = window.__creak.state(); return { theta: +s.theta.toFixed(1), omega: +s.omega.toFixed(1), rate: +s.rate.toFixed(0), slips: s.slips, handed: s.handed, running: s.running, ear: +window.__creak.ear().toFixed(4), say: document.getElementById('say').textContent }; })));
  await p.screenshot({ path: out + '/look-3-slow.png' });
  await p.waitForFunction(() => document.body.getAttribute('data-settled') === 'slow', null, { timeout: 15000 });
  await p.click('#m-fast'); await p.waitForTimeout(400);
  console.log('mid fast push:', JSON.stringify(await p.evaluate(() => { const s = window.__creak.state(); return { theta: +s.theta.toFixed(1), omega: +s.omega.toFixed(1), rate: +s.rate.toFixed(0), say: document.getElementById('say').textContent, ear: +window.__creak.ear().toFixed(4) }; })));
  await p.waitForFunction(() => document.body.getAttribute('data-settled') === 'fast', null, { timeout: 15000 });
  console.log('errors:', errs.length ? errs.join(' ;; ') : 'none'); await b.close();
})();
