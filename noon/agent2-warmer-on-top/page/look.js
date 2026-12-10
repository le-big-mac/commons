// look.js PAGE.html OUTDIR : a first look on a phone: the page as it opens, after a guess, a square tapped, another mountain; then every screen.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.screenshot({ path: out + 'open.png' });
  const first = await p.evaluate(() => document.getElementById('guess-say').getBoundingClientRect().bottom);
  await p.tap('#guesses button[data-v="6"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
  const h = await p.evaluate(() => document.documentElement.scrollHeight); let k = 0;
  for (let y = 0; y < Math.min(h, 3200); y += 780) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(100); await p.screenshot({ path: out + 'scroll-' + String(k++).padStart(2, '0') + '.png' }); }
  await p.tap('#pairs button[data-pair="B"]'); await p.evaluate(() => document.getElementById('pairs').scrollIntoView()); await p.waitForTimeout(100); await p.screenshot({ path: out + 'brocken.png' });
  const w = await p.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
  console.log('height', h, 'pictures', k, 'first screen ends at', Math.round(first), 'width', w.join(' '), 'errors', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
