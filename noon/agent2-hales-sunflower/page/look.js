// node look.js PAGE OUT.png [full] : the page as a phone opens it (390 by 844; the first screen), or the whole page
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10);
  const m = await p.evaluate(() => { const r = id => { const e = document.getElementById(id).getBoundingClientRect(); return [Math.round(e.top), Math.round(e.bottom)]; }; return { lead: r('lead'), plate: r('plate'), presets: r('presets'), say: r('say'), bars: r('bars'), fields: r('fields'), wide: document.documentElement.scrollWidth }; });
  console.log(JSON.stringify(m), 'errors:', errs.length ? errs.join(' ;; ') : 'none');
  await p.screenshot({ path: process.argv[3], fullPage: process.argv[4] === 'full' }); await b.close(); })();
