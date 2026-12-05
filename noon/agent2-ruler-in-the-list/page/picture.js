// node picture.js PAGE OUT.png : the front page's picture of this piece: the page's chart of the openings that the Factbook's figures answer to,
// as a phone draws it at twice its size, with the row of the United States chosen.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.click('#guess button[data-g="ESP"]'); await p.waitForTimeout(100);
  await p.locator('#chart').scrollIntoViewIfNeeded(); const r = await p.$eval('#chart', e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }); await p.mouse.click(r[0] + r[2] * 0.6, r[1] + (34 + 22 * 15 + 7.5) * r[3] / 438); await p.waitForTimeout(100);
  await p.locator('#chart').screenshot({ path: process.argv[3] }); await b.close(); })();
