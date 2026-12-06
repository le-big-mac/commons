// node picture.js PAGE OUT.png : the front page's picture of this piece: the table's ninety-seven rows as dots over their times (blue: the book
// has a meal of exactly that time; orange: meals of other times; hollow: no timed meal), as a phone draws it at twice its size, with the first row marked.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.click('#guess1 button[data-g="One"]'); await p.waitForTimeout(150);
  await p.locator('#dots').screenshot({ path: process.argv[3] }); await b.close(); })();
