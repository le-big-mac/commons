/* node picture.js PAGE OUT.png : the page's upper picture as it opens (five years from 1999: a level line where the record falls), for the front page */
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(200);
  await p.locator('#pic').screenshot({ path: process.argv[3] });
  console.log(await p.textContent('#say')); await b.close();
})();
