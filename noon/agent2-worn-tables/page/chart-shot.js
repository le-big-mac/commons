// chart-shot.js PAGE OUT.png [WIDTH] [dark] : the chart in its fold, for my own look
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const w = Number(process.argv[4] || 390);
  const c = await b.newContext({ viewport: { width: w, height: 800 }, colorScheme: process.argv[5] === 'dark' ? 'dark' : 'light' }); const p = await c.newPage(); await p.goto('file://' + path.resolve(process.argv[2]));
  await p.evaluate(() => { document.querySelectorAll('details').forEach(d => { d.open = true; }); }); await p.waitForTimeout(200);
  const el = await p.$('#chart'); await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: process.argv[3] }); await b.close(); })();
