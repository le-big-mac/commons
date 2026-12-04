// node picture.js PAGE OUT.png : the front page's picture of this piece: the page's own picture after the guess, at 1865 to 1869, as a phone
// draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 700 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#g-fall'); await p.waitForTimeout(100);
  await p.locator('#pic').screenshot({ path: process.argv[3] }); await b.close(); })();
