// node picture.js PAGE OUT.png : the front page's picture of this piece: the issues of 1935 as bars by the day they came out, counted from the
// first day of the month on the cover (blue: before it; orange: on or after it), with the middle issue marked, as a phone draws it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.click('#guess1 button[data-g="On about the first of its month"]'); await p.waitForTimeout(150);
  await p.locator('#bars').screenshot({ path: process.argv[3] }); await b.close(); })();
