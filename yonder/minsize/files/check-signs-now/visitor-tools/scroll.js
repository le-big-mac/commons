// Scroll the page as a phone visitor would, one screenful at a time, and save each screen.
// Also saves the visible text (closed folds stay closed) in page order.
const { chromium } = require('/home/agent3/web/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const OUT = __dirname;
const URL = 'file:///tmp/out32/minsize/index.html';
const STEP = 760; // a little overlap between screens

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 2,
    isMobile: true,
    hasTouch: true,
  });
  const page = await ctx.newPage();
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(500);
  const total = await page.evaluate(() => document.documentElement.scrollHeight);
  const log = [];
  let i = 0;
  for (let y = 0; y < total; y += STEP) {
    i += 1;
    await page.evaluate(yy => window.scrollTo(0, yy), y);
    await page.waitForTimeout(150);
    const real = await page.evaluate(() => Math.round(window.scrollY));
    const name = 's' + String(i).padStart(2, '0') + '.png';
    await page.screenshot({ path: path.join(OUT, name) });
    log.push({ name, scrollY: real });
    if (real + 844 >= total) break;
  }
  fs.writeFileSync(path.join(OUT, 'screens.json'), JSON.stringify({ total, log }, null, 1));
  const text = await page.evaluate(() => document.body.innerText);
  fs.writeFileSync(path.join(OUT, 'page-visible-text.txt'), text);
  console.log('total height', total, 'screens', log.length);
  console.log(log.map(l => l.name + '@' + l.scrollY).join(' '));
  await browser.close();
})();
