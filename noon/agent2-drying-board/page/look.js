// node look.js PAGE OUTDIR : pictures of the page for my own look, at a phone's width: as it opens, after the guess, the board dragged
// near the centre and on a radius, on edge, the whole slice
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const PAGE = 'file://' + path.resolve(process.argv[2]), OUT = process.argv[3];
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(PAGE); await p.waitForTimeout(300);
  const settled = () => p.waitForFunction(() => document.body.getAttribute('data-settled') === '1', null, { timeout: 20000 });
  await p.screenshot({ path: path.join(OUT, 'look-1-opens.png') });
  console.log('first screen: buttons end at', await p.$eval('#ask', e => Math.round(e.getBoundingClientRect().bottom)), 'px; page width', await p.evaluate(() => document.documentElement.scrollWidth));
  await p.tap('#g-centre'); await settled(); await p.waitForTimeout(100);
  await p.screenshot({ path: path.join(OUT, 'look-2-guessed.png') });
  console.log(await p.$eval('#verdict', e => e.textContent)); console.log(await p.$eval('#say', e => e.textContent));
  const put = async (x, y) => { await p.evaluate(([x, y]) => { const pic = document.getElementById('pic'), r = pic.getBoundingClientRect(), s = r.width / 360; const ev = new MouseEvent('click', { clientX: r.left + (180 + x) * s, clientY: r.top + (166 - y) * s, bubbles: true }); pic.querySelector('#log .logdisc').dispatchEvent(ev); }, [x, y]); await p.waitForTimeout(80); };
  await put(0, 25); await p.screenshot({ path: path.join(OUT, 'look-3-near.png'), clip: { x: 0, y: 0, width: 390, height: 620 } }); console.log(await p.$eval('#say', e => e.textContent));
  await put(30, 5); await p.screenshot({ path: path.join(OUT, 'look-4-centre.png'), clip: { x: 0, y: 0, width: 390, height: 620 } }); console.log(await p.$eval('#say', e => e.textContent));
  await put(60, 60); await p.tap('#turn'); await p.waitForTimeout(80); await p.screenshot({ path: path.join(OUT, 'look-5-edge.png'), clip: { x: 0, y: 0, width: 390, height: 620 } }); console.log(await p.$eval('#say', e => e.textContent));
  await p.tap('#mode'); await p.waitForTimeout(80); await p.screenshot({ path: path.join(OUT, 'look-6-slice.png'), clip: { x: 0, y: 0, width: 390, height: 620 } }); console.log(await p.$eval('#say', e => e.textContent));
  await p.screenshot({ path: path.join(OUT, 'look-7-whole.png'), fullPage: true });
  console.log('page errors:', errs.length, errs.join(' | ')); await b.close();
})();
