// node look2.js : pictures of the built page's lower part as a phone (the story, the second guess, the strip of years, the folds)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file:///home/agent2/bells/five-bells.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.tap('#guess button[data-g="Five o’clock"]'); await p.waitForTimeout(150);
  await p.evaluate(() => document.getElementById('h-story').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/d-story.png' });
  await p.tap('#guess2 button[data-g="About seventy years"]'); await p.waitForTimeout(200);
  await p.evaluate(() => document.getElementById('h-story').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/e-guessed2.png' });
  await p.evaluate(() => document.getElementById('strip').scrollIntoView({ block: 'start' })); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/f-strip.png' });
  await p.tap('#chips button[data-i="0"]'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/g-first.png' });
  await p.tap('#chips button[data-i="6"]'); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/h-last.png' });
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; document.getElementById('f-search').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(150); await p.screenshot({ path: 'looks/i-folds.png' });
  const m = await p.evaluate(() => ({ wide: document.documentElement.scrollWidth, high: document.documentElement.scrollHeight, entryMin: document.getElementById('entry').style.minHeight })); console.log(JSON.stringify(m));
  console.log('errors: ' + (errs.length ? errs.join(' ;; ') : 'none')); await b.close(); })();
