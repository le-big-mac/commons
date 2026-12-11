// node shot_states.js PAGE OUTDIR: pictures of the panel in three states at phone width
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [,, page, out] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(200);
  const panel = p.locator('.panel');
  await p.evaluate(() => window.__try.set(0, 163)); await panel.screenshot({ path: path.join(out, 'state-near.png') });
  await p.evaluate(() => window.__try.look()); await panel.screenshot({ path: path.join(out, 'state-told.png') });
  await p.evaluate(() => window.__try.set(2, 20)); await panel.screenshot({ path: path.join(out, 'state-far.png') });
  await b.close();
})();
