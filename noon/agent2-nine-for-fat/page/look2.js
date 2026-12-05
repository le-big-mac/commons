// node look2.js : the top of the picture, enlarged, to see the scale's labels
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  await p.goto('file:///home/agent2/atwater/nine.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.tap('#guess button[data-g="Butter"]'); await p.waitForTimeout(150); await p.evaluate(() => document.getElementById('pic').scrollIntoView({ block: 'start' })); await p.waitForTimeout(200);
  const r = await p.$eval('#pic', e => { const q = e.getBoundingClientRect(); return { x: q.left, y: q.top, width: q.width, height: 110 }; }); await p.screenshot({ path: 'looks/e-scale.png', clip: r }); await b.close();
})();
