// shot-chomp.js PAGE.html : the built page driven as a phone (390 wide), a dark phone and a desk, and held against the
// census (../census.tsv, by way of page/data.js) and the page's own solver (page/core.js).  What the page SHOWS is asked of the page.
// Prints "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const vm = require('vm');
const file = path.resolve(process.argv[2]); const U = path.dirname(file) + '/';
const core = require(U + 'page/core.js');
const sandbox = {}; vm.runInNewContext(fs.readFileSync(U + 'page/data.js', 'utf8') + '\nthis.DATA = DATA;', sandbox); const DATA = sandbox.DATA;
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
const bitesOf = a => DATA.rows[a].bites.split(';').map(s => s.split('/').map(x => x.split(',').map(Number)));
const where = (i, j) => 'row ' + (i + 1) + ', column ' + (j + 1);
const BARS = [[3, 5], [4, 7], [5, 8], [6, 13], [8, 10]];
(async () => {
  const br = await chromium.launch();
  const open = async (opts) => { const ctx = await br.newContext(opts); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto('file://' + file); await p.waitForFunction(() => window.ChompPage && document.getElementById('bar').children.length > 0); return { ctx, p, errs }; };
  const PHONE = { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 };
  const txt = (p, id) => p.evaluate(i => document.getElementById(i).textContent, id);
  const sq = (i, j) => '#bar .sq[data-i="' + i + '"][data-j="' + j + '"]';
  const tapSel = async (p, sel) => { await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(60); await p.tap(sel); };
  const pos = p => p.evaluate(() => window.ChompPage.st.pos.slice());
  const turn = p => p.evaluate(() => window.ChompPage.st.turn);
  const waitTurn = async p => { await p.waitForFunction(() => window.ChompPage.st.turn !== 'machine'); await p.waitForTimeout(60); };

  // ---------- a phone ----------
  let { ctx, p, errs } = await open(PHONE);
  must(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'the page is no wider than the phone');
  must(await p.evaluate(() => document.getElementById('say').getBoundingClientRect().bottom <= 612), 'the bar and the line under it end within the first 612 px');
  must(await p.evaluate(() => document.getElementById('bar').children.length) === 28, 'the first bar has 4 by 7 squares');
  must(await p.evaluate(() => { const s = document.querySelector('#bar .sq.poison'); return s && s.getAttribute('data-i') === '0' && s.getAttribute('data-j') === '0'; }), 'the poison is the top left square');
  must((await txt(p, 'say')) === 'Your bite: tap any square but the poison. It takes that square and everything to its right and below.', 'the page asks for a bite');
  // the poison cannot be bitten
  await tapSel(p, sq(0, 0));
  must((await txt(p, 'say')).indexOf('That is the poisoned square') === 0 && (await pos(p)).join() === '7,7,7,7', 'a tap on the poison takes nothing and says why');
  // every bar: the page's solver gives the census's winning first bites; the button shows them
  for (const [a, b] of BARS) {
    await tapSel(p, '#sizes button[data-a="' + a + '"][data-b="' + b + '"]');
    must(await p.evaluate(() => document.getElementById('bar').children.length) === a * b, a + ' by ' + b + ': the bar has ' + (a * b) + ' squares');
    const census = bitesOf(a)[b - DATA.rows[a].from].map(c => (c[0] - 1) + ',' + (c[1] - 1)).sort();
    await tapSel(p, '#showwin');
    const shown = (await p.$$eval('#bar .sq.win', s => s.map(e => e.getAttribute('data-i') + ',' + e.getAttribute('data-j')))).sort();
    must(shown.join(' ') === census.join(' '), a + ' by ' + b + ': the squares the page marks as winning first bites are the census\'s (' + census.join(' ') + '; page: ' + shown.join(' ') + ')');
    const say = await txt(p, 'say');
    must(say.indexOf('On the ' + a + ' by ' + b + ' bar ' + (census.length === 1 ? 'one first bite wins' : census.length + ' first bites win') + ' out of ' + (a * b - 1) + ': ') === 0 &&
      census.every(c => say.indexOf(where(+c.split(',')[0], +c.split(',')[1])) > 0), a + ' by ' + b + ': the line names them');
    must(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), a + ' by ' + b + ': the page is no wider than the phone');
    must(await p.evaluate(() => { const r = document.querySelector('#bar .sq').getBoundingClientRect(); return r.width >= 22 && Math.abs(r.width - r.height) < 1; }), a + ' by ' + b + ': the squares are square and at least 22 px');
  }
  // a game won: on the 8 by 10 bar bite a winning square each time
  await tapSel(p, '#sizes button[data-a="8"][data-b="10"]');
  let first = true, turns = 0;
  while ((await turn(p)) === 'you' && turns < 80) {
    const w = await p.evaluate(() => window.ChompCore.winningBites(window.ChompPage.st.box, window.ChompPage.st.pos));
    must(w.length > 0, 'won game, turn ' + (turns + 1) + ': a winning bite exists for the visitor');
    if (!w.length) break;
    await tapSel(p, sq(w[0][0], w[0][1]));
    if (first) { must(/^You bit at row \d+, column \d+: a winning first bite\./.test(await txt(p, 'say')), 'a winning first bite is called winning, and the line names the bite'); first = false; }
    await waitTurn(p); turns++;
  }
  must((await turn(p)) === 'over' && (await txt(p, 'say')) === 'Only the poison is left, and the page must take it. You win.' && (await pos(p)).join() === '1,0,0,0,0,0,0,0', 'the won game ends with the poison left for the machine (' + turns + ' bites of the visitor)');
  // a game lost: bite the last square of the last row each time
  await tapSel(p, '#again');
  first = true; turns = 0;
  while ((await turn(p)) === 'you' && turns < 80) {
    const ps = await pos(p); let i = ps.length - 1; while (ps[i] === 0) i--;
    if (i === 0 && ps[0] === 1) break;
    await tapSel(p, sq(i, ps[i] - 1));
    if (first) { const s = await txt(p, 'say'); must(/^You bit at row \d+, column \d+: not a winning first bite\./.test(s), 'a losing first bite is called losing'); first = false; }
    await waitTurn(p); turns++;
  }
  must((await turn(p)) === 'over' && /^The page bit at row \d+, column \d+\. Only the poison is left, and you must take it\. The page wins\.$/.test(await txt(p, 'say')), 'the lost game ends with the poison left for the visitor');
  must(await p.evaluate(() => document.querySelectorAll('#bar .sq:not(.gone)').length) === 1, 'at the end one square is left on the bar');
  // the machine never moves when it is the visitor's turn, and "Start again" gives a whole bar
  await tapSel(p, '#again');
  must((await pos(p)).join() === '10,10,10,10,10,10,10,10' && (await turn(p)) === 'you', '"Start again" gives the whole bar back');
  // "That let me in": a winning first bite, then a bite that throws it away
  { const w = await p.evaluate(() => window.ChompCore.winningBites(window.ChompPage.st.box, window.ChompPage.st.pos));
    await tapSel(p, sq(w[0][0], w[0][1])); await waitTurn(p);
    const lose = await p.evaluate(() => { const C = window.ChompCore, st = window.ChompPage.st; for (let i = st.pos.length - 1; i >= 0; i--) for (let j = st.pos[i] - 1; j >= 0; j--) { if (i === 0 && j === 0) continue; const q = C.bite(st.pos, i, j); if (C.squares(q) > 1 && !C.isLost(st.box, q)) return [i, j]; } return null; });
    must(lose !== null, 'a bite that throws the win away exists');
    if (lose) { await tapSel(p, sq(lose[0], lose[1])); must((await txt(p, 'say')).indexOf('That let the page in') > 0, 'a bite that throws the win away is named'); await waitTurn(p); } }

  // the small drawing beside the reason for the staircase marks the census's two winning bites of the 8 by 10 bar
  { const census = bitesOf(8)[10 - DATA.rows[8].from].map(c => (c[0] - 1) + ',' + (c[1] - 1)).sort().join(' ');
    const drawn = (await p.$$eval('#stairpic rect.sw', s => s.map(e => e.getAttribute('data-i') + ',' + e.getAttribute('data-j')))).sort().join(' ');
    must(drawn === census && census === '3,8 4,5' && (await p.$$eval('#stairpic rect', s => s.length)) === 80 && (await p.$$eval('#stairpic rect.sp', s => s.map(e => e.getAttribute('data-i') + ',' + e.getAttribute('data-j')).join())) === '0,0', 'the small drawing of the 8 by 10 bar marks its two winning first bites and the poison (' + drawn + ')'); }
  // ---------- the picture of the rows ----------
  const keys = Object.keys(DATA.rows).map(Number).sort((x, y) => x - y);
  must((await p.$$eval('#rowsel button', s => s.map(e => e.textContent))).join() === keys.join(), 'a button for every number of rows in the data (' + keys.join(' ') + ')');
  const lit = p => p.$$eval('#lanes rect.lit', s => s.map(e => ({ x: +e.getAttribute('x'), y: +e.getAttribute('y'), multi: e.classList.contains('multi'), fill: getComputedStyle(e).fill })));
  const sharesSay = a => { const arr = bitesOf(a), per = {}; let multi = 0; arr.forEach(c => { if (c.length > 1) multi++; c.forEach(x => { per[x[0]] = (per[x[0]] || 0) + 1; }); });
    const parts = []; for (let i = 2; i <= a; i++) parts.push('row ' + i + ' on ' + (per[i] || 0));
    return 'Of the ' + arr.length + ' bars of ' + a + ' rows from ' + DATA.rows[a].from + ' to ' + DATA.rows[a].to + ' columns, ' + (multi === 0 ? 'every one has exactly one winning first bite' : (arr.length - multi) + ' have exactly one winning first bite and ' + multi + ' have more') + '. Counted in bars, ' + (multi ? 'a winning bite' : 'the winning bite') + ' lies in ' + parts.join(', ') + (multi ? ' (a bar with two is counted in two rows).' : '.'); };
  const describe = (a, b) => { const c = bitesOf(a)[b - DATA.rows[a].from], names = c.map(x => 'row ' + x[0] + ', column ' + x[1]);
    return 'A bar of ' + a + ' rows and ' + b + ' columns: ' + (c.length === 1 ? 'one winning first bite' : c.length === 2 ? 'two winning first bites' : c.length === 3 ? 'three winning first bites' : c.length + ' winning first bites') + ', at ' + (names.length === 3 ? names[0] + '; ' + names[1] + '; and ' + names[2] : names.join(' and ')) + '.'; };
  for (const a of keys) {
    await tapSel(p, '#rowsel button[data-a="' + a + '"]');
    must((await txt(p, 'shares')) === sharesSay(a), a + ' rows: the line of counts is the census\'s');
    const arr = bitesOf(a), info = DATA.rows[a], W = Math.min(40, arr.length);
    const want = arr.slice(0, W).reduce((s, c) => s + c.length, 0), l = await lit(p);
    must(l.length === want && l.filter(r => r.multi).length === arr.slice(0, W).filter(c => c.length > 1).reduce((s, c) => s + c.length, 0), a + ' rows: the first window shows ' + want + ' lit marks, those of bars with more than one in the second colour');
    const mb = await p.$$eval('#multibtns button', s => s.map(e => e.textContent));
    must(mb.join('|') === DATA.multi.filter(m => m[0] === a).map(m => a + ' by ' + m[1]).join('|'), a + ' rows: a button for each bar with more than one (' + mb.length + ')');
    must(await p.evaluate(() => { const s = document.getElementById('lanes'), vb = s.viewBox.baseVal; return Array.from(s.querySelectorAll('text')).every(t => { const r = t.getBBox(); return r.x >= -0.5 && r.x + r.width <= vb.width + 0.5 && r.y >= -0.5 && r.y + r.height <= vb.height + 0.5; }); }), a + ' rows: every word of the picture lies inside it');
    must((await txt(p, 'window')) === 'Shown: the bars ' + info.from + ' to ' + (info.from + W - 1) + ' columns wide, of ' + info.from + ' to ' + info.to + '.', a + ' rows: the line under the picture names the window');
  }
  // every bar with more than one: its button brings it into the window and the line reads it
  for (const m of DATA.multi) {
    await tapSel(p, '#rowsel button[data-a="' + m[0] + '"]');
    await tapSel(p, '#multibtns button[data-b="' + m[1] + '"]');
    const r = await txt(p, 'readout');
    must(r === describe(m[0], m[1]), m[0] + ' by ' + m[1] + ': the line reads the census\'s bites (' + r + ')');
    must(await p.evaluate(() => document.querySelectorAll('#lanes rect.selcol').length) === 1 && (await p.$$eval('#lanes text.multimark', s => s.map(e => e.textContent))).indexOf(String(m[3].split(' ').length)) >= 0, m[0] + ' by ' + m[1] + ': the column is framed and carries its number');
  }
  // five rows: one lit mark in every column of every window; the arrows and a tap on a column
  await tapSel(p, '#rowsel button[data-a="5"]');
  { const info = DATA.rows[5]; let ok = true;
    let windows = 0, lastWindow = '';
    for (let k = 0; k < 40; k++) {
      const l = await lit(p); const xs = new Set(l.map(r => r.x.toFixed(2)));
      if (l.length !== 40 || xs.size !== 40 || l.some(r => r.multi)) ok = false;
      windows++; lastWindow = await txt(p, 'window');
      if (await p.$eval('#pagenext', b => b.disabled)) break;
      await tapSel(p, '#pagenext');
    }
    must(ok && windows === Math.ceil((info.to - info.from + 1) / 40) && lastWindow === 'Shown: the bars ' + (info.to - 39) + ' to ' + info.to + ' columns wide, of ' + info.from + ' to ' + info.to + '.', 'five rows: paging through all ' + windows + ' windows of 40 bars, each shows 40 lit marks in 40 different places, none in the second colour, and the last window ends at the widest bar');
    await tapSel(p, '#pageprev'); must(!(await p.$eval('#pagenext', b => b.disabled)) && (await txt(p, 'window')) === 'Shown: the bars ' + (info.to - 79) + ' to ' + (info.to - 40) + ' columns wide, of ' + info.from + ' to ' + info.to + '.', 'the button for narrower bars goes back one window'); }
  await p.evaluate(() => window.ChompPage.select(213));
  must((await txt(p, 'readout')) === describe(5, 213), 'five rows, 213 columns: the line reads the census\'s bite');
  await tapSel(p, '#next');
  must((await txt(p, 'readout')) === describe(5, 214), 'the right arrow goes one column wider');
  await tapSel(p, '#prev'); await tapSel(p, '#prev');
  must((await txt(p, 'readout')) === describe(5, 212), 'the left arrow goes one column narrower');
  { const hit = await p.evaluate(() => { const h = document.querySelector('#lanes rect.hit[data-b="200"]'); h.scrollIntoView({ block: 'center' }); const r = h.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; });
    await p.waitForTimeout(60); await p.touchscreen.tap(hit[0], hit[1]);
    must((await txt(p, 'readout')) === describe(5, 200), 'a finger on a column of the picture reads that bar'); }
  must(errs.length === 0, 'the phone: no error of the page (' + errs.join(' ;; ') + ')');
  const lightFill = (await lit(p))[0].fill;
  await ctx.close();

  // ---------- a dark phone ----------
  ({ ctx, p, errs } = await open(Object.assign({ colorScheme: 'dark' }, PHONE)));
  await tapSel(p, '#rowsel button[data-a="6"]'); await tapSel(p, '#multibtns button');
  { const l = await lit(p); const one = l.find(r => !r.multi), more = l.find(r => r.multi);
    must(one && more && one.fill === 'rgb(57, 135, 229)' && more.fill === 'rgb(217, 89, 38)' && lightFill === 'rgb(42, 120, 214)', 'the two colours of the picture are the validated ones, light and dark');
    must(await p.evaluate(() => getComputedStyle(document.body).backgroundColor) === 'rgb(26, 26, 25)', 'the dark phone has the dark surface'); }
  must(errs.length === 0, 'the dark phone: no error of the page');
  await ctx.close();

  // ---------- a desk ----------
  ({ ctx, p, errs } = await open({ viewport: { width: 1280, height: 800 } }));
  must(await p.evaluate(() => document.getElementById('bar').getBoundingClientRect().width <= 680), 'on a desk the bar keeps to the column of text');
  await p.hover(sq(2, 3));
  must(await p.evaluate(() => document.querySelectorAll('#bar .sq.would').length) === 8, 'a mouse over row 3, column 4 of the 4 by 7 bar lights the 8 squares the bite would take');
  await p.click(sq(2, 3));
  must(/: a winning first bite\./.test(await txt(p, 'say')), 'a click bites');
  must(errs.length === 0, 'the desk: no error of the page');
  await ctx.close();
  await br.close();
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
})();
