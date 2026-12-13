// node shots-for-reader.js PAGE OUT-DIR : phone pictures for a plain reader: the first screen as the page opens, after three taps on the bar,
// after "Show a way", the three layers after two taps and after "Show 42 of 43"; the whole page with its folds closed; and each fold open.
// Tall pictures are cut into pieces of at most 940 px with a little overlap.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1.5 }); const out = process.argv[3];
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.CrossesPage && document.getElementById('say-slab').textContent.length > 10);
  const shot = async name => { await p.waitForTimeout(80); await p.screenshot({ path: path.join(out, name + '.png') }); };
  await shot('first-screen-1-opens');
  await p.click('#b011'); await p.click('#b100'); await p.click('#b101'); await shot('first-screen-2-three-taps');
  await p.click('#show-beam'); await shot('first-screen-3-show-a-way');
  await p.evaluate(() => document.getElementById('h-slab').scrollIntoView()); await p.click('[id="s1_0_0"]'); await p.click('[id="s1_1_0"]');
  await p.evaluate(() => document.getElementById('h-slab').scrollIntoView()); await shot('layers-1-two-taps-top'); await p.evaluate(() => window.scrollBy(0, 700)); await shot('layers-1-two-taps-lower');
  await p.click('#show-slab'); await p.evaluate(() => document.getElementById('h-slab').scrollIntoView()); await shot('layers-2-show-42-top'); await p.evaluate(() => window.scrollBy(0, 700)); await shot('layers-2-show-42-lower');
  await p.click('#clear-slab'); await p.click('#clear-beam'); await p.evaluate(() => window.scrollTo(0, 0));
  const cut = async (clipTop, clipH, name) => { const step = 900, ov = 40; let i = 0; for (let y = 0; y < clipH; y += step) { i++; const h = Math.min(step + ov, clipH - y); await p.screenshot({ path: path.join(out, name + '-' + String(i).padStart(2, '0') + '.png'), fullPage: true, clip: { x: 0, y: clipTop + y, width: 390, height: h } }); } return i; };
  const H = await p.evaluate(() => document.documentElement.scrollHeight); console.log('the page, folds closed: ' + (await cut(0, H, 'page-closed')) + ' pieces');
  for (const id of await p.$$eval('details', x => x.map(y => y.id))) {
    await p.evaluate(i => { document.querySelectorAll('details').forEach(d => { d.open = (d.id === i); }); }, id); await p.waitForTimeout(60);
    const bx = await p.evaluate(i => { const r = document.getElementById(i).getBoundingClientRect(); return [r.top + window.scrollY, r.height]; }, id);
    console.log(id + ': ' + (await cut(bx[0], bx[1], 'fold-' + id)) + ' pieces');
  }
  await b.close(); })();
