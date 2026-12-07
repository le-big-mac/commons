// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens; after the guess with every folded part
// opened; the sentence of every year of the houses; the sentence of every house in the list; and the sentence of every year of the first count.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#guess1 button[data-g="Ten cents"]'); await p.waitForTimeout(100);
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  const alts = await p.$$eval('img.cut', is => is.map(i => i.alt));
  let rows = '\nTHE WORDS THAT STAND FOR THE TWO PICTURES OF THE PRINT\n' + alts.map(a => '  ' + a).join('\n') + '\n\nEVERY YEAR OF THE HOUSES\n';
  for (const y of await p.$$eval('#pick-pyear option', os => os.map(o => o.value))) { await p.selectOption('#pick-pyear', y); rows += '  ' + await p.evaluate(() => document.getElementById('say-pyear').textContent) + '\n'; }
  rows += '\nEVERY HOUSE, as the list goes through them\n'; for (const h of await p.$$eval('#pick-house option', os => os.map(o => o.value))) { await p.selectOption('#pick-house', h); rows += '  ' + await p.evaluate(() => document.getElementById('say-house').textContent) + '\n'; }
  rows += '\nEVERY YEAR OF THE FIRST COUNT\n'; for (const y of await p.$$eval('#pick-year option', os => os.map(o => o.value))) { await p.selectOption('#pick-year', y); rows += '  ' + await p.evaluate(() => document.getElementById('say-year').textContent) + '\n'; }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before the guess)\n\n' + before + '\n\n\nAFTER THE GUESS ("Ten cents"), with every folded part opened\n\n' + after + '\n\n' + rows);
  await b.close(); })();
