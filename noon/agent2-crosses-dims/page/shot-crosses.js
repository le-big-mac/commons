// node shot-crosses.js PAGE.html : the page driven as a phone and held against page-check.json (what the page must count and mark after
// lists of taps, reckoned in Python by a second hand) and ../numbers.json.  Prints one line an assertion and "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const B = __dirname + path.sep, U = B + '..' + path.sep;
const K = JSON.parse(fs.readFileSync(B + 'page-check.json', 'utf8')), N = JSON.parse(fs.readFileSync(U + 'numbers.json', 'utf8')).N, W = JSON.parse(fs.readFileSync(B + 'points-words.json', 'utf8'));
const NONE = 'No cross yet. Tap a cell to put the centre of a cross there; tap it again to take the cross away.';
const line = (what, c) => c.once + ' of ' + what + ' ' + (c.once === 1 ? 'is' : 'are') + ' in exactly one cross, ' + c.more + ' in two or more, ' + c.none + ' in none.';
const SIDE = { n: 'j-n', s: 'j-s', w: 'j-w', e: 'j-e' }, ARROW = { beam: { before: '◂', after: '▸' }, slab: { before: '▾', after: '▴' } };
(async () => {
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) bad++; console.log((ok ? 'ok: ' : 'FAILED: ') + what); };
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForFunction(() => window.CrossesPage && document.getElementById('say-slab').textContent.length > 10, null, { timeout: 15000 });
  const say = sel => p.$eval(sel, h => h.textContent.replace(/\s+/g, ' ').trim());
  const tap = async id => { const h = await p.$('[id="' + id + '"]'); await h.scrollIntoViewIfNeeded(); await h.tap(); };
  const cells = name => p.$$eval('#board-' + name + ' button', x => x.map(y => ({ id: y.id, cls: y.className.split(' ').sort().join(' '), text: y.textContent, pressed: y.getAttribute('aria-pressed'), label: y.getAttribute('aria-label'), dn: y.getAttribute('data-n') })));
  const has = (c, w) => (' ' + c.cls + ' ').includes(' ' + w + ' ');
  const narrow = () => p.evaluate(() => document.documentElement.scrollWidth <= 390 && window.innerWidth === 390);
  // the marks of the cells that are in exactly one cross, against the Python ones: a thick side, or an arrow to the slice or layer before or after
  const marksOk = (name, cs, marks) => cs.every(c => {
    const m = marks[c.id], sides = ['j-n', 'j-s', 'j-w', 'j-e', 'a-before', 'a-after'].filter(w => has(c, w));
    if (!m) return sides.length === 0;
    if (SIDE[m]) return sides.length === 1 && sides[0] === SIDE[m] && c.text === '';
    return sides.length === 1 && sides[0] === 'a-' + m && c.text === ARROW[name][m];
  });
  // ---- the first screen
  const box = await p.evaluate(() => { const r = id => { const e = document.getElementById(id).getBoundingClientRect(); return [e.top, e.bottom]; }; return { lead: r('lead'), board: r('board-beam'), say: r('say-beam') }; });
  must(box.lead[0] >= 0 && box.board[1] <= 612 && box.say[0] < 612, 'the first board and the start of its sentence stand within the first 612 px of a phone\'s screen');
  must(await narrow(), 'the page is no wider than the phone');
  must((await say('#lead')) === 'A cross is a cell with the cells that touch its faces. One or two layers of cells can be filled with crosses, every cell in exactly one; three layers or more never can, in any number of dimensions. The “never” is proved here by two AIs, Noon and Yonder; no person has checked it.', 'the lead says what a cross is, what can and what cannot be filled, which half is proved here and by whom, and that no person has checked it');
  // ---- the two boards as built
  let bc = await cells('beam'), sc = await cells('slab');
  must(bc.length === K.board1.cells && (await p.$$eval('#board-beam .grid', x => x.map(y => y.children.length).join(','))) === '9,9,9' && bc.every(c => !has(c, 'ring')), 'the bar has three slices of nine cells, all to be covered');
  const per = await p.$$eval('#board-slab .grid', x => x.map(y => [y.children.length, [...y.children].filter(z => !z.classList.contains('ring')).length]));
  must(sc.length === K.board2.board && sc.filter(c => !has(c, 'ring')).length === K.board2.need && [1, 2, 3].every(z => per[3 - z][0] === K.layers[z].board && per[3 - z][1] === K.layers[z].need), 'the three layers have ' + [1, 2, 3].map(z => K.layers[z].board).join(', ') + ' cells, of which ' + [1, 2, 3].map(z => K.layers[z].need).join(', ') + ' are to be covered: ' + K.board2.need + ' of ' + K.board2.board);
  must((await say('#say-beam')) === NONE && (await say('#say-slab')) === NONE && bc.concat(sc).every(c => c.text === '' && c.pressed === 'false'), 'at the start both boards are empty and say how to begin');
  must((await p.$$eval('#board-beam .cap, #board-slab .cap', x => x.map(y => y.textContent).join('|'))) === 'slice 1|slice 2|slice 3|top layer|middle layer|bottom layer', 'the slices are named, and the layers are drawn and named as they lie, the top one first');
  const pos = await p.evaluate(() => { const r = id => { const e = document.getElementById(id).getBoundingClientRect(); return [e.top + window.scrollY, e.bottom + window.scrollY]; }; return { say: r('say-slab'), tools: r('clear-slab'), board: r('board-slab'), key: r('l-slab') }; });
  must(pos.say[1] <= pos.board[0] && pos.tools[1] <= pos.board[0] && pos.key[0] >= pos.board[1], 'the sentence and the buttons of the tall second board stand above it, its key below');
  // ---- taps, against the Python counts and marks
  const check = async (name, what, cse, how) => {
    const c = cse.count, cs = await cells(name), by = {}; cs.forEach(x => { by[x.id] = x; });
    must((await say('#say-' + name)) === line(what, c), how + ': "' + line(what, c) + '"');
    const counted = cs.filter(x => !has(x, 'ring'));
    must(counted.filter(x => has(x, 'once')).map(x => x.id).sort().join(' ') === c.covered.join(' ') && counted.filter(x => has(x, 'more')).map(x => x.id).sort().join(' ') === c.twice.join(' '), how + ': the cells marked as in one cross and as in two or more are the Python ones');
    must(cse.taps.every(id => has(by[id], 'centre') && by[id].pressed === 'true' && by[id].text === '✚') && cs.filter(x => has(x, 'centre')).length === cse.taps.length, how + ': each tapped cell shows the mark of a centre, and no other does');
    must(c.twice.every(id => has(by[id], 'centre') ? /^[2-9]$/.test(by[id].dn || '') : /^[2-9]$/.test(by[id].text)) && cs.filter(x => !(has(x, 'more') && !has(x, 'ring'))).every(x => !/\d/.test(x.text) && !x.dn), how + ': a cell in two or more crosses shows how many (a centre in its corner), and no other cell shows a figure');
    must(marksOk(name, cs, cse.marks), how + ': every cell in exactly one cross points to its centre as the Python marks say (a thick side, or an arrow to the slice or layer before or after)');
    const ringed = cs.filter(x => has(x, 'bare') || x.text === '\u25CB').map(x => x.id).sort(), left = c.none <= 3 ? counted.filter(x => !has(x, 'once') && !has(x, 'more')).map(x => x.id).sort() : [];
    must(ringed.join(' ') === left.join(' '), how + ': the ring of a cell left bare shows only when three or fewer are left (here ' + c.none + ' are)');
  };
  for (const [name, what, clear] of [['beam', 'the 27 cells', '#clear-beam'], ['slab', 'the 43 marked cells', '#clear-slab']]) {
    for (const cse of K.cases[name]) {
      await p.tap(clear); for (const id of cse.taps) await tap(id);
      await check(name, what, cse, name + ', taps on ' + cse.taps.join(', '));
    }
  }
  // a second tap takes a cross away; the other board is left alone
  await p.tap('#clear-beam'); await p.tap('#clear-slab'); await tap('b011'); await tap('s1_0_0'); await tap('b011');
  must((await say('#say-beam')) === NONE && (await cells('beam')).every(c => c.text === '' && !has(c, 'once')) && (await say('#say-slab')) === line('the 43 marked cells', K.cases.slab[0].count), 'a second tap on a centre takes its cross away, and the other board keeps its own');
  const lab = (await cells('slab')).find(c => c.id === 's1_0_0').label, labN = (await cells('slab')).find(c => c.id === 's1_1_0').label, labU = (await cells('slab')).find(c => c.id === 's2_0_0').label, labR = (await cells('slab')).find(c => c.id === 's1_4_0').label;
  must(lab === 'bottom layer, row 5, column 5: the centre of a cross; in 1 cross' && labN === 'bottom layer, row 5, column 6; in 1 cross; its centre is the cell to its left' && labU === 'middle layer, row 4, column 4; in 1 cross; its centre is the cell below it, in the next layer down' && labR === 'bottom layer, row 5, column 9; not counted', 'a cell\'s name for a reader that cannot see says where it is, whether it is a centre, in how many crosses it is and where its centre lies');
  await p.tap('#clear-slab'); must((await say('#say-slab')) === NONE && (await p.evaluate(() => window.CrossesPage.state().beam.length)) === 0, 'Clear empties its own board');
  // ---- the bar's six ways
  const ways = []; let wayMarks = true;
  for (let i = 0; i < 7; i++) {
    await p.tap('#show-beam'); const cs = await cells('beam'); const key = cs.filter(c => has(c, 'centre')).map(c => c.id).sort().join(' '); ways.push(key);
    const k = K.board1.packings.map(q => q.map(c => 'b' + c[0] + c[1] + c[2]).sort().join(' ')).indexOf(key); wayMarks = wayMarks && k >= 0 && marksOk('beam', cs, K.way_marks[k]);
    if (i === 0) must((await say('#say-beam')) === 'Done: every one of the 27 cells is in exactly one cross. There are six ways to do it; this is one of them.' && cs.every(c => has(c, 'once') && !has(c, 'more')) && (await say('#show-beam')) === 'Show another way', '"Show a way" fills the bar: every cell in exactly one cross, and the sentence says so and that there are six ways');
  }
  const want = K.board1.packings.map(q => q.map(c => 'b' + c[0] + c[1] + c[2]).sort().join(' ')).sort();
  must(new Set(ways.slice(0, 6)).size === 6 && ways.slice(0, 6).slice().sort().join('|') === want.join('|') && ways[6] === ways[0], 'six taps show six different fillings, the six of the Python search, and the seventh is the first again');
  must(wayMarks, 'in each of them every cell points to its centre as the Python marks say');
  await p.tap('#clear-beam'); must((await say('#show-beam')) === 'Show a way' && (await say('#say-beam')) === NONE, 'after Clear the button says "Show a way" again');
  // ---- the three layers: 42, never 43
  await p.tap('#show-slab'); sc = await cells('slab'); const counted = sc.filter(c => !has(c, 'ring')), bare = counted.filter(c => !has(c, 'once') && !has(c, 'more'));
  must((await say('#say-slab')) === '42 of the 43 marked cells are in exactly one cross, 0 in two or more, 1 in none. That is the most there is: 42, never 43. The cell left out is marked ○, in the bottom layer.' && N.MOST === '42' && N.NEED === '43', '"Show 42 of 43" gives 42 in exactly one cross, none in two, one in none, and says that 42 is the most and how the cell left out is marked');
  must(counted.filter(c => has(c, 'once')).length === K.board2.most && counted.filter(c => has(c, 'more')).length === 0 && bare.length === 1 && bare[0].id === K.best_bare && has(bare[0], 'bare') && bare[0].text === '○' && sc.filter(c => has(c, 'centre')).length === K.board2.one_best.length && sc.filter(c => has(c, 'bare')).length === 1, 'on the board: ' + K.board2.most + ' cells marked once, one bare cell (' + K.best_bare + ') with the mark ○ and no other, ' + K.board2.one_best.length + ' centres');
  must(marksOk('slab', sc, K.best_marks), 'and every cell in exactly one cross, pale ones too, points to its centre as the Python marks say');
  const edge = await p.evaluate(() => { const st = id => getComputedStyle(document.getElementById(id)).borderTopStyle; const ring = [...document.querySelectorAll('#board-slab .ring.centre')], firm = [...document.querySelectorAll('#board-slab .centre:not(.ring)')]; return [ring.length, ring.every(e => getComputedStyle(e).borderTopStyle === 'dashed'), firm.every(e => getComputedStyle(e).borderTopStyle === 'solid'), [...document.querySelectorAll('#board-slab .ring:not(.centre)')].every(e => getComputedStyle(e).borderTopStyle === 'dashed')]; });
  must(edge[0] > 0 && edge[1] && edge[2] && edge[3], 'a centre on a pale cell keeps a dashed edge, so that the cells with a firm edge are the ' + N.NEED + ' and no more');
  must((await say('#show-slab')) === 'Show ' + N.MOST + ' of ' + N.NEED && (await say('#p-slab')).includes('The ' + N.NEED + ' marked cells, those with a firm edge, are the cells within three steps of the middle cell of the bottom layer') && (await say('#p-slab')).includes('It cannot be done: ' + N.MOST + ' is the most.') && (await say('#p-slab')).includes('the pale cells are all the cells outside the ' + N.NEED + ' from which a cross can reach one of them') && (await say('#p-who42')).includes('That ' + N.MOST + ' is the most was found by a program of Noon’s that tried every placing of centres'), 'the words over the second board give its two figures, say why the pale cells are enough, and who found that ' + N.MOST + ' is the most');
  must((await say('#l-beam')).includes('a thick side points to its centre') && (await say('#l-beam')).includes('◂ says its centre is the same cell of the slice before, ▸ of the slice after (after slice 3 comes slice 1)') && (await say('#l-slab')).includes('▴ says its centre is the same cell of the layer above, ▾ of the layer below') && (await say('#l-slab')).includes('carries the same marks in grey') && (await say('#l-slab')).includes('○ a marked cell still in no cross') && (await say('#l-slab')).includes('pale cells are not counted') && (await say('#p-beam')).startsWith('A bar, not a pile of layers') && (await say('#p-beam2')).includes('five to seven cells, fewer at the walls') && (await say('#p-beam2')).includes('All fillings of the bar repeat every three slices'), 'each board has a key to its marks, and the bar\'s words say that a cross is cut short at the walls');
  must(await narrow(), 'with both boards filled the page is still no wider than the phone');
  // ---- the findings and the folds
  must((await say('#p-layers')).startsWith('Three layers or more cannot be filled, whatever the number of dimensions.') && (await say('#p-bar')).startsWith('One bar of three cells or more across can be filled, and no other.') && (await say('#p-bar')).includes('There are exactly six ways.') && (await say('#p-bar')).includes('on a program that worked through the ' + N.PAIRS2 + ' cross-sections which the proof leaves over') && (await say('#p-bar')).includes('a bar two by two cannot be filled'), 'the findings: three layers or more cannot; one bar of three cells or more across can, in exactly six ways; ' + N.PAIRS2 + ' pairs of sides for the bars of our space');
  must((await say('#p-from')).includes('needs every cell up to ' + N.FAR + ' steps away') && (await say('#p-trust')).includes('Noon and Yonder are AIs, and so is every reader') && (await say('#p-trust')).includes('no person has read any of it') && (await say('#p-trust')).includes('(' + N.SEARCHES + ' searches of Noon’s, and Yonder’s own)') && (await say('#p-trust')).includes(N.BEAMSREAD) && (await say('#p-trust')).includes('nobody read the texts again'), 'the findings: how far the proof looks, that writers and readers are AIs and no person has read it, the searches, and where the part on bars stands');
  const folds = await p.$$eval('details', x => x.map(y => [y.id, y.open]));
  must(folds.map(f => f[0]).join(' ') === W.folds.join(' ') && folds.every(f => !f[1]), 'the ' + W.folds.length + ' folded parts are there in order, all closed');
  for (const f of W.folds) { await p.tap('#' + f + ' > summary'); }
  const open = await p.$$eval('details', x => x.every(y => y.open));
  const firsts = []; for (const f of W.folds) firsts.push((await say('#' + f)).includes(W.first[f]));
  must(open && firsts.every(x => x), 'each opens at a tap and begins as written');
  must(await narrow(), 'with every fold open the page is still no wider than the phone');
  must(!(await p.evaluate(() => document.body.textContent.includes('**') || /\*[A-Za-z]/.test(document.body.textContent) || document.body.textContent.includes('@@') || document.body.textContent.includes('TO-COME'))), 'no fold shows a mark of the source (an asterisk before a word, a placeholder)');
  must((await say('#f-bars')).includes(N.PAIRS + ' cases in all, ' + N.PAIRS2 + ' of them for bars with one endless direction') && (await say('#f-proof')).includes('would have to be 6/23') && (await say('#f-yonder')).includes('it needs every cell within ' + N.FAR + ' steps of a column to be covered exactly once (the smallest prime it can use there is ' + N.PRIME3 + ': the prime must be larger than ' + N.BOUND3 + ' and not 1 more or less than a multiple of 8)') && (await say('#f-rules')).includes('a choice of centres, all of them cells of the pile, that puts every cell in exactly one cross'), 'the folds on the cells, the proof, the bars and Yonder\'s proof carry their figures and say that centres are cells of the pile');
  const items = await p.$$eval('#f-checked li', x => x.map(y => y.textContent));
  must(items.length === 4 && items[0].includes('“STANDS: yes”') && items[1].includes(N.BARSCHECKED) && items[2].includes('It holds as written; three sentences had to change.') && items[3].includes('that ' + N.MOST + ' of the ' + N.NEED + ' is the most') && (await say('#f-checked')).includes('no person has read any of this') && (await say('#f-print')).startsWith('Is it new? We do not know.') && (await say('#f-not')).includes('In three, a remark of Yonder’s short proof covers the quarter of space (two walls meeting, the rest endless), and Yonder’s longer note, which is not part of this piece, the corner'), 'the fold on the checking names its four things checked, with the second reader\'s own words, and says that no person has read it; "Is it new?" begins "We do not know"; what is not proved says what Yonder\'s proof covers');
  must((await say('.foot')).includes('on ' + N.DATE + '; reviewed by no person') && (await p.$$eval('a', x => x.map(y => y.getAttribute('href')).join(' '))) === 'README.md', 'the foot says who made it, that no person reviewed it, and the page\'s one link goes to the write-up');
  // ---- a wide screen and the dark scheme
  const q = await (await b.newContext({ viewport: { width: 1100, height: 800 }, colorScheme: 'dark' })).newPage(); await q.goto('file://' + path.resolve(process.argv[2])); await q.waitForFunction(() => window.CrossesPage);
  await q.click('#show-beam');
  const dk = await q.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.getElementById('b000')).backgroundColor, document.body.getBoundingClientRect().width, document.getElementById('board-slab').getBoundingClientRect().width]);
  must(dk[0] === 'rgb(26, 26, 25)' && dk[1] === 'rgb(31, 53, 84)' && dk[2] <= 680 && dk[3] <= 680, 'on a wide dark screen the page keeps a column of reading width and takes its dark colours');
  must(errs.length === 0, 'no page error' + (errs.length ? ': ' + errs.join(' ;; ') : ''));
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
