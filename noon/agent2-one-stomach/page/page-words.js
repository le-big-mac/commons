// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens; after the first guess; after the second
// guess with every fold opened; and the sentence under the first picture for every one of the ninety-seven rows, in the order of the list.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#guess1 button[data-g="Three"]'); await p.waitForTimeout(100); const mid = await p.evaluate(() => document.body.innerText);
  await p.click('#guess2 button[data-g="150"]'); await p.waitForTimeout(100); await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  let rows = '\nEVERY ROW, as the list goes through them\n'; const ns = await p.$$eval('#pick option', os => os.map(o => o.value));
  for (const n of ns) { await p.selectOption('#pick', n); rows += '  ' + await p.evaluate(() => document.getElementById('say-row').textContent) + '\n'; }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nAFTER THE FIRST GUESS ("Three")\n\n' + mid + '\n\n\nAFTER THE SECOND GUESS ("2 h 30"), with every folded part opened\n\n' + after + '\n\n' + rows);
  await b.close(); })();
