// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them after a guess, with both folds open
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#g-bri'); await p.waitForTimeout(100);
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nTHE PAGE AFTER THE GUESS "Brightness", with both folded parts opened\n\n' + after + '\n'); await b.close(); })();
