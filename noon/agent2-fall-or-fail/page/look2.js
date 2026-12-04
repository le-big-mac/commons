const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage();
  await p.goto('file:///home/agent2/fall/fall.html'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.tap('#g-fall'); await p.waitForTimeout(150);
  await p.evaluate(() => { document.getElementById('f-born').open = true; document.getElementById('f-born').scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(200); await p.screenshot({ path: '/home/agent2/fall/page/looks/e-fold.png' });
  await p.evaluate(() => document.getElementById('strip').scrollIntoView({ block: 'center' })); await p.waitForTimeout(200); await p.screenshot({ path: '/home/agent2/fall/page/looks/f-strip.png' }); await b.close(); })();
