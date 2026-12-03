// node picture3.js IN.svg OUT.png : the picture as a PNG at twice its size
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 600, height: 400 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.screenshot({ path: process.argv[3] }); await b.close(); })();
