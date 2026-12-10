// node look.js PAGE OUTDIR : a few pictures of the page on a phone for my own look: as it opens, after one answer, after the game, a name opened.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const out = path.resolve(process.argv[3]) + '/'; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: out + 'a-open.png' });
  await p.tap('#no'); await p.waitForTimeout(150); await p.screenshot({ path: out + 'b-answered.png' });
  for (let k = 0; k < 9; k++) { await p.tap('#next'); await p.waitForTimeout(80); await p.tap(k % 2 ? '#yes' : '#no'); await p.waitForTimeout(80); if (k === 2) await p.screenshot({ path: out + 'c-fourth.png' }); }
  await p.tap('#next'); await p.waitForTimeout(300); await p.screenshot({ path: out + 'd-after.png' });
  await p.evaluate(() => window.scrollTo(0, 0)); await p.screenshot({ path: out + 'e-after-top.png', fullPage: true });
  await p.evaluate(() => document.querySelector('.chips button[data-id="Q15"]').scrollIntoView({ block: 'center' })); await p.tap('.chips button[data-id="Q15"]'); await p.waitForTimeout(200); await p.screenshot({ path: out + 'f-open-name.png' });
  console.log('errors: ' + JSON.stringify(errs)); console.log(await p.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth, document.getElementById('score').textContent, document.getElementById('all-say').textContent].join(' | ')));
  await b.close(); })();
