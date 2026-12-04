// node shots-for-reader.js PAGE OUTDIR : the page as a phone shows it, in ten pictures for a plain reader
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const url = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  const shot = async name => { await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name); };
  const set = (id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = String(v); e.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
  await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await shot('r01-as-it-opens');
  await p.tap('#g-bri'); await p.waitForTimeout(200); await shot('r02-after-tapping-brightness');
  await set('bri', 0); await p.waitForTimeout(100); await shot('r03-brightness-turned-down-to-0');
  await set('con', 12); await p.waitForTimeout(100); await shot('r04-contrast-turned-up-to-12');
  await set('bri', 16); await p.waitForTimeout(100); await shot('r05-brightness-turned-up-to-16');
  await set('bri', -10); await set('con', 20); await p.waitForTimeout(100); await shot('r06-brightness-at-minus-10-contrast-at-20');
  await set('bri', 0); await set('con', 12); await p.evaluate(() => document.querySelector('p.small').scrollIntoView({ block: 'start' })); await p.waitForTimeout(400); await shot('r07-under-the-knobs-and-the-points-1');
  await p.evaluate(() => window.scrollBy(0, 720)); await p.waitForTimeout(300); await shot('r08-the-points-2');
  await p.evaluate(() => window.scrollBy(0, 720)); await p.waitForTimeout(300); await shot('r09-the-points-3');
  await p.evaluate(() => { document.getElementById('f-joke').open = true; document.getElementById('f-not').open = true; document.getElementById('f-joke').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r10-the-two-folds-opened');
  await b.close();
})();
