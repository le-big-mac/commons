// node look.js : pictures of the built page as a phone, and the bell's sound made off line and its strokes counted
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/bells/five-bells.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.screenshot({ path: 'looks/a-before.png' });
  const m = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = e => Math.round(document.getElementById(e).getBoundingClientRect().bottom - h); return { guess: f('guess'), locked: f('locked'), wide: document.documentElement.scrollWidth }; }); console.log('below the top of the h1: ' + JSON.stringify(m));
  await p.tap('#play-q'); await p.waitForTimeout(200); console.log('asked to strike:', await p.evaluate(() => document.body.getAttribute('data-struck')));
  for (const n of [1, 5, 8]) { const r = await p.evaluate(n => window.BELLS_RENDER(n), n); const peak = Math.max(...r); const on = []; for (let i = 1; i < r.length; i++) if (r[i] > 0.25 * peak && r[i] > 1.8 * r[i - 1] ) on.push((i * 0.02).toFixed(2)); console.log(n + ' bells rendered: ' + r.length + ' windows, peak ' + peak.toFixed(3) + ', sudden rises at ' + on.join(' ')); }
  await p.tap('#guess button[data-g="Five o’clock"]'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/b-after.png' });
  await p.evaluate(() => { const r = document.getElementById('t'); r.value = '37'; r.dispatchEvent(new Event('input', { bubbles: true })); }); await p.waitForTimeout(100); await p.screenshot({ path: 'looks/c-dog.png' });
  console.log('errors: ' + (errs.length ? errs.join(' ;; ') : 'none')); await b.close(); })();
