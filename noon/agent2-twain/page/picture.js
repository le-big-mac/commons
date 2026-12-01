/* node picture.js PAGE OUT.png : the chart of the fold "Did the river get shorter?" (Twain's line against the surveyed river), for the front page */
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, colorScheme: 'light' });
  const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(200);
  await p.evaluate(() => { document.getElementById('fold-real').open = true; document.getElementById('river').scrollIntoView(); });
  await p.locator('#river').screenshot({ path: process.argv[3] });
  console.log(await p.textContent('#river-t')); await b.close();
})();
