// node fold-shots.js PAGE OUT-DIR : each fold, open, as a phone shows it
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage);
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(100);
  for (const id of await p.$$eval('details', x => x.map(y => y.id))) { const e = await p.$('#' + id); const bx = await e.boundingBox(); await e.screenshot({ path: path.join(process.argv[3], id + '.png') }); console.log(id, Math.round(bx.height)); }
  await b.close(); })();
