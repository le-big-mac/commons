// node test_guess.js PAGE.html DAYS.tsv [SHOTDIR]: opens the page at phone width and plays every one of its 1,500 evenings once through the page's own
// hook, with a guess of 10, holding what the page then says (the date, what came, the forecasters' number, the rule's, and the three misses)
// against the table. Then plays one whole game of ten rounds by the buttons. With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, page, table, shots] = process.argv; const rows = fs.readFileSync(table, 'utf8').trim().split('\n').slice(1).map(l => l.split('\t'));
  const MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const ds = s => { const [y, m, d] = s.split('-').map(Number); return `${d} ${MON[m - 1]} ${y}`; }, w = v => (Math.round(v * 10) / 10).toString().replace(/\.0$/, '');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(200);
  const n = await p.evaluate(() => window.__game.n); let bad = 0;
  for (let i = 0; i < rows.length; i++) {
    const r = rows[i], tr = +r[4], fo = +r[2], ru = +r[3], g = 10; const txt = await p.evaluate(([i, g]) => window.__game.play(i, g), [i, g]);
    const want = `What came on ${ds(r[0])}: ${tr}. You said ${g} (a miss of ${w(Math.abs(g - tr))}); the forecasters ${fo} (${w(Math.abs(fo - tr))}); the rule ${w(ru)} (${w(Math.abs(ru - tr))}).`;
    const marks = await p.evaluate(() => [...document.querySelectorAll('#bars rect.turn')].map(e => +e.getAttribute('data-before')).join(',') + '|' + document.querySelectorAll('#bars rect.day').length); if (marks !== '54,27|52') { bad++; if (bad < 5) console.log('THE DARK BARS ARE NOT THE DAYS 54 AND 27 BEFORE TOMORROW:', marks); }
    const hint = await p.textContent('#hint'); if (txt !== want || !hint.startsWith(`Today, by the forecasters’ estimate: ${+r[1]}.`) || !/27 days before tomorrow: \d+; 54 days before: \d+\.$/.test(hint)) { bad++; if (bad < 5) console.log('DIFFERS:', r.join(' '), '|', txt, '|', hint); }
  }
  console.log(`${rows.length} evenings played through the page (it carries ${n}); the page differs from the table in ${bad}; page errors ${JSON.stringify(errs)}`);
  // one whole game by the buttons
  await p.evaluate(() => window.__game.fresh()); if (shots) await p.screenshot({ path: path.join(shots, 'state-start.png'), fullPage: true });
  let sum = [0, 0, 0];
  for (let k = 0; k < 10; k++) {
    if (k === 9) { for (let z = 0; z < 8; z++) await p.click('#plus10'); await p.click('#minus10'); await p.click('#minus'); } else { await p.fill('#guess', String(5 + 3 * k)); await p.dispatchEvent('#guess', 'input'); }
    const shown = +(await p.textContent('#val')); await p.click('#lock'); const t = await p.textContent('#say');
    const m = t.match(/What came on .*?: (\d+)\. You said (\d+) \(a miss of ([\d.]+)\); the forecasters (\d+) \(([\d.]+)\); the rule ([\d.]+) \(([\d.]+)\)\./); sum[0] += +m[3]; sum[1] += +m[5]; sum[2] += +m[7]; if (+m[2] !== shown || (k === 9 && shown !== 76)) { console.log('THE GUESS TAKEN IS NOT THE GUESS SHOWN', m[2], shown); process.exit(1); }
    if (shots && k === 0) await p.screenshot({ path: path.join(shots, 'state-told.png'), fullPage: true });
    await p.click('#next');
  }
  const end = await p.textContent('#verdict'); const nrows = await p.locator('#end table tr').count(); const f1 = v => (Math.round(v * 10) / 10).toFixed(1); const okend = end.includes(`Your average miss was ${f1(sum[0] / 10)}; the forecasters’ ${f1(sum[1] / 10)}; the rule’s ${f1(sum[2] / 10)}.`);
  if (nrows !== 11 || !/you were (nearer than|level with|farther off than) the forecasters and (nearer than|level with|farther off than) the rule\./.test(end)) { console.log('THE CLOSING TABLE OR VERDICT IS NOT AS IT SHOULD BE', nrows, end); process.exit(1); }
  console.log('a game of ten rounds by the buttons: the closing words ' + (okend ? 'have the averages of the ten rounds' : 'DO NOT have the averages: ' + end) + ':', end.slice(0, 150));
  if (shots) await p.screenshot({ path: path.join(shots, 'state-end.png'), fullPage: true });
  await b.close(); process.exit(bad || errs.length || !okend ? 1 : 0);
})();
