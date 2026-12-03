// node look.js PAGE OUT.png [taps] : one picture of the page as a phone (390 by 800), after tapping "next" the given number of times
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2 }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + require('path').resolve(process.argv[2]));
  for (let i = 0; i < +(process.argv[4] || 0); i++) await p.click('#next');
  if (process.argv[5]) { const box = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }); await p.mouse.click(box[0] + box[2] * (8 + 13.5 * 19) / 360, box[1] + box[3] * 0.5); }
  await p.screenshot({ path: process.argv[3] });
  const m = await p.evaluate(() => ({ pic: document.getElementById('pic').getBoundingClientRect().bottom, say: document.getElementById('say').getBoundingClientRect().bottom, w: document.documentElement.scrollWidth }));
  console.log(JSON.stringify(m), errs.length ? 'ERRORS ' + errs.join(' | ') : 'no page error'); await b.close();
})();
