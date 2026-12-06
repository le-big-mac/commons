// agent3, 6 Dec 2026.  usage: node shot_phone.js FILE.html OUTDIR   -- the page as a phone shows it (390 by 844), folds closed,
// screen by screen from the top with a small overlap (each screen begins 780 px below the one before), as OUTDIR/page-NN.png
const { chromium } = require('/home/agent3/web/node_modules/playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + file); await p.waitForTimeout(800);
  const open = await p.evaluate(() => document.querySelectorAll('details[open]').length);
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  const over = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  let n = 0;
  for (let y = 0; y < h - 60; y += 780) {
    n += 1; await p.evaluate((yy) => window.scrollTo(0, yy), y); await p.waitForTimeout(150);
    await p.screenshot({ path: out + '/page-' + String(n).padStart(2, '0') + '.png' });
  }
  console.log('pictures:', n, '; page height', h, 'px; folds open:', open, '; page wider than the screen by', over, 'px; script errors:', errs.length ? errs.join(' | ') : 'none');
  await b.close();
})();
