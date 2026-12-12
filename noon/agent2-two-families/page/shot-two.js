// node shot-two.js PAGE.html : the page driven as a phone and held against the table it was made from (page-check.json, made in
// Python from the table of levels; data.js; ../numbers.json).  Prints one line an assertion and "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), vm = require('vm');
const B = __dirname + path.sep, U = B + '..' + path.sep;
const K = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8')), N = JSON.parse(fs.readFileSync(U + 'numbers.json', 'utf8')).N, W = JSON.parse(fs.readFileSync(B + 'points-words.json', 'utf8'));
const ctx0 = {}; vm.createContext(ctx0); vm.runInContext(fs.readFileSync(B + 'data.js', 'utf8') + '\nthis.DATA = DATA;', ctx0); const D = ctx0.DATA;
(async () => {
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) bad++; console.log((ok ? 'ok: ' : 'FAILED: ') + what); };
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10, null, { timeout: 15000 });
  const say = sel => p.$eval(sel, h => h.textContent.replace(/\s+/g, ' ').trim());
  const sentence = a => K.widths[String(a)].sentence;
  // ---- as it opens
  must((await say('h1')) === 'Two families, one bite' && (await say('#p-family')).includes('from 200 to ' + N.TOP4 + ' columns'), 'the title, and the first paragraph of findings names the reach of the count');
  must((await say('#say')) === sentence(3000), 'as it opens: the sentence for 3,000 columns is the table\'s');
  must((await p.$eval('#jump', e => e.getBoundingClientRect().bottom)) <= 612 && (await p.$eval('#pick', e => e.getBoundingClientRect().bottom)) <= 612 && (await p.$eval('#dots', e => e.getBoundingClientRect().bottom)) <= 612, 'the chart and the buttons lie within the first 612 px of a phone');
  must((await p.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'nothing is wider than the screen at 390 px');
  const c = K.counts; must((await say('#count')) === 'Of the ' + c.levels.toLocaleString('en-US') + ' widths from 200 to 6,000 columns, ' + c.lowByMiddle.toLocaleString('en-US') + ' are LOW by the paper’s rule and ' + c.lowByBite.toLocaleString('en-US') + ' have their bar’s first bite in row 2; the two disagree at 0 widths. (Your browser counted that just now, from the table this page carries.)' && c.disagree === 0, 'the page\'s own count of the two rules: they disagree at no width');
  // ---- the dots
  const segs = async id => (await p.$eval('#' + id, e => e.getAttribute('d'))).split('M').length - 1; let low = 0, high = 0; for (let a = 200; a <= D.top; a++) (D.row[a] === '2' ? low++ : high++);
  must((await segs('dots-low')) === low && (await segs('dots-high')) === high && low + high === 5801, 'a dot for every width from 200 on: ' + low + ' with the bite in row 2, ' + high + ' others');
  const band = await p.evaluate(() => { const y = id => document.getElementById(id).getAttribute('d').split('M').slice(1).map(s => +s.split(' ')[1].replace('h0', '')); const lo = y('dots-low'), hi = y('dots-high'); return [Math.min(...lo), Math.max(...hi), +document.querySelector('#dots .ref').getAttribute('y1')]; });
  must(band[0] > band[2] && band[1] < band[2], 'every row-2 dot lies below the paper\'s line and every other dot above it');
  must((await p.$$eval('#dots text.serieslab', t => t.map(x => x.textContent).join('|'))) === 'first bite in row 3 or 4|first bite in row 2' && (await say('#ytitle')).includes('share of the width'), 'both bands are named on the chart, and the chart says what it measures');
  const labs = await p.evaluate(() => { const o = {}; document.querySelectorAll('#dots text.serieslab').forEach(t => { o[t.textContent] = +t.getAttribute('y'); }); return [o['first bite in row 2'], o['first bite in row 3 or 4'], +document.querySelector('#dots .ref').getAttribute('y1')]; });
  must(labs[0] > labs[2] && labs[1] < labs[2], 'each band\'s name stands on its own side of the paper\'s line');
  const leg = await p.evaluate(() => { const sp = [...document.querySelectorAll('#dots + .legend span')]; return sp.map(x => [x.textContent, getComputedStyle(x, '::before').backgroundColor]).concat([[getComputedStyle(document.getElementById('dots-low')).stroke, getComputedStyle(document.getElementById('dots-high')).stroke]]); });
  must(leg.length === 3 && leg[0][0] === 'first bite in row 2' && leg[1][0] === 'first bite in row 3 or 4' && leg[0][1] === leg[2][0] && leg[1][1] === leg[2][1] && leg[0][1] !== leg[1][1], 'the legend under the chart names the two colours as the dots have them');
  const ring = async () => p.evaluate(() => { const r = document.getElementById('ring'); return [r.getAttribute('visibility'), +r.getAttribute('cx'), +r.getAttribute('cy')]; });
  const r0 = await ring(); must(r0[0] === 'visible' && Math.abs(r0[1] - (34 + 338 * (3000 - 200) / 5800)) < 0.01, 'the chosen width is ringed on the chart');
  // ---- a tap on the chart
  const box = await p.$eval('#dots', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  const want = 4350, px = box[0] + (34 + 338 * (want - 200) / 5800) * box[2] / 390; await p.touchscreen.tap(px, box[1] + box[3] / 2); await p.waitForTimeout(80);
  const got = +(await p.$eval('#width', e => e.value)); must(Math.abs(got - want) <= 9 && (await say('#say')).indexOf('A bar of four rows and ' + got.toLocaleString('en-US') + ' columns:') === 0, 'a tap on the chart picks the width under the finger (asked ' + want + ', got ' + got + ')');
  // ---- the box and the buttons
  const type = async v => { await p.fill('#width', String(v)); await p.$eval('#width', e => e.dispatchEvent(new Event('change', { bubbles: true }))); await p.waitForTimeout(40); };
  await type(3417); must((await say('#say')) === sentence(3417), 'typed 3417: the sentence is the table\'s (a bite in row 3)');
  must((await p.$$eval('#bar rect.bitten', x => x.length)) === 2 && (await say('#barlab')) === 'the bite: row 3, column 1,990' && (await p.$$eval('#bar rect.kept', x => x.length)) === 4 && (await p.$$eval('#bar rect.poison', x => x.length)) === 1, 'the bar drawn for 3417: rows 3 and 4 bitten, the bite named, the poisoned square there');
  const cutx = await p.$eval('#bar rect.bitten', e => +e.getAttribute('x')); must(Math.abs(cutx - (44 + 340 * 1989 / 3417)) < 0.01, 'the bite is drawn at its place across the bar');
  await p.click('#plus'); must((await p.$eval('#width', e => e.value)) === '3418' && (await say('#say')).indexOf('A bar of four rows and 3,418 columns:') === 0, 'the plus button goes one column up');
  await p.click('#minus'); await p.click('#minus'); must((await p.$eval('#width', e => e.value)) === '3416', 'the minus button goes one column down');
  await type(3000); await p.click('#next2'); must(+(await p.$eval('#width', e => e.value)) === K.next.row2after3000 && (await say('#say')).includes('is in row 2 at column'), 'from 3000 the next width with a row-2 bite is ' + K.next.row2after3000);
  await type(3000); await p.click('#nextother'); must(+(await p.$eval('#width', e => e.value)) === K.next.otherafter3000 && !(await say('#say')).includes('is in row 2 at column'), 'from 3000 the next width with another row is ' + K.next.otherafter3000);
  await type(3000); await p.click('#prevother'); must(+(await p.$eval('#width', e => e.value)) === K.next.otherbefore3000 && !(await say('#say')).includes('is in row 2 at column'), 'from 3000 the width before with another row is ' + K.next.otherbefore3000);
  await type(K.next.otherafter3000);
  await p.click('#prev2'); const pv = +(await p.$eval('#width', e => e.value)); must(D.row[pv] === '2' && pv < K.next.otherafter3000 && (() => { for (let a = pv + 1; a < K.next.otherafter3000; a++) if (D.row[a] === '2') return false; return true; })(), 'the back button finds the nearest row-2 width below');
  await type(6000); must((await say('#say')) === sentence(6000) && (await p.$eval('#next2', e => e.disabled)) && (await p.$eval('#nextother', e => e.disabled)) && !(await p.$eval('#prev2', e => e.disabled)) && !(await p.$eval('#prevother', e => e.disabled)), 'at the last width the forward buttons are off and the back buttons are on');
  await p.click('#plus'); must((await p.$eval('#width', e => e.value)) === '6000', 'plus at the last width stays there');
  await type(4); must((await p.$eval('#prev2', e => e.disabled)) && (await p.$eval('#prevother', e => e.disabled)) && !(await p.$eval('#next2', e => e.disabled)), 'at the first width the back buttons are off');
  await type(4); must((await say('#say')) === sentence(4) && (await p.$eval('#prev2', e => e.disabled)) && (await ring())[0] === 'hidden', 'the narrowest bar (4 columns): its sentence, the back button off, no ring on the chart');
  await p.click('#minus'); must((await p.$eval('#width', e => e.value)) === '4', 'minus at the first width stays there');
  for (const [v, w] of [[0, 4], [99999, 6000], [-5, 4], ['', 4], [12.6, 13]]) { await type(v); must(+(await p.$eval('#width', e => e.value)) === w && (await say('#say')).indexOf('A bar of four rows and ' + w.toLocaleString('en-US') + ' columns:') === 0, 'typed "' + v + '": the page goes to ' + w); }
  for (const a of [5, 9, 17, 26, 199, 200, 201, 500, 999, 1000, 1234, 1500, 2000, 2999, 4096, 5000, 5999]) { await type(a); must((await say('#say')) === sentence(a), 'typed ' + a + ': the sentence is the table\'s'); }
  await type(199); must((await say('#say')).endsWith('(The paper sorts widths into families from 200 columns on.)') && !(await say('#say')).includes('family.'), 'below 200 columns no family is named, and the page says why');
  // ---- every sentence the page can make
  const all = await p.evaluate(() => { let odd = 0, low = 0, high = 0, capped = 0; for (let a = 4; a <= 6000; a++) { const s = window.TwoCore.sentence(window.DATA, a); if (/undefined|NaN|null|Infinity/.test(s) || !/^A bar of four rows and [\d,]+ columns: the winning first bite is in row [234] at column [\d,]+\. /.test(s)) odd++; if (/LOW family/.test(s)) low++; if (/HIGH family/.test(s)) high++; if (/No lost position of this width has a fourth row longer/.test(s)) capped++; } return [odd, low, high, capped]; });
  must(all[0] === 0 && all[1] === c.lowByMiddle && all[2] === c.levels - c.lowByMiddle, 'all 5,997 sentences read as they should; ' + all[1] + ' name the LOW family and ' + all[2] + ' the HIGH');
  // ---- the spread
  const S = D.shape, last = (() => { let k = 99; while (S.low[k] === 0) k--; return k; })();
  const dlow = await p.$eval('#step-low', e => e.getAttribute('d')), xs = dlow.match(/H([\d.]+)/g).map(s => +s.slice(1));
  must(last >= 42 && last <= 45 && Math.abs(Math.max(...xs) - (34 + 350 * (last + 1) / 100)) < 0.06, 'the row-2 curve ends where its last bin ends (bin ' + last + ')');
  let same = 0; for (let k = 0; k < 40; k++) if (Math.abs(S.low[k] - S.high[k]) <= 0.02 * S.high[k]) same++; must(same === 40, 'in the page\'s own table the two kinds agree within 2 of 100 in each of the first forty bins');
  must((await say('#spreadsay')) === 'Tap or move over the chart to read one hundredth of the width.', 'before a tap the spread says how to read it');
  const sb = await p.$eval('#spread', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }); await p.$eval('#spread', e => e.scrollIntoView({ block: 'center' })); const sb2 = await p.$eval('#spread', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  await p.touchscreen.tap(sb2[0] + (34 + 350 * 0.305) * sb2[2] / 390, sb2[1] + sb2[3] / 2); await p.waitForTimeout(80);
  must((await say('#spreadsay')) === 'A fourth row between 0.30 and 0.31 of the width: scaled to a bar of 1,000 columns, ' + S.low[30].toLocaleString('en-US') + ' lost positions at widths with the first bite in row 2 and ' + S.high[30].toLocaleString('en-US') + ' at the other widths.', 'a tap on the spread reads the bin under the finger from the table');
  await p.evaluate(() => window.TwoPage.bin(60)); must((await say('#spreadsay')).includes(', 0 lost positions at widths with the first bite in row 2 and ' + S.high[60].toLocaleString('en-US') + ' at the other widths.'), 'above the cap the row-2 widths have none');
  // ---- the fixed words and the folds
  const body = async () => p.evaluate(() => [...document.body.children].filter(e => e.tagName !== 'SCRIPT').map(e => e.textContent).join(' ').replace(/\s+/g, ' '));
  must((await say('#p-cap')).includes('about ' + N.T2_SHARE + ' of the width') && (await say('#p-three')).includes(N.M3_LOW) && (await say('#p-three')).includes(N.M3_HIGH) && (await say('#p-three')).includes(N.TOP3 + ' columns') && (await say('#p-above')).includes(N.ABOVE_SINGLE_LO + ' to ' + N.ABOVE_SINGLE_HI) && (await say('#p-three')).includes('shorter than ' + N.GEO_MINB + ' of the width') && (await say('#p-spread')).includes(N.MINB_LO + ' to ' + N.MINB_HI + ' of the width') && (await say('#p-family')).includes('every one of its ' + N.LEV_GARG + ' widths') && (await say('#p-spread')).includes('bars of ' + N.SHAPE_LO + ' to ' + N.SHAPE_HI + ' columns, each scaled to 1,000 columns') && (await say('#sytitle')) === 'lost positions in each hundredth of the width', 'the figures in the page\'s paragraphs are the write-up\'s');
  must((await p.$$eval('#spread text.ytick', x => x.map(y => y.textContent).join(' '))).indexOf('0 1,000') === 0 && (await p.$eval('#step-high', e => e.getAttribute('class') === 'area' && /Z$/.test(e.getAttribute('d')))) && (await p.$$eval('#pieces circle.corner', x => x.length)) === 4 && (await p.$$eval('#pieces text.piecelab', x => x.map(y => y.textContent).join(','))) === 'piece 1,piece 2,piece 3', 'the second chart has figures up its side and the other widths as an area; the drawing of the pieces names them and marks four corners');
  must((await say('#p-more')).includes('at ' + N.R6_OFF_WIDTHS + ' columns a six-row bar is won by a bite in row 2') && (await say('#p-more')).indexOf('Added the same evening: five, six and seven rows.') === 0, 'the note on five, six and seven rows names the three six-row widths');
  must((await say('#barkey')) === 'what the first bite leaveswhat it takesthe poisoned square' && (await say('#lead')).indexOf('Chomp: two players bite at a bar of chocolate.') === 0 && (await say('#lead')).endsWith('Each dot is one width. Tap the chart.') && (await say('#lead')).includes('A count to ' + N.TOP4 + ' columns says what decides the family') && (await say('#pick')).indexOf('Or pick a width:') === 0, 'the bar has its key, and the page opens on the game');
  const folds = await p.$$eval('details', d => d.map(x => x.id).join(' ')); must(folds === W.folds.join(' ') && W.folds.length === 11, 'the eleven folds are there, in order');
  const pc = await p.evaluate(() => { const d = id => document.getElementById(id).getAttribute('d').match(/[\d.]+/g).map(Number); return [d('piece3'), d('piece12'), +document.querySelector('#pieces .ref').getAttribute('y1'), getComputedStyle(document.getElementById('piece3')).stroke, getComputedStyle(document.getElementById('dots-high')).stroke]; });
  const PX = x => 40 + 340 * (x - 0.5) / 0.5, PY = y => 150 - 124 * y / 0.75, r2 = Math.SQRT2, near = (u, v) => Math.abs(u - v) < 0.06;
  must(near(pc[0][0], PX(2 - r2)) && near(pc[0][1], PY(2 - r2)) && near(pc[0][2], PX(1)) && near(pc[0][3], PY(1 / r2)) && near(pc[1][2], PX(1 / r2)) && near(pc[1][3], PY(0.5)) && near(pc[1][4], PX(1)) && near(pc[1][5], PY(0)) && near(pc[2], PY(2 - r2)) && pc[0][3] < pc[2] && pc[3] === pc[4], 'the drawing of the three pieces: its corners where the write-up has them, the piece that runs up wholly above the cap and in the colour of the other widths');
  must((await p.$$eval('details[open]', d => d.length)) === 0, 'the folds open shut');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); const t = await body();
  must(W.folds.every(f => t.includes(W.first[f])), 'each fold shows its words when opened');
  must(t.includes('scored 15 lines; held ' + N.S1_HELD) && t.includes('scored 17 lines; held ' + N.S2_HELD) && (await p.$$eval('#f-sheet pre', x => x.length)) === 2 && (await p.$$eval('#f-sheet pre', x => x.every(e => e.scrollWidth <= e.clientWidth + 1))), 'the two scores stand as printed, every line whole on a phone');
  must(t.includes(N.GARG_TOTAL) && t.includes(N.TOTAL4) && t.includes(N.TOTAL3) && t.includes('every t from 1 to ' + N.T2_MAX), 'the counts held against the paper, the totals and the row-2 widths counted off');
  must(!/TO-COME|@@|undefined|NaN/.test(t), 'no unfilled place in the page\'s words');
  must(t.includes('No person has reviewed it.') && t.includes('measured, not proved') && t.includes('No formula.') && t.includes('not closed but moved'), 'the page says what it is not: unreviewed, measured, no formula');
  must((await p.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'with every fold open nothing is wider than the screen');
  const links = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href'))); must(links.length >= 2 && links.every(h => h !== './' && h !== '') && links.includes('README.md') && links.includes('../agent2-first-bite/first-bite.html'), 'the links: the write-up and the earlier piece; none to the page\'s own folder');
  // ---- a narrow phone, and the dark scheme
  await p.setViewportSize({ width: 320, height: 640 }); await p.waitForTimeout(60); must((await p.evaluate(() => document.documentElement.scrollWidth)) <= 320, 'nothing is wider than the screen at 320 px');
  const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 }, colorScheme: 'dark' }); const q = await ctx2.newPage(); await q.goto('file://' + path.resolve(process.argv[2])); await q.waitForFunction(() => window.TwoPage && document.getElementById('say').textContent.length > 10);
  const dk = await q.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.getElementById('dots-low')).stroke, getComputedStyle(document.getElementById('dots-high')).stroke]);
  must(dk[0] === 'rgb(26, 26, 25)' && dk[1] === 'rgb(57, 135, 229)' && dk[2] === 'rgb(217, 89, 38)', 'in the dark scheme the page and the two series take their dark colours');
  must(errs.length === 0, 'no page error' + (errs.length ? ': ' + errs.join(' ;; ') : ''));
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
