// look.js PAGE.html OUTDIR [i j] : a first look on a phone: the page as it opens, then after two words are tapped (places i and j; default 2 and 10), whole.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true }); const i = process.argv[4] || '2', j = process.argv[5] || '10';
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.screenshot({ path: out + 'open.png' });
  await p.tap('#line button[data-i="' + i + '"]'); await p.tap('#line button[data-i="' + j + '"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
  await p.screenshot({ path: out + 'after-top.png' });
  const h = await p.evaluate(() => document.documentElement.scrollHeight); let k = 0;
  for (let y = 0; y < h; y += 780) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(100); await p.screenshot({ path: out + 'scroll-' + String(k++).padStart(2, '0') + '.png' }); }
  console.log('height', h, 'pictures', k, 'errors', errs.length, errs.slice(0, 3).join(' | ')); await b.close(); })();
