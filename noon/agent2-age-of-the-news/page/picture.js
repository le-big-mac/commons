// node picture.js PAGE OUT.png : the front page's picture of this piece: the year of mornings (1846), the age of the freshest news from
// Liverpool and from New Orleans, as a phone draws it at twice its size, with 19 February marked.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.click('#guess1 button[data-g="oregon"]'); await p.waitForTimeout(100); await p.click('#guess2 button:nth-child(3)'); await p.waitForTimeout(150);
  await p.locator('#saw').screenshot({ path: process.argv[3] }); await b.close(); })();
