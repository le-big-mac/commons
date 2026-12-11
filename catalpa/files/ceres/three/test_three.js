// node test_three.js PAGE.html TABLE.tsv [SHOTDIR]: opens the page at phone width, picks threes by clicking the date buttons and holds what the
// page says against the table: all 816 threes once, in the table's order. With SHOTDIR, saves pictures of three states.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const HW = 0.8;          // the picture's half-width in degrees, as in the page
  const [,, page, table, shots] = process.argv; const rows = fs.readFileSync(table, 'utf8').trim().split('\n').slice(1).map(l => l.split('\t'));
  const lab = d => `${+d.slice(8, 10)} ${d.slice(5, 7) === '01' ? 'Jan' : 'Feb'}`;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(200);
  const btn = async t => { await p.click(`#dates button:text-is("${t}")`); };
  let bad = 0, offframe = 0, nearer = 0, ties = 0;
  for (const r of rows) {
    await p.click('#clear'); for (const d of r.slice(0, 3)) await btn(lab(d));
    const txt = await p.textContent('#say'); const a = parseFloat(r[5]); const lG = Math.abs(a - 0.2543) < 0.005, lF = Math.abs(a - 0.5340) < 0.005; const tie = (!lG && a.toFixed(2) === '0.25') || (!lF && a.toFixed(2) === '0.53'); if (tie) ties++; const want = a < 10 ? (tie ? a.toFixed(3) : a.toFixed(2)) : a.toFixed(0); if (tie && !(txt.includes(a.toFixed(2) === '0.25' ? '(0.254)' : '(0.534)'))) bad++;
    const m = txt.match(/Through (.*?) the orbit points ([\d.]+) degrees/); const names = `${lab(r[0])}, ${lab(r[1])} and ${lab(r[2])}`;
    const okcmp = Math.abs(a - 0.2543) < 0.005 ? txt.includes('About level with Gauss') : (Math.abs(a - 0.5340) < 0.005 ? txt.includes('about level with the fit of all the evenings') : (a < 0.2543 ? txt.includes('Nearer than Gauss') : (a < 0.5340 ? (txt.includes('nearer than the fit of all the evenings (0.53).') || (tie && txt.includes('nearer than the fit of all the evenings (0.534).'))) && txt.includes('Farther off than Gauss') : (txt.includes('Farther off than Gauss’s printed ellipse (0.25) and than the fit') || (tie && txt.includes('Farther off than Gauss’s printed ellipse (0.25) and than the fit of all the evenings (0.534).'))))));
    const w = Math.round(parseFloat(r[8]) / 45) % 8, side = ['the top', 'the upper left', 'the left', 'the lower left', 'the bottom', 'the lower right', 'the right', 'the upper right'][w], word = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'][w]; if (a > HW && !txt.includes('towards ' + side + ' (' + word + ' in the sky)')) { bad++; if (bad < 6) console.log('DIRECTION DIFFERS:', r.slice(0, 3).join(' '), r[8], '|', txt); }
    const off = txt.includes('off the picture'); if (off) offframe++; if (a < 0.534) nearer++;
    const dot = await p.locator('#you circle').count(), arrow = await p.locator('#you path:not(.lead)').count(), lead = await p.locator('#you path.lead').count();
    if (!m || m[1] !== names || m[2] !== want || !okcmp || off !== (a > HW) || (off ? arrow !== 1 || dot !== 0 || lead !== 0 : dot !== 1 || arrow !== 0 || lead !== 1)) { bad++; if (bad < 6) console.log('DIFFERS:', r.slice(0, 3).join(' '), '| table', want, '| page:', txt); }
  }
  console.log(`${rows.length} threes clicked; the page differs from the table in ${bad}; off the picture ${offframe}; nearer than the whole-table fit ${nearer}; shown to three places because two would tie with a mark ${ties}; page errors ${JSON.stringify(errs)}`);
  // a fourth pick drops the first; a second click on a picked evening takes it away
  await p.click('#clear'); for (const d of ['1 Jan', '21 Jan', '11 Feb', '2 Jan']) await btn(d);
  const pressed = await p.$$eval('#dates button[aria-pressed="true"]', e => e.map(x => x.textContent)); await btn('2 Jan'); const after = await p.textContent('#say');
  console.log('after a fourth pick the picked are', JSON.stringify(pressed), '; after unpicking one the page says:', after);
  if (shots) {
    await p.click('#clear'); await p.screenshot({ path: path.join(shots, 'state-empty.png'), fullPage: true });
    await p.click('#p1'); await p.screenshot({ path: path.join(shots, 'state-first-middle-last.png'), fullPage: true });
    await p.click('#p2'); await p.screenshot({ path: path.join(shots, 'state-three-in-a-row.png'), fullPage: true });
    await p.click('#clear'); for (const d of ['2 Jan', '22 Jan', '11 Feb']) await btn(d); await p.screenshot({ path: path.join(shots, 'state-2-22-11.png'), fullPage: true });
  }
  await b.close(); process.exit(bad || errs.length ? 1 : 0);
})();
