// node shots_lives.js PAGE.html OUTDIR: phone-screen pictures (390 by 844) of three states of the page, for a reader who cannot press its buttons.
// start-NN: as it opens. told-NN: after a guess of 60, with the second try at a person of 30 and thirty years, the third at a buyer of 10 and six in the hundred.
// other-NN: the second try at Halley's case of a man of 40 and seven years, the third at a buyer of 5 and six in the hundred.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [,, page, out] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const url = 'file://' + path.resolve(page);
  const slices = async name => { const h = await p.evaluate(() => document.documentElement.scrollHeight); let k = 0; for (let y = 0; y < h; y += 780) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(60); k++; await p.screenshot({ path: path.join(out, name + '-' + String(k).padStart(2, '0') + '.png') }); } console.log(name, k, 'pictures, page height', h); };
  await p.goto(url); await slices('start');
  await p.evaluate(() => { window.__lives.set0(60); window.__lives.lock0(); window.__lives.set1(30, 30); window.__lives.set2(10, 6); }); await slices('told');
  await p.evaluate(() => { document.getElementById('case40').click(); window.__lives.set2(5, 6); }); await slices('other');
  await b.close();
})();
