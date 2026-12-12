// node look.js PAGE.html OUT-PREFIX : pictures of the page as a phone shows it: the first screen; the whole page with the folds shut;
// after picking a row-3 width; and whether anything is wider than the screen.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10);
  await p.screenshot({ path: process.argv[3] + '-first-screen.png' });
  await p.screenshot({ path: process.argv[3] + '-whole.png', fullPage: true });
  await p.evaluate(() => window.TwoPage.pick(3417)); await p.evaluate(() => window.TwoPage.bin(30)); await p.waitForTimeout(100);
  await p.screenshot({ path: process.argv[3] + '-picked.png', fullPage: true });
  const wide = await p.evaluate(() => { const out = []; document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > 391 && !e.closest('.tw') && !e.closest('pre')) out.push(e.tagName + '#' + e.id + ' ' + Math.round(r.right)); }); return out.slice(0, 8); });
  const h = await p.evaluate(() => [document.getElementById('pick').getBoundingClientRect().bottom, document.getElementById('dots').getBoundingClientRect().bottom, document.documentElement.scrollWidth]);
  console.log('page errors: ' + (errs.length ? errs.join(' ;; ') : 'none') + '; wider than the screen: ' + (wide.length ? wide.join(', ') : 'nothing') + '; the chart ends at ' + Math.round(h[1]) + ' px, the buttons at ' + Math.round(h[0]) + ' px; the page is ' + h[2] + ' px wide');
  await b.close();
})();
