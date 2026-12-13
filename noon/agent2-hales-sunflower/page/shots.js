// node shots.js PAGE OUT-PREFIX : the whole page as a phone shows it, folds closed (PREFIX-closed.png) and every fold open (PREFIX-open.png)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10);
  await p.screenshot({ path: process.argv[3] + '-closed.png', fullPage: true });
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(100);
  const h = await p.evaluate(() => document.documentElement.scrollHeight); console.log('height with every fold open: ' + h + ' px');
  await p.screenshot({ path: process.argv[3] + '-open.png', fullPage: true }); await b.close(); })();
