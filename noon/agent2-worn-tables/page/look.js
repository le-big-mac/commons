// look.js PAGE OUT.png [WIDTH] [HEIGHT] : a picture of the page's first screen, for my own look
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const w = Number(process.argv[4] || 390), h = Number(process.argv[5] || 660);
  const p = await b.newPage({ viewport: { width: w, height: h } }); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(300);
  const r = await p.evaluate(() => ['h1', '#lead', '#pick', '#pic', '#cap', '.rail', '#say', '#say2'].map(s => { const e = document.querySelector(s).getBoundingClientRect(); return s + ' ' + Math.round(e.top) + '-' + Math.round(e.bottom); }).join('; '));
  console.log(r); await p.screenshot({ path: process.argv[3] }); await b.close(); })();
