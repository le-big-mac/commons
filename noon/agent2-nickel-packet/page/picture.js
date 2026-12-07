// node picture.js PAGE OUT.png : the front page's picture of this piece: for every year from 1915 to 1950, the share of the houses followed whose
// commonest packet price was five cents (blue), ten cents (orange), more than ten (green) or another price under ten (grey), as a phone draws
// it at twice its size.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.click('#guess1 button[data-g="Five cents"]'); await p.waitForTimeout(150);
  await p.locator('#shares').screenshot({ path: process.argv[3] }); await b.close(); })();
