// node shots-for-reader.js PAGE OUTDIR : the page as a phone shows it, in ten pictures for a plain reader (who cannot hear it)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const url = 'file://' + path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  const shot = async name => { await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name); };
  const settled = kind => p.waitForFunction(k => document.body.getAttribute('data-settled') === k, kind, { timeout: 20000 });
  const grip = v => p.evaluate(v => { const g = document.getElementById('grip'); g.value = String(v); g.dispatchEvent(new Event('input', { bubbles: true })); }, v);
  await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(400); await shot('r01-as-it-opens');
  await p.click('#g-slow'); await p.waitForTimeout(200); await shot('r02-after-tapping-slowly');
  await p.click('#m-slow'); await p.waitForTimeout(3000); await shot('r03-half-way-through-open-it-slowly'); await settled('slow');
  await p.click('#m-fast'); await p.waitForTimeout(400); await shot('r04-half-way-through-close-it-quickly'); await settled('fast');
  await grip(0); await p.click('#m-slow'); await p.waitForTimeout(3000); await shot('r05-slider-at-oil-open-it-slowly'); await settled('slow');
  await grip(200); await p.click('#m-slow'); await p.waitForTimeout(3000); await shot('r06-slider-at-rust-close-it-slowly'); await settled('slow');
  await p.evaluate(() => document.querySelector('ol.points').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200); await shot('r07-the-four-points-1');
  await p.evaluate(() => window.scrollBy(0, 720)); await p.waitForTimeout(200); await shot('r08-the-four-points-2');
  await p.evaluate(() => { document.getElementById('f-real').open = true; document.getElementById('f-real').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(800); await shot('r09-fold-a-real-creak');
  await p.evaluate(() => { document.getElementById('f-rec').open = true; document.getElementById('f-rec').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r10-fold-what-forty-recordings-say-1');
  await p.evaluate(() => window.scrollBy(0, 740)); await p.waitForTimeout(200); await shot('r11-fold-what-forty-recordings-say-2');
  await p.evaluate(() => { document.getElementById('f-num').open = true; document.getElementById('f-num').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(300); await shot('r12-fold-the-three-numbers');
  await b.close();
})();
