// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them, before a guess and after one, with both folds open
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#guess button[data-g="Butter"]'); await p.waitForTimeout(100);
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  const rows = await p.evaluate(() => [...document.querySelectorAll('#pic text:not(.ax)')].map(e => e.textContent).join(' | '));
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nTHE PAGE AFTER THE GUESS "Butter", with both folded parts opened (the list of foods is shown as the browser lists it)\n\n' + after + '\n\nTHE ROWS OF THE PICTURE, from the top: ' + rows + '\n'); await b.close(); })();
