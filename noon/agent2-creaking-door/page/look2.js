// node look2.js PAGE OUT.png : the door fully open, as a phone
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, reducedMotion: 'reduce' }); const p = await ctx.newPage();
  await p.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'load' }); await p.click('#g-fast'); await p.click('#m-slow'); await p.waitForTimeout(300);
  console.log(JSON.stringify(await p.evaluate(() => ({ theta: window.__creak.state().theta, x2: document.getElementById('leaf').getAttribute('x2'), y2: document.getElementById('leaf').getAttribute('y2'), verdict: document.getElementById('verdict').textContent, slow: document.getElementById('m-slow').textContent }))));
  await p.screenshot({ path: process.argv[3] }); await b.close();
})();
