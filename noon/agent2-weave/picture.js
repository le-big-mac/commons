/* node picture.js PAGE OUT.png : the cloth of the page's first pattern after "Press it down", for the front page */
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2]));
  await p.click('#press');
  await p.locator('#cloth').screenshot({ path: process.argv[3] });
  console.log(await p.textContent('#say')); await b.close();
})();
