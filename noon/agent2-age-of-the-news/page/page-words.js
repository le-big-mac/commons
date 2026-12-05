// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens; after the first guess; after the second
// guess with every fold opened; and what stands under the charts for chosen places, mornings and years.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
  const before = await p.evaluate(() => document.body.innerText); await p.click('#guess1 button[data-g="bombay"]'); await p.waitForTimeout(100); const mid = await p.evaluate(() => document.body.innerText);
  await p.click('#guess2 button:nth-child(1)'); await p.waitForTimeout(100); await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  let rows = '\nTHE LADDER, each place tapped\n'; const ks = await p.evaluate(() => [...document.querySelectorAll('#ladder .rowg')].map(g => g.getAttribute('data-k')));
  for (const k of ks) { await p.click('#ladder .rowg[data-k="' + k + '"]'); rows += '  ' + await p.evaluate(() => document.getElementById('say-place').textContent) + '\n'; }
  rows += '\nTHE YEAR OF MORNINGS, twenty of them\n';
  for (const d of ['01-01', '01-24', '02-03', '02-19', '02-20', '03-10', '04-29', '05-05', '06-03', '07-06', '07-18', '07-22', '07-27', '08-04', '09-04', '09-19', '10-23', '11-17', '12-07', '12-31']) {
    await p.evaluate(d => { const A = window.NEWS, r = document.getElementById('day'); r.value = String(A.index('1846-' + d)); r.dispatchEvent(new Event('input', { bubbles: true })); }, d);
    rows += '  ' + await p.evaluate(() => [document.getElementById('say-day').textContent, document.getElementById('say-event').textContent].filter(Boolean).join(' || ')) + '\n'; }
  rows += '\nTHE LONG VIEW\n'; const keys = await p.evaluate(() => [...document.querySelectorAll('#places3 button')].map(b => [b.getAttribute('data-k'), b.textContent]));
  for (const [k, name] of keys) { await p.click('#places3 button[data-k="' + k + '"]'); rows += name + '\n';
    for (const y of [1845, 1855, 1858, 1861, 1866, 1867, 1870, 1885, 1905]) { await p.evaluate(y => { const r = document.getElementById('yr'); r.value = String(y); r.dispatchEvent(new Event('input', { bubbles: true })); }, y);
      rows += '  ' + await p.evaluate(() => [document.getElementById('say-year').textContent, document.getElementById('say-event3').textContent].filter(Boolean).join(' || ')) + '\n'; } }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS (before a guess)\n\n' + before + '\n\n\nAFTER THE FIRST GUESS ("Bombay")\n\n' + mid + '\n\n\nAFTER THE SECOND GUESS ("About a week"), with every folded part opened\n\n' + after + '\n\n' + rows);
  await b.close(); })();
