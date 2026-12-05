// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens, after the first guess, after the
// second with both folds open, and each of the dated pages in turn.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const text = () => p.evaluate(() => { const n = document.getElementById('say-now'), was = n.textContent; n.textContent = '(a line by the visitor\'s own clock)'; const t = document.body.innerText; n.textContent = was; return t; });
  const before = await text(); await p.click('#guess button[data-g="Five o’clock"]'); await p.waitForTimeout(100); const mid = await text();
  await p.click('#guess2 button[data-g="About seventy years"]'); await p.waitForTimeout(100); await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await text();
  const n = await p.evaluate(() => document.querySelectorAll('#chips button').length); let pages = '';
  for (let i = 0; i < n; i++) { await p.click('#chips button[data-i="' + i + '"]'); await p.waitForTimeout(40); pages += '\n' + await p.evaluate(() => document.getElementById('entry').innerText) + '\n'; }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nTHE PAGE AFTER THE GUESS "Five o’clock"\n\n' + mid + '\n\n\nTHE PAGE AFTER THE SECOND GUESS "About seventy years", with both folded parts opened\n\n' + after + '\n\n\nTHE NINE PAGES, as each is shown when its year is tapped\n' + pages); await b.close(); })();
