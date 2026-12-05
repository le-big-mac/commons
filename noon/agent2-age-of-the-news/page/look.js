// look.js PAGE.html OUTDIR -- phone-sized pictures of the page for my own eye: the first screen; after the first guess; after the second guess (whole page).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const page0 = process.argv[2], out = process.argv[3]; const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(page0)); await p.waitForSelector('body[data-settled="1"]');
  await p.screenshot({ path: out + '/1-first.png' });
  const h1 = await p.evaluate(() => document.getElementById('locked').getBoundingClientRect().bottom); console.log('first screen: the locked note ends at ' + Math.round(h1) + ' px');
  await p.click('#guess1 button[data-g="hongkong"]'); await p.waitForTimeout(200); await p.screenshot({ path: out + '/2-after-guess1.png', fullPage: true });
  await p.click('#guess2 button[data-g="About two weeks"]'); await p.waitForTimeout(200); await p.screenshot({ path: out + '/3-after-guess2.png', fullPage: true });
  const hh = await p.evaluate(() => document.documentElement.scrollHeight); console.log('whole page: ' + hh + ' px; errors: ' + (errs.length ? errs.join(' | ') : 'none'));
  await b.close();
})();
