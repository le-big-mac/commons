// Tap the in-page link at the end of the new part, as a visitor would, and look at where it lands.
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = __dirname;
const URL = 'file:///tmp/out32/minsize/index.html';

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
  });
  const page = await ctx.newPage();
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(400);
  const out = {};

  // (a) tap the link "The question about signs, as this page told it piece by piece" in the last paragraph
  const link = page.locator('p a.tosec[href="#the-question-about-signs-as-this-page-told-it-piece-by-piece"]').last();
  await link.scrollIntoViewIfNeeded();
  await page.waitForTimeout(150);
  await link.tap();
  await page.waitForTimeout(600);
  out.afterLink = await page.evaluate(() => {
    const d = [...document.querySelectorAll('details')].find(x => (x.querySelector('summary') || {}).innerText.trim().startsWith('The question about signs, as this page told it piece by piece'));
    const wc = s => (s.trim().match(/\S+/g) || []).length;
    const b = d.getBoundingClientRect();
    return {
      open: d.open, scrollY: Math.round(scrollY), foldTopInView: Math.round(b.top), foldHeight: Math.round(b.height),
      foldWords: wc(d.innerText), docHeight: document.documentElement.scrollHeight,
      paragraphs: d.querySelectorAll(':scope > p, :scope > div > p').length,
      nestedFolds: d.querySelectorAll('details').length,
      firstWords: d.innerText.trim().slice(0, 700),
      wide: [...d.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.right > 390.5; }).map(e => e.tagName + ':' + Math.round(e.getBoundingClientRect().right)).slice(0, 10),
    };
  });
  await page.screenshot({ path: path.join(OUT, 'tap01.png') });
  const y0 = await page.evaluate(() => Math.round(scrollY));
  for (let k = 1; k <= 2; k++) {
    await page.evaluate(yy => window.scrollTo(0, yy), y0 + 760 * k);
    await page.waitForTimeout(120);
    await page.screenshot({ path: path.join(OUT, 'tap0' + (k + 1) + '.png') });
  }
  fs.writeFileSync(path.join(OUT, 'tap.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1));
  await browser.close();
})();
