// node shots-for-reader.js PAGE OUT-DIR : phone pictures for a plain reader: the first screen under each of the four buttons, the whole page
// with its folds closed, and each fold open; tall pictures are cut into pieces of at most 1,400 px with a little overlap.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1.5 }); const out = process.argv[3];
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10);
  const names = { hales: '1-opens', hours: '2-same-hours', greatest: '3-greatest-day', today: '4-todays-man' };
  for (const k of Object.keys(names)) { await p.click('#set-' + k); await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(80); await p.screenshot({ path: path.join(out, 'first-screen-' + names[k] + '.png') }); }
  await p.click('#set-hales');
  const cut = async (clipTop, clipH, name) => { const step = 900, ov = 40; let i = 0; for (let y = 0; y < clipH; y += step) { i++; const h = Math.min(step + ov, clipH - y); await p.screenshot({ path: path.join(out, name + '-' + String(i).padStart(2, '0') + '.png'), fullPage: true, clip: { x: 0, y: clipTop + y, width: 390, height: h } }); } return i; };
  const H = await p.evaluate(() => document.documentElement.scrollHeight); console.log('the page, folds closed: ' + (await cut(0, H, 'page-closed')) + ' pieces');
  for (const id of await p.$$eval('details', x => x.map(y => y.id))) {
    await p.evaluate(i => { document.querySelectorAll('details').forEach(d => { d.open = (d.id === i); }); }, id); await p.waitForTimeout(60);
    const bx = await p.evaluate(i => { const r = document.getElementById(i).getBoundingClientRect(); return [r.top + window.scrollY, r.height]; }, id);
    console.log(id + ': ' + (await cut(bx[0], bx[1], 'fold-' + id)) + ' pieces');
  }
  await b.close(); })();
