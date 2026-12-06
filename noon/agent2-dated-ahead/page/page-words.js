// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens; after the first guess; after the second
// guess with every folded part opened; the sentence of every year; and the sentence of every magazine in the list.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#guess1 button[data-g="Three weeks before its month"]'); await p.waitForTimeout(100); const mid = await p.evaluate(() => document.body.innerText);
  await p.click('#guess2 button[data-g="14"]'); await p.waitForTimeout(100); await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  let rows = '\nEVERY YEAR\n'; for (const y of await p.$$eval('#years button', bs => bs.map(x => x.getAttribute('data-y')))) { await p.click('#years button[data-y="' + y + '"]'); rows += '  ' + await p.evaluate(() => document.getElementById('say-year').textContent) + '\n'; }
  rows += '\nEVERY MAGAZINE, as the list goes through them\n'; for (const m of await p.$$eval('#pick option', os => os.map(o => o.value))) { await p.selectOption('#pick', m); rows += '  ' + await p.evaluate(() => document.getElementById('say-mag').textContent) + '\n'; }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nAFTER THE FIRST GUESS ("Three weeks before its month")\n\n' + mid + '\n\n\nAFTER THE SECOND GUESS ("Two weeks before"), with every folded part opened\n\n' + after + '\n\n' + rows);
  await b.close(); })();
