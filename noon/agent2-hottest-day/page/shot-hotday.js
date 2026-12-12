// node shot-hotday.js PAGE.html : the page's test, on the page AS BUILT, as a phone 390 wide (and once 320 wide, once dark).
// What the page says is held against page-check.json (the seven ways worked out in Python from the same whole numbers) and
// against numbers.json (the write-up's figures).  It ends with the line "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const B = __dirname + '/'; const check = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8')); const N = JSON.parse(fs.readFileSync(B + '../numbers.json', 'utf8')).N;
const words = JSON.parse(fs.readFileSync(B + 'points-words.json', 'utf8'));
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
// the test's own reckoning of dates and of the page's sentence (written apart from the page's script)
const LEN = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
function even(x) { const f = Math.floor(x), d = x - f; return d > 0.5 ? f + 1 : d < 0.5 ? f : (f % 2 === 0 ? f : f + 1); }
function date(day) { let d = ((even(day) % 365) + 365) % 365, m = 0; while (d >= LEN[m]) { d -= LEN[m]; m++; } return (d + 1) + ' ' + MON[m]; }
function days(x) { const r = (x < 0 ? -1 : 1) * Math.round(Math.round(Math.abs(x) * 100) / 10) / 10; return (r === Math.round(r) ? String(Math.round(r)) : r.toFixed(1)) + (r === 1 ? ' day' : ' days'); }
const WAY = { w2: 'a curve of two waves', w3: 'a curve of three waves', r31: 'a month’s running mean (31 days)', r5: 'a running mean of 5 days' };
function whole(lagv, start) { const n = even(start + lagv) - start; return n + (n === 1 ? ' day' : ' days'); }          // whole days from the rounded date, as the page counts them
function sentence(name, mean, key, how, winter) {
  const k = check[key], ext = k[how][winter ? 1 : 0], start = winter ? 354 : 171, t = (winter ? k.bot : k.top)[how];
  return name + (mean ? ' (their mean curve)' : '') + ', smoothed by ' + WAY[how] + ': the ' + (winter ? 'coldest' : 'warmest') + ' day is ' + date(start + ext) + ', ' + whole(ext, start) + ' after the ' + (winter ? 'shortest' : 'longest') +
    ' day. The smoothed curve stays within half a degree of its ' + (winter ? 'lowest' : 'highest') + ' for ' + t[0] + (t[0] === 1 ? ' day, ' : ' days, from ') + date(start + t[1]) + (t[0] === 1 ? '' : ' to ' + date(start + t[2])) + ' (the shaded band).';
}
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]); const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(file); await p.waitForFunction(() => window.HotPage && document.getElementById('say').textContent.length > 10);
  const say = sel => p.$eval(sel, h => h.textContent.replace(/\s+/g, ' ').trim());
  const curves = await p.evaluate(() => window.DATA.curves.map(c => ({ name: c.name, key: c.key, mean: !!c.mean })));
  // ---- the opening
  must((await p.title()) === 'When the hottest day comes' && (await say('h1')) === 'When the hottest day comes', 'the title and the heading');
  must((await say('#lead')).includes('The longest day of the year is 21 June.') && (await say('#lead')).includes('around 1 August') && (await say('#lead')).includes('Pick a station and see when its year is warmest; then change the way the curve is smoothed.'), 'the opening says what to try');
  const box = await p.$eval('#chart', e => { const r = e.getBoundingClientRect(); return [r.top, r.bottom, r.width]; });
  must(box[0] < 612 && box[0] > 100, 'the chart begins on the first screen (its top at ' + Math.round(box[0]) + ' of 612)');
  must(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'nothing is wider than the screen at 390');
  must((await p.$$eval('#places button[aria-pressed="true"]', x => x.map(y => y.textContent).join('|'))) === 'All stations' && (await p.$eval('#more', s => s.value)) === 'all', 'it opens on all stations');
  must((await say('#say')) === sentence('All ' + N.QUAL + ' stations', true, 'all', 'r31', false) && (await say('#say')).includes('the warmest day is ' + N.ALL_R31_DATE + ','), 'the opening sentence, by a month\'s mean: ' + await say('#say'));
  must((await p.$$eval('#ways button[aria-pressed="true"]', x => x.map(y => y.getAttribute('data-how')).join())) === 'r31', 'it opens on a month\'s running mean');
  must((await say('#probe')) === 'Tap or move over the chart to read a day.' && (await say('#dotsay')) === 'No dot is chosen yet.', 'the two lines that wait for a tap');
  must(await p.$$eval('#chart text', t => t.every(x => { const b = x.getBBox(); return b.x >= 0 && b.x + b.width <= 390; })), 'no word of the chart is cut at its edge');
  must((await p.$$eval('#chart path.raw, #chart path.smooth, #chart rect.band, #chart line.sun, #chart line.ext', x => x.length)) === 5 && (await say('#extlab')) === date(171 + check.all.r31[0]), 'the chart has its two curves, the band, the longest day and the warmest day with its date');
  // ---- every curve, the way fixed beforehand; then six curves by all four ways, summer and winter
  must((await p.$$eval('#more option', o => o.length)) === curves.length && curves.length === 43, 'the list holds every curve');
  for (const c of curves) { await p.selectOption('#more', c.key); must((await say('#say')) === sentence(c.name, c.mean, c.key, 'r31', false), c.name + ' by a month\'s mean: ' + await say('#say')); }
  for (const key of ['all', 'low', '02115', '05792', '01420', '03379']) {
    const c = curves.find(x => x.key === key);
    if (['02115', '05792', '01420', '03379', 'all'].includes(key)) await p.tap('#places button[data-key="' + key + '"]'); else await p.selectOption('#more', key);
    for (const view of ['year', 'summer', 'winter']) {
      await p.tap('#views button[data-view="' + view + '"]');
      const months = await p.$$eval('#chart text', t => t.filter(x => /^[A-Z][a-z]{0,2}$/.test(x.textContent)).map(x => [+x.getAttribute('x'), x.textContent]).sort((a, b) => a[0] - b[0]).map(x => x[1]).join(' '));          // from left to right
      must(await p.$$eval('#chart text', t => t.every(x => { const b = x.getBBox(); return b.x >= 0 && b.x + b.width <= 390; })), c.name + ', ' + view + ': no word of the chart is cut at its edge');
      must(months === (view === 'year' ? 'J F M A M J J A S O N D' : view === 'summer' ? 'Jun Jul Aug Sep' : 'Nov Dec Jan Feb Mar'), c.name + ', the months under the ' + view + ': ' + months);
      for (const how of ['w2', 'w3', 'r31', 'r5']) {
        await p.tap('#ways button[data-how="' + how + '"]');
        must((await say('#say')) === sentence(c.name, c.mean, key, how, view === 'winter'), c.name + ', ' + view + ', ' + how + ': ' + await say('#say'));
        const ref = await p.$$eval('#refline, #reflab', x => x.map(y => y.textContent));          // the faint mark of the month's-mean day: there with every other smoothing, absent with the month's mean itself
        must(how === 'r31' ? ref.length === 0 : (ref.length === 2 && ref[1] === 'month’s mean: ' + date((view === 'winter' ? 354 : 171) + check[key].r31[view === 'winter' ? 1 : 0])), c.name + ', ' + view + ', ' + how + ': the mark of the month\'s-mean day: ' + ref.join('|'));
        // a name never stands on a chart's line: the page's own boxes of the two labels are held against points along both curves
        const onLine = await p.evaluate(() => { const bad = []; const paths = [...document.querySelectorAll('#chart path.raw, #chart path.smooth')];
          for (const id of ['reflab', 'extlab']) { const e = document.getElementById(id); if (!e) continue; const b = e.getBBox();
            for (const q of paths) { const n = q.getTotalLength(); for (let k = 0; k <= 600; k++) { const pt = q.getPointAtLength(n * k / 600); if (pt.x > b.x - 1 && pt.x < b.x + b.width + 1 && pt.y > b.y - 1 && pt.y < b.y + b.height + 1) { bad.push(id); break; } } } }
          return bad.join(','); });
        must(onLine === '', c.name + ', ' + view + ', ' + how + ': no label stands on a curve' + (onLine ? ' (on a curve: ' + onLine + ')' : ''));
        must((await p.$$eval('#ways button[aria-pressed="true"]', x => x.map(y => y.getAttribute('data-how')).join())) === how && (await p.$$eval('#views button[aria-pressed="true"]', x => x.map(y => y.getAttribute('data-view')).join())) === view, 'the pressed buttons say ' + how + ' and ' + view);
      }
    }
  }
  // the warmest day does move with the way, as the page promises
  const h = check['02115']; must(date(171 + h.w2[0]) !== date(171 + h.r5[0]) || date(171 + h.w2[0]) !== date(171 + h.r31[0]), 'Helgoland\'s warmest day is not the same by every way');
  // ---- reading a day off the chart: a tap reads it
  await p.tap('#places button[data-key="all"]'); await p.tap('#views button[data-view="year"]'); await p.tap('#ways button[data-how="w2"]');
  const hb = await p.$eval('#hit', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
  await p.touchscreen.tap(hb[0] + hb[2] / 2, hb[1] + hb[3] / 2);
  const rawAll = await p.evaluate(() => window.DATA.curves.find(c => c.key === 'all').curve[182]);          // the middle of the chart's 365 days is day 182, 2 July
  must((await say('#probe')).indexOf('2 July: ' + (rawAll / 100).toFixed(1) + ' degrees on that day, averaged over 1991 to 2020; the smoothed curve has ') === 0 && /has -?\d+\.\d\.$/.test(await say('#probe')), 'a tap in the middle of the chart reads 2 July and that day\'s mean: ' + await say('#probe'));
  must((await p.$eval('#cross', e => e.getAttribute('visibility'))) === 'visible', 'the tapped day is marked');
  // ---- the row of dots
  must((await p.$$eval('#dots circle.dot', x => x.length)) === +N.QUAL, 'a dot for every station');
  const rows = await p.$$eval('#dots text.rowlab', x => x.map(y => y.textContent));
  must(rows.length === 5 && rows[0] === 'Small islands: ' + N.ISL && rows[1].indexOf('Other stations north of 53° N: ') === 0 && rows[2] === 'Inland, under 300 m: ' + N.LOW && rows[4] === 'Summits (over 1,100 m): ' + N.SUMM && rows.map(r => +r.split(': ')[1]).reduce((a, c) => a + c, 0) === +N.QUAL, 'the five rows and their numbers add up to all stations: ' + rows.join(' | '));
  must((await p.$$eval('#dots text.dotlab', x => x.map(y => y.textContent).sort().join())) === 'Helgoland,Zugspitze', 'Helgoland and the Zugspitze are named on the row');
  const hidden = await p.evaluate(() => { const labs = [...document.querySelectorAll('#dots text.dotlab')].map(t => t.getBBox()); return [...document.querySelectorAll('#dots circle.dot')].filter(c => { const x = +c.getAttribute('cx'), y = +c.getAttribute('cy'); return labs.some(b => x > b.x - 2.3 && x < b.x + b.width + 2.3 && y > b.y - 2.3 && y < b.y + b.height + 2.3); }).map(c => window.DATA.stations[+c.getAttribute('data-i')][0]); });
  must(hidden.length === 0, 'no dot lies under a name on the row: ' + hidden.join(', '));
  must((await say('#p-dots')).includes('can draw the year of ' + N.PAGE_STATIONS + ' of the stations') && curves.filter(c => !c.mean).length === +N.PAGE_STATIONS && curves.length === +N.PAGE_CURVES, 'the page says how many stations the chart can draw, and holds that many');
  must(await p.$$eval('#dots text', t => t.every(x => { const b = x.getBBox(); return b.x >= 0 && b.x + b.width <= 390; })), 'no word of the row of dots is cut at its edge');
  const ends = await p.evaluate(() => { const c = [...document.querySelectorAll('#dots circle.dot')].map(x => [+x.getAttribute('cx'), window.DATA.stations[+x.getAttribute('data-i')][0]]).sort((a, b) => a[0] - b[0]); return [c[0][1], c[c.length - 1][1]]; });
  must(ends[0] === N.S_MIN_NAME && ends[1] === 'Helgoland', 'the dot furthest left is the earliest station\'s and the dot furthest right Helgoland\'s: ' + ends.join(', '));
  const dot = await p.evaluate(() => { const i = window.DATA.stations.findIndex(s => s[0] === 'Helgoland'); const c = document.querySelector('#dots circle.dot[data-i="' + i + '"]').getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
  await p.evaluate(() => document.getElementById('dots').scrollIntoView()); const dot2 = await p.evaluate(() => { const i = window.DATA.stations.findIndex(s => s[0] === 'Helgoland'); const c = document.querySelector('#dots circle.dot[data-i="' + i + '"]').getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
  await p.touchscreen.tap(dot2[0], dot2[1]);
  must((await say('#dotsay')) === 'Helgoland (4 m, a small island): by a curve of two waves its year tops on ' + N.HEL_DATE + ', ' + whole(+N.HEL_S, 171) + ' after the longest day, and is lowest on ' + N.HEL_W_DATE + ', ' + whole(check['02115'].w2[1], 354) + ' after the shortest. Its year is now drawn in the chart above, where another smoothing may name another day.', 'a tap on Helgoland\'s dot names it, with the write-up\'s dates: ' + await say('#dotsay'));
  must((await say('#say')).indexOf('Helgoland, smoothed by') === 0 && (await p.$eval('#more', s => s.value)) === '02115', 'and its year is drawn above');
  await p.evaluate(() => window.HotPage.selectByName('Zehdenick'));
  must(/^Zehdenick \(51 m, inland and low\): by a curve of two waves its year tops on \d+ July, \d+ days after the longest day, and is lowest on \d+ January, \d+ days after the shortest\.$/.test(await say('#dotsay')), 'a station without a curve on the page is named without the last sentence: ' + await say('#dotsay'));
  // ---- the words and figures of the page
  const body = await p.evaluate(() => [...document.body.children].filter(e => e.tagName !== 'SCRIPT').map(e => e.textContent).join(' ').replace(/\s+/g, ' '));          // the words a visitor can read, not the script's
  must(!body.includes('@@') && !body.includes('TO-COME') && !body.includes('undefined') && !body.includes('NaN'), 'no gap, no unwritten part, no "undefined" in the page\'s words');
  must((await say('#p-flat')).includes('highest for ' + N.ALLTOP_N + ' days, from ' + N.ALLTOP_FROM + ' to ' + N.ALLTOP_TO) && (await say('#p-flat')).includes('its warmest day is ' + N.B91_RUN_FIRST + ' to ' + N.B91_RUN_LAST) && (await say('#p-early')).includes('its top is on ' + N.ALL_W2_DATE) && (await say('#p-early')).includes('by ' + N.ST_ASYM_LO + ' to ' + N.ST_ASYM_HI + ' degrees'), 'the paragraphs on the top and on the early curve have the write-up\'s figures');
  must(check.all.top.r31[0] === +N.ALLTOP_N && date(171 + check.all.top.r31[1]) === N.ALLTOP_FROM && date(171 + check.all.top.r31[2]) === N.ALLTOP_TO && date(171 + check.all.w2[0]) === N.ALL_W2_DATE, 'and those figures are what the page\'s own chart shows for all stations');
  const pisl = await say('#p-isl'), psum = await say('#p-summ');
  must(pisl.includes('comes ' + N.L4_MORE1 + ' days after that of the low stations inland (a month’s running mean says ' + N.S_ISL_R31 + ')') && pisl.includes('are only ' + N.L6_MORE1 + ' days later in summer (a month’s mean says ' + N.S_SUMM_R31 + '), but their coldest day comes ' + N.W_SUMM_D_W21 + ' days after the lowlands’ (a month’s mean: ' + N.W_SUMM_R31 + ')'), 'the paragraph on islands and summits gives each difference by two waves with the month\'s mean beside it, in the write-up\'s figures');
  must(psum.includes('lateness stayed between ' + N.C_ISL_S_W2_LO + ' and ' + N.C_ISL_S_W2_HI + ' days in 95 of every 100 of them') && psum.includes('from nothing to ' + N.R31_ISL_HI + ' days') && psum.includes('from ' + N.R31_SUMM_W_EARLY + ' days early to ' + N.R31_SUMM_W_HI + ' late') && psum.includes(N.A91_WEEK15 + ' of 400 such draws') && psum.includes('in summer between ' + N.C_SUMM_S_W2_LO + ' and ' + N.C_SUMM_S_W2_HI) && psum.includes('in winter between ' + N.C_SUMM_W_W2_LO + ' and ' + N.C_SUMM_W_W2_HI) && (await say('#p-cold')).includes('between ' + N.B91_BOT_FIRST + ' and ' + N.B91_BOT_LAST + ' in 1991 to 2020, and between ' + N.B61_BOT_FIRST + ' and ' + N.B61_BOT_LAST), 'the paragraphs on how sure and on the coldest day have the write-up\'s figures');
  const gaps = Object.keys(check).filter(k => /^\d{5}$/.test(k)).map(k => check[k].r31[0] - check[k].w2[0]); must(Math.min(...gaps) > 0, 'on every station of the page a month\'s mean tops later than two waves');
  // the page's own Helgoland by two waves is the write-up's
  must(date(171 + check['02115'].w2[0]) === N.HEL_DATE && date(171 + check['05792'].w2[0]) === N.ZUG_DATE && date(354 + check['05792'].w2[1]) === N.ZUG_W_DATE && date(171 + check['05792'].r31[0]) === N.ZUG_R31_DATE && date(171 + check['02115'].r31[0]) === N.HEL_R31_DATE, 'the page\'s dates for Helgoland and the Zugspitze are the write-up\'s');
  // ---- the folds
  const folds = await p.$$eval('details', d => d.map(x => x.id).join(' ')); must(folds === words.folds.join(' ') && words.folds.length === 8, 'the eight folds: ' + folds);
  must(await p.$$eval('details', d => d.every(x => !x.open)), 'the folds are shut at first');
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  must(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'with every fold open nothing is wider than the screen');
  must(await p.$$eval('.tw', t => t.length >= 4 && t.every(x => getComputedStyle(x).overflowX === 'auto')), 'the tables can be pushed sideways inside their own frames');
  const fw = await say('#f-ways'); must(fw.includes('two waves (fixed beforehand)') && fw.includes('the yearly wave alone') && fw.includes(N.B91_RUN_LAST) && fw.includes(N.C_ISL_S_W1 + ' days (' + N.C_ISL_S_W1_LO + ' to ' + N.C_ISL_S_W1_HI) && fw.includes(N.A91_R31 + ' of the draws (for 1961 to 1990, in ' + N.A61_R31 + ' of 400)') && fw.includes(N.GAP_MED1 + ' days after the two-wave top at the middle station, and ' + N.GAP_MIN + ' days after on Helgoland') && Math.abs(check['02115'].r31[0] - check['02115'].w2[0] - (+N.GAP_MIN)) < 0.06, 'the fold of the eight ways has its three tables and the draws');
  must(await p.$$eval('.tw', t => t.every(x => x.scrollWidth <= x.clientWidth + 1)), 'no table is wider than its frame on a phone: every column can be seen without pushing: ' + (await p.$$eval('.tw', t => t.map(x => x.scrollWidth + '/' + x.clientWidth).join(' '))));
  const fs_ = await say('#f-sheet'); must(fs_.includes(N.HELD + ' held and ' + N.FAILED + ' failed') && (fs_.match(/HELD|FAILED/g) || []).length === 14, 'the score with its fourteen lines');
  for (const id of words.folds) must((await say('#' + id)).replace(/[“”‘’]/g, '"').includes(words.first[id].replace(/[“”‘’]/g, '"')), 'the fold ' + id + ' begins as its source does');
  // ---- buttons a thumb can hit; links that lead somewhere
  must(await p.$$eval('button, select', x => x.every(y => y.getBoundingClientRect().height >= 43.5)), 'every button and the list are 44 px high or more');
  const hrefs = await p.$$eval('a[href]', a => a.map(x => x.getAttribute('href')));
  must(hrefs.length >= 1 && hrefs.every(h => /^https?:/.test(h) || (h !== './' && !/\/$/.test(h) && fs.existsSync(path.resolve(path.dirname(process.argv[2]), h)))), 'every link of the page leads to a file of the folder, none to a folder: ' + hrefs.join(' '));
  // ---- narrower, and dark
  const p2 = await (await b.newContext({ viewport: { width: 320, height: 640 }, hasTouch: true, isMobile: true })).newPage(); await p2.goto(file); await p2.waitForFunction(() => window.HotPage);
  await p2.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
  must(await p2.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'nothing is wider than a screen of 320');
  const p3 = await (await b.newContext({ viewport: { width: 390, height: 844 }, colorScheme: 'dark' })).newPage(); const e3 = []; p3.on('pageerror', e => e3.push(String(e))); await p3.goto(file); await p3.waitForFunction(() => window.HotPage);
  const dark = await p3.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('#chart path.smooth')).stroke]);
  must(dark[0] === 'rgb(26, 26, 25)' && dark[1] === 'rgb(57, 135, 229)' && e3.length === 0, 'in the dark the page has its dark ground and its dark-mode blue: ' + dark.join(' '));
  must(errs.length === 0, 'no page error' + (errs.length ? ': ' + errs.join(' ;; ') : ''));
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
