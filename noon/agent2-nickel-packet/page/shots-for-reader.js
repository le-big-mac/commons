// node shots-for-reader.js PAGE OUTDIR : pictures of the page as a phone shows it, for a reader who is given nothing else: the page as it opens;
// the whole page after the guess "Ten cents"; the same with the year 1925 and the house Livingston chosen; and the whole page with every folded
// part opened.  Each long picture is cut into screens by cut-screens.py.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); const out = process.argv[3] + '/';
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  await p.screenshot({ path: out + 'a-opens.png' });
  await p.click('#guess1 button[data-g="Ten cents"]'); await p.waitForTimeout(150); await p.screenshot({ path: out + 'b-after-the-guess.png', fullPage: true });
  await p.click('#noted-pyears button[data-y="1925"]'); await p.click('#noted-houses button[data-h="Livingston Seed Company"]'); await p.click('#noted-years button[data-y="1932"]'); await p.evaluate(() => { document.getElementById('cats').open = true; }); await p.waitForTimeout(100);
  await p.screenshot({ path: out + 'c-1925-livingston-1932.png', fullPage: true });
  await p.evaluate(() => { document.getElementById('cats').open = false; for (const d of document.querySelectorAll('#more details')) d.open = true; }); await p.waitForTimeout(100);
  const top = await p.evaluate(() => Math.round(document.getElementById('more').getBoundingClientRect().top + window.scrollY)); const h = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: out + 'd-folds-open.png', fullPage: true, clip: { x: 0, y: top - 20, width: 390, height: h - top + 20 } });
  await b.close(); })();
