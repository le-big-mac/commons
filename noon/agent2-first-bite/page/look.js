// look.js : open the draft page on a phone-sized screen, take pictures, try a few taps, print what the page says.
// usage: node look.js PAGE.html OUT-PREFIX
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = path.resolve(process.argv[2]), out = process.argv[3];
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await p.goto('file://' + file, { waitUntil: 'load' });
  await p.waitForTimeout(400);
  console.log('wider than the phone by', await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth));
  const y = await p.evaluate(() => { const r = document.getElementById('showwin').getBoundingClientRect(); return Math.round(r.bottom); });
  console.log('the buttons under the bar end at', y, 'px (first screen budget 612)');
  await p.screenshot({ path: out + '-1.png' });
  const say = () => p.evaluate(() => document.getElementById('say').textContent);
  console.log('SAY:', await say());
  // bite at row 4, column 7 of the 4 by 7 bar (the last square)
  await p.tap('#bar .sq[data-i="3"][data-j="6"]');
  await p.waitForTimeout(1000);
  console.log('SAY:', await say());
  await p.tap('#showwin');
  await p.waitForTimeout(200);
  console.log('SAY:', await say());
  await p.screenshot({ path: out + '-2.png' });
  await p.tap('#sizes button[data-a="8"]');
  await p.waitForTimeout(300);
  await p.tap('#showwin');
  console.log('SAY:', await say());
  await p.screenshot({ path: out + '-3.png' });
  // the picture of the rows
  await p.evaluate(() => document.getElementById('h-lanes').scrollIntoView());
  await p.waitForTimeout(200);
  console.log('SHARES:', await p.evaluate(() => document.getElementById('shares').textContent));
  await p.screenshot({ path: out + '-4.png' });
  await p.tap('#rowsel button[data-a="6"]');
  await p.waitForTimeout(200);
  console.log('SHARES:', await p.evaluate(() => document.getElementById('shares').textContent));
  const mb = await p.$$('#multibtns button');
  console.log('buttons for bars with more than one:', mb.length);
  if (mb.length) { await mb[mb.length - 1].tap(); await p.waitForTimeout(200); }
  console.log('READOUT:', await p.evaluate(() => document.getElementById('readout').textContent));
  console.log('WINDOW:', await p.evaluate(() => document.getElementById('window').textContent));
  await p.evaluate(() => document.getElementById('h-lanes').scrollIntoView());
  await p.screenshot({ path: out + '-5.png' });
  await p.tap('#rowsel button[data-a="10"]');
  await p.waitForTimeout(200);
  await p.evaluate(() => window.ChompPage.select(42));
  console.log('READOUT:', await p.evaluate(() => document.getElementById('readout').textContent));
  await p.evaluate(() => document.getElementById('h-lanes').scrollIntoView());
  await p.screenshot({ path: out + '-6.png' });
  console.log('page errors:', errs.length ? errs.join(' ;; ') : 'none');
  await b.close();
})();
