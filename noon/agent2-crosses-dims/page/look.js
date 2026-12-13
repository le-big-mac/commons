// node look.js PAGE OUT.png [full|beam|slab] : the page as a phone opens it (390 by 844; the first screen), or the whole page, or after taps
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.CrossesPage && document.getElementById('say-slab').textContent.length > 10);
  const mode = process.argv[4] || '';
  if (mode === 'beam') { await p.click('#b011'); await p.click('#b100'); await p.click('#b101'); }
  if (mode === 'slab') { await p.click('#show-slab'); await p.evaluate(() => document.getElementById('h-slab').scrollIntoView()); }
  const m = await p.evaluate(() => { const r = id => { const e = document.getElementById(id).getBoundingClientRect(); return [Math.round(e.top), Math.round(e.bottom)]; };
    return { lead: r('lead'), beam: r('board-beam'), sayBeam: r('say-beam'), slab: r('board-slab'), wide: document.documentElement.scrollWidth, inner: window.innerWidth, sayB: document.getElementById('say-beam').textContent, sayS: document.getElementById('say-slab').textContent }; });
  console.log(JSON.stringify(m), 'errors:', errs.length ? errs.join(' ;; ') : 'none');
  await p.screenshot({ path: process.argv[3], fullPage: mode === 'full' }); await b.close(); })();
