// node picture.js PAGE OUT.png : the front page's picture of this study: the page's own picture as it opens (Samoa's stars over the sky's), as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 700 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(200);
  await p.locator('#pic').screenshot({ path: process.argv[3] }); await b.close(); })();
