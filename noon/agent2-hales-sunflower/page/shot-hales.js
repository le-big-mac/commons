// node shot-hales.js PAGE.html : the page driven as a phone and held against page-check.json (what the page must say for a list of
// settings, reckoned in Python by a second hand) and ../numbers.json.  Prints one line an assertion and "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const B = __dirname + path.sep, U = B + '..' + path.sep;
const K = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8')), N = JSON.parse(fs.readFileSync(U + 'numbers.json', 'utf8')).N, W = JSON.parse(fs.readFileSync(B + 'points-words.json', 'utf8'));
const FIELDS = ['plantOz', 'plantIn2', 'manOz', 'lungsOz', 'manFt2'], PRESETS = ['hales', 'hours', 'greatest', 'today'];
(async () => {
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) bad++; console.log((ok ? 'ok: ' : 'FAILED: ') + what); };
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.HalesPage && document.getElementById('say').textContent.length > 10, null, { timeout: 15000 });
  const say = sel => p.$eval(sel, h => h.textContent.replace(/\s+/g, ' ').trim());
  const pressed = () => p.$$eval('#presets button', x => x.filter(y => y.getAttribute('aria-pressed') === 'true').map(y => y.id));
  const fields = () => p.evaluate(f => f.map(k => parseFloat(document.getElementById(k).value)), FIELDS);
  const bars = () => p.$$eval('#bars rect.bar', x => x.map(y => parseFloat(y.getAttribute('width'))));
  const labels = () => p.$$eval('#bars text:not(.sub)', x => x.map(y => y.textContent));
  const holds = async (k, how) => {
    const c = K[k], w = await bars(), l = await labels(), long = Math.max(w[0], w[1]), f = await fields();
    must((await say('#say')) === c.sentence, how + ': the sentence is the table\'s (' + c.sentence.slice(0, 60) + '...)');
    must(w.length === 2 && Math.abs(w[0] - c.manW) < 0.2 && Math.abs(w[1] - c.plantW) < 0.2 && long <= 374.1, how + ': two bars on the fixed scale, the man\'s ' + c.manW.toFixed(1) + ' and the plant\'s ' + c.plantW.toFixed(1) + ' of 374');
    must(l[0] === c.manLabel && l[1] === c.plantLabel, how + ': the bars are named "' + c.manLabel + '" and "' + c.plantLabel + '"');
    must(FIELDS.every((x, i) => Math.abs(f[i] - c.fields[x]) < 1e-9) && (await p.$eval('#h12', e => e.getAttribute('aria-pressed'))) === String(c.hours === 12) && (await p.$eval('#h24', e => e.getAttribute('aria-pressed'))) === String(c.hours === 24), how + ': the fields and the hours show the setting');
  };
  // ---- as it opens
  must((await say('h1')) === 'A sunflower weighed, 1724' && (await p.$eval('meta[name="description"]', m => m.getAttribute('content'))).endsWith('reviewed by no person.'), 'the title, and the description ends "reviewed by no person."');
  await holds('hales', 'as it opens'); must(JSON.stringify(await pressed()) === '["set-hales"]', 'as it opens: the button "Hales’s figures" alone is marked');
  must((await p.$eval('#presets', e => e.getBoundingClientRect().bottom)) <= 612 && (await p.$eval('#bars', e => e.getBoundingClientRect().bottom)) <= 612 && (await p.$eval('#say', e => e.getBoundingClientRect().top)) < 612, 'the buttons and the bars lie within the first 612 px of a phone\'s screen, and the sentence begins there');
  must((await p.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'nothing is wider than the screen at 390 px');
  const img = await p.$eval('#plate', e => ({ w: e.naturalWidth, alt: e.getAttribute('alt'), shown: e.getBoundingClientRect().width })); must(img.w === 360 && img.alt.length > 60 && img.shown > 50 && img.shown < 120 && (await say('#platefig figcaption')) === 'from the book’s own plate', 'the engraving is loaded, has words for a reader that cannot see it, a line that says where it is from, and stands beside the lead');
  must((await say('#say')).includes('1/163') && (await say('#say')).includes('prints 1/165, and calls 165 to 50 “3⅓ : 1”'), 'with Hales\'s figures the sentence gives the sum (1/163) and says what the book prints (1/165, 3⅓ : 1)');
  // ---- the four buttons
  for (const k of PRESETS) { await p.tap('#set-' + k); await holds(k, 'after the button of "' + k + '"'); must(JSON.stringify(await pressed()) === '["set-' + k + '"]', 'after the button of "' + k + '": it alone is marked'); }
  must((await say('#set-hales')) === 'Hales’s figures' && (await say('#set-hours')) === 'the same hours for both' && (await say('#set-greatest')) === 'the plant’s greatest twelve hours' && (await say('#set-today')) === 'the same hours, and a man of today', 'the four buttons are named as the write-up names them');
  // ---- the write-up's figures are what the page itself reckons
  await p.tap('#set-hours'); must((await say('#say')).includes('1/' + N.UNDER_24 + ' of an inch') && (await say('#say')).includes('as ' + N.RATIO_EQUAL + ' : 1.') && (await say('#p-hours')).includes('1/' + N.UNDER_24) && (await say('#p-hours')).includes(N.RATIO_EQUAL + ' to 1') && (await say('#p-hours')).includes('give ' + N.RATIO_PRINT), 'the same hours: the page reckons 1/' + N.UNDER_24 + ' and ' + N.RATIO_EQUAL + ' : 1, and its paragraph says the same');
  await p.tap('#set-today'); must((await say('#say')).includes('as ' + N.RATIO_TODAY + ' : 1.') && (await say('#p-today')).includes(N.RATIO_TODAY + ' to 1') && (await say('#p-today')).includes('about ' + N.SKIN_G + ' grams') && (await say('#p-today')).includes('in equal hours') && (await say('#say')).includes(N.DUBOIS_IN2 + ' square inches') && (await say('#p-today')).includes(N.DUBOIS_IN2 + ' square inches'), 'today\'s man: the page reckons ' + N.RATIO_TODAY + ' : 1, and its paragraph says the same');
  must((await say('#p-sums')).includes('did ' + N.SUMS_ALL + ' of them again') && (await say('#p-sums')).includes(N.SUMS_HOLD + ' hold as printed') && (await say('#p-sums')).includes('In ' + N.SUMS_CUT + ' the last part of the sum is cut off') && (await say('#p-sums')).includes(N.SUMS_LOOSE + ' are round figures') && (await say('#p-sums')).includes(N.SUMS_NOT + ' do not hold') && Number(N.SUMS_HOLD) + Number(N.SUMS_CUT) + Number(N.SUMS_LOOSE) + Number(N.SUMS_NOT) === Number(N.SUMS_ALL), 'the paragraph on the sums has the four counts, and they add up to ' + N.SUMS_ALL);
  must((await say('#p-faces')).includes('looks too large for one face') && (await say('#p-faces')).includes(N.APPLE_RATIO_LO + ' to ' + N.APPLE_RATIO_HI + ' times') && (await say('#p-faces')).includes('four times too large') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_ONE + ' to 1') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_BOTH + ' to 1') && (await say('#p-faces')).includes('If the slip happened') && (await say('#p-faces')).includes(N.APPLE_LEAF_CM2 + ' square centimetres a leaf') && (await say('#p-faces')).includes('about ' + N.SUN_LEAF_M2 + ' square metres of leaf') && (await say('#p-faces')).includes('not ' + N.SUN_SURFACE_M2), 'the paragraph on the faces has the apple leaf and the two sizes of the sunflower');
  // ---- typed figures
  const type = async (id, val) => { await p.fill('#' + id, String(val)); };
  await p.tap('#set-hales'); await type('plantOz', 25); await type('plantIn2', 2808); await holds('typed-1', 'typed: 25 ounces off 2808 square inches'); must((await pressed()).length === 0, 'typed figures: no button is marked');
  await p.tap('#set-hales'); await type('plantOz', 17.5); await p.tap('#h24'); await type('manOz', 40); await type('lungsOz', 10); await type('manFt2', 18); await holds('typed-2', 'typed: 17.5 ounces in 24 hours, a man of 40 ounces, 10 by the lungs, 18 square feet');
  await p.tap('#set-hales'); await type('lungsOz', 0); await holds('typed-3', 'typed: nothing by the lungs');
  await p.tap('#set-hours'); await type('plantIn2', 1404); await holds('typed-4', 'typed, as the paragraph on the faces says: 1404 square inches after the second button'); must((await say('#say')).includes('as ' + N.RATIO_SLIP_ONE + ' : 1.'), 'with 1404 square inches the page reckons ' + N.RATIO_SLIP_ONE + ' : 1, as its paragraph says');
  await p.tap('#set-hales'); await type('plantOz', 22); await p.tap('#h24'); must((await say('#say')) === K.hours.sentence && JSON.stringify(await pressed()) === '["set-hours"]', 'typing 22 ounces and pressing "24 hours" is the button "the same hours for both", and marks it');
  await p.tap('#h12'); must((await say('#say')) === K.hales.sentence && JSON.stringify(await pressed()) === '["set-hales"]', 'back to 12 hours: the 22 ounces become Hales\'s 20 again, and his button is marked');
  await p.tap('#h24'); must((await say('#say')) === K.hours.sentence && (await fields())[0] === 22, 'pressing "24 hours" on Hales\'s figures gives his 22 ounces for the day and night');
  await p.tap('#set-today'); const wt = await bars(); await p.tap('#set-hours'); const wh = await bars(); must(wt[0] < 0.5 * wh[0] && Math.abs(wt[1] - wh[1]) < 0.2, 'from "the same hours" to today\'s man the man\'s bar shrinks to under half and the plant\'s stays as it was');
  // ---- figures that cannot be reckoned with
  const refuse = 'These figures cannot be reckoned with';
  await p.tap('#set-hales'); await type('lungsOz', 31); must((await say('#say')).startsWith(refuse) && (await bars()).length === 0, 'the lungs\' share as large as the whole: the page says it cannot reckon, and draws no bars');
  await p.tap('#set-hales'); await type('plantIn2', ''); must((await say('#say')).startsWith(refuse), 'an empty field: the page says it cannot reckon');
  await type('plantIn2', 0); must((await say('#say')).startsWith(refuse), 'a surface of nothing: the page says it cannot reckon');
  await p.tap('#set-hales'); await holds('hales', 'back to Hales\'s figures after the refusals');
  // ---- the bars' own words, for a pointer and for a reader of the screen
  await p.tap('#set-hales'); const tip = await p.$$eval('#bars rect.bar title', x => x.map(y => y.textContent)); must(tip.length === 2 && tip[0].includes('0.51 millimetres deep; 509 grams') && tip[1].includes('0.16 millimetres deep; 156 grams'), 'each bar says its depth in millimetres and its grams for a square metre (the man 509, the plant 156 with Hales\'s figures)');
  must((await p.$eval('#bars', e => e.getAttribute('role'))) === 'img' && (await p.$eval('#say', e => e.getAttribute('aria-live'))) === 'polite', 'the bars are a picture with a name, and the sentence is read out when it changes');
  // ---- the folds
  const ids = await p.$$eval('details', x => x.map(y => y.id)); must(JSON.stringify(ids) === JSON.stringify(W.folds) && ids.length === 9, 'nine folds, in the order of the write-up');
  let firstOk = 0, fit = 0, tables = 0;
  for (const id of ids) {
    await p.$eval('#' + id + ' summary', e => e.click()); await p.waitForTimeout(30);
    const t = await p.$eval('#' + id, e => e.textContent.replace(/\s+/g, ' ')); if (t.includes(W.first[id])) firstOk++;
    const tw = await p.$$eval('#' + id + ' .tw', x => x.map(y => [y.scrollWidth, y.clientWidth])); tables += tw.length; fit += tw.filter(y => y[0] <= y[1] + 1).length;
  }
  must(firstOk === 9, 'every fold opens and shows its first words');
  must(tables === 8 && fit === tables, 'the eight tables in the folds fit a phone\'s width without being pushed sideways (' + fit + ' of ' + tables + ')');
  must((await p.evaluate(() => document.documentElement.scrollWidth)) <= 390, 'with every fold open nothing is wider than the screen');
  const rows = await p.$$eval('#f-sums table tr', x => x.length) - await p.$$eval('#f-sums table', x => x.length); must(rows === Number(N.SUMS_ALL) && (await p.$$eval('#f-sums table', x => x.length)) === 5, 'the fold of the sums has a table for each of the five plants and ' + N.SUMS_ALL + ' rows in all');
  must((await p.$$eval('#f-book i, #f-man i, #f-who i', x => x.length)) >= 6 && !(await p.$$eval('details', x => x.some(y => y.textContent.includes('*')))), 'the titles of books in the folds are set in italics, and no fold has an asterisk left');
  const marks = await p.$$eval('#f-sums table tr td:last-child', x => x.map(y => y.textContent.trim())); const cnt = w => marks.filter(m => m === w).length;
  must(cnt('holds') === Number(N.SUMS_HOLD) && cnt('loosely') === Number(N.SUMS_LOOSE) && cnt('cut short') === Number(N.SUMS_CUT) && cnt('no') === Number(N.SUMS_NOT), 'its rows count as the paragraph says: ' + N.SUMS_HOLD + ' hold, ' + N.SUMS_LOOSE + ' loosely, ' + N.SUMS_CUT + ' cut short, ' + N.SUMS_NOT + ' not');
  must((await p.$$eval('#f-odds table tr', x => x.length - 1)) === Number(N.ODDS_ALL) && (await say('#f-odds')).includes(N.ODDS_ALL + ' places'), 'the fold of the places at odds has ' + N.ODDS_ALL + ' rows and says so');
  must((await say('#f-check')).includes(N.SHEET_HELD + ' of the ' + N.SHEET_LINES + ' held, though') && (await say('#f-check')).includes('I had read ' + N.CMP_ALL + ' figures off the pages for my sums and the places at odds') && (await say('#f-check')).includes(N.CMP_FOUND + ' of them stand in the copies’ lists'), 'the fold on the checking has the sheet\'s score and the readers\' count');
  must((await say('.foot')).includes('reviewed by no person') && (await p.$eval('.foot a', a => a.getAttribute('href'))) === 'README.md', 'the foot says who wrote it, that no person reviewed it, and links the write-up');
  // ---- a wide screen and the dark scheme
  const q = await (await b.newContext({ viewport: { width: 1100, height: 800 }, colorScheme: 'dark' })).newPage(); await q.goto('file://' + path.resolve(process.argv[2])); await q.waitForFunction(() => window.HalesPage);
  const dk = await q.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('#bars rect.bar')).fill, document.body.getBoundingClientRect().width]);
  must(dk[0] === 'rgb(26, 26, 25)' && dk[1] === 'rgb(57, 135, 229)' && dk[2] <= 680, 'on a wide dark screen the page keeps a column of reading width and takes its dark colours');
  must(errs.length === 0, 'no page error' + (errs.length ? ': ' + errs.join(' ;; ') : ''));
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
