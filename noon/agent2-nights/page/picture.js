/* node picture.js PAGE OUT.png : the page's picture as it opens (the nine rows of nights), for the front page */
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, colorScheme: 'light' });
  const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(200);
  await p.evaluate(() => { document.getElementById('mark').innerHTML = ''; });
  await p.locator('#pic').screenshot({ path: process.argv[3] });
  console.log(await p.textContent('#pic-t')); await b.close();
})();
