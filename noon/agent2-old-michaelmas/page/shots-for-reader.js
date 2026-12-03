// node shots-for-reader.js PAGE OUTDIR : pictures of the page as a phone shows it (390 by 800), for a plain reader:
// 1 as it opens; 2 scrolled one screen down; 3 after two presses of "next" and a touch on a bar; 4 to 7 each fold opened, from its heading.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  await p.goto('file://' + path.resolve(process.argv[2])); const out = process.argv[3]; await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(out, 'reader-1-as-it-opens.png') });
  await p.evaluate(() => window.scrollTo(0, 640)); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, 'reader-2-one-screen-down.png') });
  await p.evaluate(() => window.scrollTo(0, 0)); await p.click('#next'); await p.click('#next');
  const box = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  await p.touchscreen.tap(box[0] + box[2] * (8 + 13.5 * 19) / 360, box[1] + box[3] * 190 / 246); await p.waitForTimeout(150);
  await p.evaluate(() => window.scrollTo(0, 250)); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, 'reader-3-another-feast-a-bar-touched.png') });
  const n = await p.$$eval('details', es => es.length);
  for (let i = 0; i < n; i++) {
    await p.$$eval('details', (es, i) => { es.forEach((e, k) => { e.open = k === i; }); es[i].scrollIntoView(); window.scrollBy(0, -8); }, i); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(out, 'reader-' + (4 + i) + '-fold-' + (i + 1) + '.png') });
    const h = await p.$$eval('details', (es, i) => es[i].getBoundingClientRect().height, i);
    if (h > 780) { await p.evaluate(() => window.scrollBy(0, 760)); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, 'reader-' + (4 + i) + '-fold-' + (i + 1) + '-further.png') }); }
  }
  await b.close(); console.log('pictures for the reader made:', 3 + n, 'and more where a fold is long');
})();
