// node page-words.js PAGE OUT.txt : the words of the built page as a visitor can read them: as it opens; after a guess, the run over and every
// folded part opened; the three verdicts; the words that stand for the three pieces of print; and what the page says of every run it can make
// (six kinds, holes 3 to 9 wide), from the table of those runs.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => { const file = path.resolve(process.argv[2]); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  const wait = (a, v) => p.waitForFunction(([x, y]) => document.body.getAttribute(x) === y, [a, v], { timeout: 300000 });
  await p.goto('file://' + file); await wait('data-settled', '1'); const before = await p.evaluate(() => document.body.innerText);
  await p.click('#guess1 button[data-g="A little more slowly"]'); await wait('data-done', '1'); await wait('data-try', 'ready');
  await p.evaluate(() => { for (const d of document.querySelectorAll('details')) d.open = true; }); const after = await p.evaluate(() => document.body.innerText);
  const alts = await p.$$eval('img.cut', is => is.map(i => i.alt)); const verdicts = await p.evaluate(() => window.HOPPER.Q1.map(g => window.HOPPER.verdict1(g, window.HOPPERPAGE.s1.b)));
  const T = JSON.parse(fs.readFileSync(path.dirname(file) + '/page-runs.json', 'utf8')), D = JSON.parse(fs.readFileSync(path.dirname(file) + '/page-data.json', 'utf8')); let rows = '';
  const sayQ = q => q.map(v => v.toFixed(1)).slice(0, 3).join(', ') + ' and ' + q[3].toFixed(1);
  for (const key of Object.keys(T)) { const r = T[key]; rows += '  ' + (r.arches.length ? 'An arch stops it with ' + r.arches[0] + ' discs left' + (r.arches.length > 1 ? ' (and ' + (r.arches.length - 1) + ' more times)' : '') + '. Then: ' : '') + r.say.replace(/\.$/, '') + (r.quarters && r.kind !== 0 && D.asItWas[r.D] ? ' (as it was' + (r.D !== 6 ? ', with this hole' : '') + ': ' + sayQ(D.asItWas[r.D]) + ')' : '') + '.' + (r.quarters && D.kinds[r.kind] ? ' ' + D.kinds[r.kind] : '') + '\n'; }
  fs.writeFileSync(process.argv[3], 'THE PAGE AS IT OPENS\n' + before + '\n\nAFTER THE GUESS "A LITTLE MORE SLOWLY", THE RUN OVER, EVERY FOLDED PART OPENED\n' + after + '\n\nTHE THREE VERDICTS\n' + verdicts.map(v => '  ' + v).join('\n') +
    '\n\nTHE WORDS THAT STAND FOR THE THREE PIECES OF PRINT\n' + alts.map(a => '  ' + a).join('\n') + '\n\nWHAT THE PAGE SAYS OF EVERY RUN IT CAN MAKE (the kind, the hole; made beforehand as the page makes them)\n' + rows);
  await b.close(); })();
