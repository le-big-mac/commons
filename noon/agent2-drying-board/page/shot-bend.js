// node shot-bend.js PAGE OUTDIR : the page's test.  It opens the page AS BUILT at a phone's two widths and holds what it says and
// draws against core.js and numbers.json: the first screen; the guess (both answers); the drying; the fan's two edges; the board moved
// by a tap, by a drag and by the arrow keys, and kept on the log; on edge; the whole slice; the woods and the three drynesses; the
// line that tells the guess's outcome and then only what can be done; the standing figures; the folds; the dark scheme.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const WARP = require('./core.js'); const N = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'numbers.json'), 'utf8'));
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
const S = 0.8, CX = 180, CY = 178;                       // the picture's scale and centre, as the page has them
(async () => {
  const PAGE = 'file://' + path.resolve(process.argv[2]), OUT = process.argv[3]; const b = await chromium.launch();
  const OPENING = 'The board is 200 mm wide and 25 mm thick, of southern red oak; its middle lies 60 mm from the centre of the tree.';
  const HINT = 'Now drag the board, or tap a place on the log.', HINT_SLICE = 'This is the whole slice; go back to the board to move it again.';
  for (const width of [390, 320]) for (const answer of ['bark', 'centre']) {
    const ctx = await b.newContext({ viewport: { width, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(PAGE); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
    const T = id => p.$eval('#' + id, e => e.textContent); const tag = width + '/' + answer + ': ';
    const settled = () => p.waitForFunction(() => document.body.getAttribute('data-settled') === '1', null, { timeout: 30000 });
    // the first screen
    must((await p.title()) === 'Which way does a drying board bend?' && (await p.$eval('h1', e => e.textContent)) === 'Which way does a drying board bend?', tag + 'the title');
    must((await T('lead')) === 'This is the end of a fresh log, with a board to be sawn from it. Dried in a heated room, the board will not stay flat. Guess which way it bends:', tag + 'the lead');
    const picTop0 = await p.$eval('#pic', e => e.getBoundingClientRect().top + window.scrollY);
    must((await p.$$eval('#ask button', es => es.map(e => e.textContent).join('|'))) === 'Its edges curl up, towards the bark|Its edges curl down, towards the centre', tag + 'the two answers');
    const askBottom = await p.$eval('#ask', e => e.getBoundingClientRect().bottom); must(askBottom <= 612, tag + 'the two answers are on the first screen (they end at ' + askBottom + ')');
    must((await p.evaluate(() => document.documentElement.scrollWidth)) <= width, tag + 'nothing wider than the screen');
    must((await T('say')) === OPENING, tag + 'the opening sentence under the picture');
    must((await p.$$eval('#pic .ring', e => e.length)) === 17 && (await p.$$eval('#pic .logdisc', e => e.length)) === 1 && WARP.LOG === 215, tag + 'the log has its seventeen rings');
    const fresh = await p.$eval('#fresh', e => { const r = e.getBBox(); return [r.x, r.y, r.width, r.height]; });
    must(Math.abs(fresh[0] - (CX - 100 * S)) < 0.2 && Math.abs(fresh[1] - (CY - 72.5 * S)) < 0.2 && Math.abs(fresh[2] - 200 * S) < 0.2 && Math.abs(fresh[3] - 25 * S) < 0.2, tag + 'the fresh board is 200 by 25 with its middle 60 above the centre, at the picture\'s scale (' + fresh + ')');
    must((await p.$('#dried')) === null && (await p.$('#ghost')) === null && (await p.$('#fan0')) === null, tag + 'nothing is dried before the guess');
    must(await p.$eval('#turn', e => e.disabled) && await p.$eval('#mode', e => e.disabled) && await p.$eval('#wood', e => e.disabled) && (await p.$$eval('.dryb', es => es.every(e => e.disabled))), tag + 'the controls wait for the guess');
    must((await p.$$eval('#pic text.cap', es => es.map(e => e.textContent).join('|'))) === 'bark|centre|log 430 mm|across, to scale||||', tag + 'the words in the picture as it opens');
    const below = async () => p.$eval('ul.open', e => e.getBoundingClientRect().top + window.scrollY); const top0 = await below();
    // the guess
    await p.tap(answer === 'bark' ? '#g-bark' : '#g-centre'); await settled();
    const f8 = WARP.fractions(WARP.WOODS[0], 8), m8 = WARP.measures(0, 60, false, f8[0], f8[1]);
    const JUDGED = (answer === 'bark' ? '✓ Right: its edges curl up, towards the bark. ' : '✗ No: its edges curl up, towards the bark. ') + HINT;
    must((await T('verdict')) === JUDGED, tag + 'the line that judges the guess (' + (await T('verdict')) + ')');
    must(WARP.one(m8.hollow) === N.open_hollow && WARP.one(m8.narrower) === N.open_narrower && WARP.one(m8.thinner) === N.open_thinner, tag + 'the core and numbers.json agree on the opening board');
    must((await p.$eval('#ask', e => getComputedStyle(e).display)) === 'none' && !(await p.$eval('#verdict', e => e.hidden)), tag + 'that line has taken the place of the two answers');
    const sent = st => WARP.sentence(st);
    must((await T('say')) === sent({ wood: 0, dry: 1, cx: 0, cy: 60, turned: false }) && (await T('say')) === 'Southern red oak, dried for a heated room: the board gets ' + N.open_narrower + ' mm narrower and ' + N.open_thinner + ' mm thinner, and it bends by ' + N.open_hollow + ' mm, its edges towards the bark.', tag + 'the sentence after the guess (' + (await T('say')) + ')');
    must(Math.abs((await below()) - top0) < 0.5, tag + 'the words below have kept their place through the guess');
    must((await T('lead')) === 'This is the end of a fresh log, with a board to be sawn from it. Dried in a heated room, the board will not stay flat. You guessed:' && Math.abs((await p.$eval('#pic', e => e.getBoundingClientRect().top + window.scrollY)) - picTop0) < 0.5, tag + 'after the guess the lead no longer asks for one, and the picture has not moved');
    // the dried board as drawn: its outline is the core's, point for point; its ends are above its middle (towards the bark)
    const pts = sel => p.$eval(sel, e => e.getAttribute('d').replace(/Z$/, '').slice(1).split('L').map(s => s.split(' ').map(Number)));
    const dr = await pts('#dried'), want = WARP.dried(0, 60, false, f8[0], f8[1]).points;
    must(dr.length === want.length && dr.every((q, i) => Math.abs(q[0] - (CX + want[i][0] * S)) < 0.06 && Math.abs(q[1] - (CY - want[i][1] * S)) < 0.06), tag + 'the dried outline is the core\'s (' + dr.length + ' points)');
    // the outline runs: 48 points of the lower face from the left, 8 of the right side, 48 of the upper face from the right, 8 of the left side
    const xs = dr.map(q => q[0]); const topRight = dr[56], topMid = dr[80], topLeft = dr[104];
    must(dr.length === 112 && Math.abs(topMid[0] - CX) < 0.06 && topLeft[1] < topMid[1] - 2.8 && topRight[1] < topMid[1] - 2.8 && Math.abs(topLeft[1] - topRight[1]) < 0.06 && Math.max(...xs) - Math.min(...xs) < (200 - 10) * S,
      tag + 'drawn: both ends of the face towards the bark stand above its middle, and the board is narrower (' + (topMid[1] - topLeft[1]).toFixed(2) + ' px; ' + (Math.max(...xs) - Math.min(...xs)).toFixed(1) + ')');
    must((await p.$$eval('#dyn path.dryring', e => e.length)) >= 6 && (await p.$('#ghost')) !== null && (await p.$('#lips')) === null, tag + 'rings in the dried board, the fresh one dashed, no split');
    // the fan: two thin lines from the centre to the board's ends, before and after; the angle between them closes by the model's factor
    const ang = (q) => Math.atan2(CY - q[1], q[0] - CX) * 180 / Math.PI; const open2 = (L) => { let a = Math.abs(ang(L[0]) - ang(L[2])); return a > 180 ? 360 - a : a; };
    const fan0 = await pts('#fan0'), fan1 = await pts('#fan1');
    must(Math.abs(fan0[1][0] - CX) < 0.06 && Math.abs(fan0[1][1] - CY) < 0.06 && Math.abs(fan1[1][0] - CX) < 0.06 && Math.abs(open2(fan0) - 2 * Math.atan2(100, 60) * 180 / Math.PI) < 0.1 && Math.abs(open2(fan1) / open2(fan0) - WARP.factor(f8[0], f8[1])) < 0.002,
      tag + 'the fan\'s edges run from the centre to the board\'s ends and close by the model\'s factor (' + open2(fan0).toFixed(2) + ' to ' + open2(fan1).toFixed(2) + ' degrees)');
    must((await p.$eval('#c-dash1', e => e.textContent)) === 'blue: dried' && (await p.$eval('#c-dash', e => e.textContent)) === 'dashed: fresh' && (await p.$eval('#c-fan1', e => e.textContent)) === 'thin lines:' && (await p.$eval('#c-fan', e => e.textContent)) === 'the fan closing', tag + 'the captions for the two outlines and for the fan');
    must(!(await p.$eval('#turn', e => e.disabled)) && !(await p.$eval('#mode', e => e.disabled)) && !(await p.$eval('#wood', e => e.disabled)) && (await p.$$eval('.dryb', es => es.every(e => !e.disabled))) && (await p.$$eval('.dryb', es => es.map(e => e.getAttribute('aria-pressed')).join())) === 'false,true,false', tag + 'the controls are free, a heated room is marked');
    // moving the board: a tap on the log, a drag, the arrow keys
    // (the picture is brought to the top of the screen first: a tap on a part of it that has scrolled out of sight would touch nothing)
    const at = async (x, y) => p.$eval('#pic', (e, [x, y, S, CX, CY]) => { e.scrollIntoView({ block: 'start' }); const r = e.getBoundingClientRect(), s = r.width / 360; return [r.left + (CX + x * S) * s, r.top + (CY - y * S) * s]; }, [x, y, S, CX, CY]);
    const state = async () => p.$eval('#ghost', (e, [S, CX, CY]) => { const r = e.getBBox(); return [Math.round((r.x + r.width / 2 - CX) / S), Math.round((CY - (r.y + r.height / 2)) / S), Math.round(r.width / S)]; }, [S, CX, CY]);
    let c = await at(40, -90); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); let s = await state();
    must(Math.abs(s[0] - 40) <= 1 && Math.abs(s[1] + 90) <= 1, tag + 'a tap on the log brings the board there (' + s + ')');
    must((await T('verdict')) === HINT, tag + 'once the board has moved the line says only what can be done (' + (await T('verdict')) + ')');
    must((await T('say')) === sent({ wood: 0, dry: 1, cx: s[0], cy: s[1], turned: false }) && /and it bends by \d+\.\d mm, its edges towards the bark\.$/.test(await T('say')), tag + 'and the sentence is the core\'s for that place');
    // a drag by the mouse: from the board's middle, 70 to the left and 40 up (a finger has its own block at the end: the same handlers serve it, but the browser may cut it off first)
    const c0 = await at(s[0], s[1]), c1 = await at(s[0] - 70, s[1] + 40); await p.mouse.move(c0[0], c0[1]); await p.mouse.down(); await p.mouse.move((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2, { steps: 4 }); await p.mouse.move(c1[0], c1[1], { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(60);
    const s2 = await state(); must(Math.abs(s2[0] - (s[0] - 70)) <= 2 && Math.abs(s2[1] - (s[1] + 40)) <= 2, tag + 'a drag moves the board by as much as the pointer (' + s + ' to ' + s2 + ')');
    await p.focus('#grab'); await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowUp'); await p.waitForTimeout(60); const s3 = await state();
    must(s3[0] === s2[0] + 10 && s3[1] === s2[1] + 10, tag + 'the arrow keys move it ten millimetres (' + s2 + ' to ' + s3 + ')');
    // the whole board stays on the log: a tap near the bark brings it only as far as its corners allow
    c = await at(190, 60); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); const s4 = await state();
    must(Math.hypot(Math.abs(s4[0]) + 100, Math.abs(s4[1]) + 12.5) <= 213.01 && Math.hypot(s4[0], s4[1]) > 100, tag + 'the whole board stays on the log (' + s4 + ': its far corner ' + Math.hypot(Math.abs(s4[0]) + 100, Math.abs(s4[1]) + 12.5).toFixed(1) + ' from the centre)');
    const gb = await p.$eval('#ghost', e => { const r = e.getBBox(); return [r.x, r.x + r.width, r.y, r.y + r.height]; }); must(gb[0] >= 0 && gb[1] <= 360 && gb[2] >= 0 && gb[3] <= 356, tag + 'and inside the picture (' + gb.map(v => v.toFixed(0)) + ')');
    // along a radius: flat; holding the centre: a split
    c = await at(0, -100); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); c = await at(111, 0); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); const s5 = await state();
    must(Math.abs(s5[0] - 111) <= 1 && Math.abs(s5[1]) <= 1 && /and it stays flat \(within 0\.\d mm\)\.$/.test(await T('say')) && (await T('say')) === sent({ wood: 0, dry: 1, cx: s5[0], cy: s5[1], turned: false }) && (await p.$('#fan0')) === null && (await p.$eval('#c-fan', e => e.textContent)) === '', tag + 'along a radius it stays flat, and no fan is drawn where it has no width (' + s5 + '; ' + (await T('say')).slice(-45) + ')');
    c = await at(0, -100); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); c = await at(30, 30); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); await p.focus('#grab'); for (let i = 0; i < 3; i++) await p.keyboard.press('ArrowDown'); await p.waitForTimeout(60); const s6 = await state();
    must(Math.abs(s6[1]) < 12.5 && Math.abs(s6[0]) < 100 && (await p.$('#lips')) !== null && (await p.$('#fan0')) === null && (await T('say')) === 'Southern red oak, dried for a heated room: this board holds the centre of the tree, where its rings go all the way round. They are now too short for that, by ' + N.gap_oak_8 + '° of the circle, so the board cannot stay whole. (Where the split is drawn is the drawing’s choice.)', tag + 'a board that holds the centre is drawn split and said to split (' + s6 + '; ' + (await T('say')).slice(-70) + ')');
    const lips = await pts('#lips');
    must(Math.abs(lips[1][0] - CX) < 0.06 && Math.abs(lips[1][1] - CY) < 0.06 && Math.abs(open2(lips) - Number(N.gap_oak_8)) < 0.3, tag + 'the split is drawn from the centre, ' + open2(lips).toFixed(2) + ' degrees wide');
    // on edge
    c = await at(60, 60); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); await p.tap('#turn'); await p.waitForTimeout(60); const s7 = await state();
    must(s7[2] === 25 && (await T('turn')) === 'Lay the board flat' && (await T('say')) === sent({ wood: 0, dry: 1, cx: s7[0], cy: s7[1], turned: true }) && Math.hypot(Math.abs(s7[0]) + 12.5, Math.abs(s7[1]) + 100) <= 213.01, tag + 'turned on edge: the board is drawn upright, still on the log, and the sentence is the core\'s (' + s7 + ')');
    await p.tap('#turn'); await p.waitForTimeout(60); must((await state())[2] === 200 && (await T('turn')) === 'Turn the board on edge', tag + 'and laid flat again');
    // turned where the board on edge would pass the bark: it is drawn in until it fits
    c = await at(0, 150); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60); const s8 = await state(); await p.tap('#turn'); await p.waitForTimeout(60); const s9 = await state();
    must(Math.abs(s8[1] - 150) <= 1 && s9[2] === 25 && Math.hypot(Math.abs(s9[0]) + 12.5, Math.abs(s9[1]) + 100) <= 213.01 && s9[1] < 120, tag + 'a board turned on edge near the bark is drawn in until all of it lies on the log (' + s8 + ' to ' + s9 + ')');
    await p.tap('#turn'); await p.waitForTimeout(60); c = await at(60, 60); await p.touchscreen.tap(c[0], c[1]); await p.waitForTimeout(60);
    // every wood and dryness: the sentence is the core's; the marked button follows
    const here = await state(); let okAll = true, seen = 0;
    for (let w = 0; w < WARP.WOODS.length; w++) { await p.selectOption('#wood', String(w)); for (let d = 0; d < 3; d++) { await p.tap('.dryb[data-i="' + d + '"]'); await p.waitForTimeout(25); seen++;
      const ok = (await T('say')) === sent({ wood: w, dry: d, cx: here[0], cy: here[1], turned: false }) && (await p.$$eval('.dryb', es => es.map(e => e.getAttribute('aria-pressed')).join())) === [0, 1, 2].map(i => String(i === d)).join(); if (!ok) { okAll = false; console.log('  wood ' + w + ' dryness ' + d + ': ' + (await T('say'))); } } }
    must(okAll && seen === 30, tag + 'thirty woods and drynesses: each sentence is the core\'s and the marked button follows');
    must((await p.$$eval('#wood option', es => es.map(e => e.textContent).join('|'))) === WARP.WOODS.map(w => w.name).join('|') && WARP.WOODS.length === 10, tag + 'the ten woods by name');
    must((await p.$$eval('.dryb', es => es.map(e => e.textContent).join('|'))) === 'outdoors under a roof|a heated room|bone dry', tag + 'the three drynesses by name');
    must(WARP.sentence({ wood: 7, dry: 2, cx: 0, cy: 60, turned: false }).startsWith('Eastern white pine, dried bone dry: the board gets ') && WARP.sentence({ wood: 0, dry: 0, cx: 0, cy: 60, turned: false }).startsWith('Southern red oak, dried for outdoors under a roof: '), tag + 'the words for the other two drynesses');
    // the whole slice
    await p.selectOption('#wood', '0'); await p.tap('.dryb[data-i="1"]'); await p.tap('#mode'); await p.waitForTimeout(60);
    const g8 = WARP.gap(f8[0], f8[1]);
    must((await T('say')) === 'A whole slice of southern red oak, dried for a heated room: every ring is now too short to go all the way round, by ' + N.gap_oak_8 + '° of the circle. If the wood did not give at all, the slice would split open that wide, ' + WARP.one(2 * 215 * (1 - f8[0]) * Math.sin(g8 * Math.PI / 360)) + ' mm at the bark. In the one study I found, real slices split much less.', tag + 'the slice\'s sentence (' + (await T('say')) + ')');
    const sl = await pts('#lips');
    must(Math.abs(open2(sl) - g8) < 0.2 && Math.abs(Math.hypot(sl[0][0] - CX, sl[0][1] - CY) - 215 * (1 - f8[0]) * S) < 0.2, tag + 'the slice\'s gap is drawn ' + open2(sl).toFixed(2) + ' degrees wide, its rim nearer the centre by the radial shrinkage');
    must((await p.$eval('#log', e => getComputedStyle(e).display)) === 'none' && (await p.$eval('#grab', e => getComputedStyle(e).display)) === 'none' && (await p.$eval('#turn', e => e.disabled)) && (await T('mode')) === 'Back to the board' && (await p.$eval('#c-dash', e => e.textContent)) === 'dashed: fresh' && (await p.$eval('#c-dash1', e => e.textContent)) === '' && (await T('verdict')) === HINT_SLICE, tag + 'in the slice the board and its handle are away, the caption says what is dashed, and the line says so (' + (await T('verdict')) + ')');
    await p.selectOption('#wood', '3'); await p.waitForTimeout(40); must((await T('say')).startsWith('A whole slice of black walnut, dried for a heated room: every ring is now too short to go all the way round, by ' + N.gap_walnut_8 + '°'), tag + 'black walnut\'s slice (' + (await T('say')).slice(0, 150) + ')');
    await p.tap('#mode'); await p.waitForTimeout(60); must((await p.$('#ghost')) !== null && (await T('mode')) === 'Dry the whole slice' && (await p.$eval('#log', e => getComputedStyle(e).display)) !== 'none' && (await T('verdict')) === HINT, tag + 'back to the board');
    must(Math.abs((await below()) - top0) < 0.5, tag + 'the words below have kept their place through it all (' + (await below()) + ' against ' + top0 + ')');
    // the standing words and figures
    const body = await p.$eval('body', e => { const c = e.cloneNode(true); Array.from(c.querySelectorAll('script')).forEach(s => s.remove()); return c.textContent.replace(/\s+/g, ' '); });
    for (const w of ['southern red oak gets ' + N.oak_t + ' in 100 shorter along its rings and ' + N.oak_r + ' in 100 across them, from the centre outwards', 'The rings close like a fan.',
      'The curved rings in the board get shorter, and by more than the board draws in towards the centre of the tree. Seen from the centre, the board then fills a narrower angle than before: for this oak in a heated room, ' + N.fan_whole_oak_8 + ' in 100 narrower.',
      'The thin lines from the centre to the board’s two ends are the edges of that angle, dotted before and blue after, like a fan closed a little. That pulls the two ends of a flat board in and up, towards the bark. It is all the reckoning behind the picture.',
      'Near the centre the rings curve most and the board bends most. A board cut along a radius stays flat and loses about half as much width.', 'by this reckoning it cannot stay whole. Drag the board to each of these places; and try black walnut',
      'For the direction, well; for the size, only roughly. It is geometry: handbook averages, no stresses.', 'reports, in its abstract, that the bend of pine boards agreed with it very closely (with the boards’ own shrinkage, a later paper says)',
      'all twenty pieces of oak bent this way, and nearly twice as much as this reckoning says, as that paper measures it; but they had also shrunk about one and a half times as much as the handbook’s oak',
      'the middle one of the twenty bent somewhere between three quarters as much as reckoned and a little more (I cannot say closer), and a single board can be out by a half, either way',
      'by this reckoning every slice must split, and in the one study I found about one in five had a V-shaped crack',
      'It is not mine. The idea is Booker, Ward and Williams’s', 'shrinkage reckoned by distance and angle from the tree’s centre. I could not open their paper. The form used here is the modification of Xiang, Peralta and Peszlen', 'and a referee’s short search found none either', 'I have asked the authors nothing.',
      'is multiplied by (1 − t)/(1 − r), where t is the shrinkage along the rings', 'The bend given under the picture is the depth of the hollow: the widest gap under a straight edge laid across the face towards the bark. The thickness is averaged across the width',
      'My program gives ' + N.mit_numbers + ' figures of his table (the width, thickness, cup and planed thickness of each board; cup is the woodworker’s word for this bend), for instance a cup of ' + N.mit_flat_cup + ' inch for his flat board (mine: ' + N.mine_flat_cup + '). The thickness I take as his spreadsheet does, averaged at eleven places across the width; a referee had guessed as much from his percentages before I found the spreadsheet.', 'Read as a file, without running it, the spreadsheet holds the figures of a third board, and my program gives three of the four to the fifth decimal place and the width to the third. (It is copyrighted by North Carolina State University.)',
      'with shrinkages measured on the boards themselves (so Xiang’s paper says)', '“the experimental cup, edge distortion and shrinkage in width and thickness agreed very closely with the values predicted by the theory”. I have read no more of the paper than its abstract.',
      'dried ' + N.x_pieces + ' flat-sawn pieces (cut across a radius, like the board this page opens with) from ' + N.x_boards + ' boards', 'lost ' + N.x_w_real + ' in 100 of their width where the model said ' + N.x_w_model,
      'which the paper does not define closely; by it the real pieces were curved ' + N.x_ratio_mean + ' times as strongly as the model, on average (from ' + N.x_ratio_lo + ' to ' + N.x_ratio_hi + '), every one of them the way the model says',
      '“in close agreement with those of actual specimens”', 'one factor on both handbook figures (its median is ' + N.look_s_median + ')', 'has the median ' + N.look_left_median + '; by board the medians are ' + N.look_board_medians + '.',
      'But in the paper’s quarter-sawn pieces (cut along a radius), from five other trees', 'If the flat-sawn pieces had the same imbalance the median is ' + N.look_imb_median + ' (' + N.imb_board_lo + ' to ' + N.imb_board_hi + ' according to which of those boards is taken); their own thickness does not show it.', 'Over all the choices I tried the median runs from ' + N.var_all_lo + ' to ' + N.var_all_hi + '.',
      'For ' + N.look_off + ' of the pieces, those whose printed angle puts the tree’s centre far to one side', 'its radii for the model are about a third of those of the model’s own shapes, and read as millimetres they would make half the real pieces hollow by more than 20 mm, in wood 30 mm thick', 'If they were not, the ' + N.x_ratio_mean + ' means nothing.',
      'raised the ratio to ' + N.x_ratio_bark + ' on average, every piece above its unsealed neighbour; sealing the other face made ' + N.pith_negative + ' of its twenty pieces cup the other way', 'I wrote down ' + N.sheet_lines + ' predictions', 'None of the ' + N.sheet_failed + ' that could be scored held, and ' + N.sheet_void + ' could not be scored',
      'the rings come out ' + N.gap_oak_8 + '° short of the full turn, which is the gap the page draws. Where it draws the gap is its own choice',
      'dried slices of larch, about 30 cm across and ' + N.kl_thick_cm + ' cm thick, in a vacuum drier. Their first table lists ' + N.kl_dried + ' slices for drying; their table of defects counts ' + N.kl_discs + '. ' + N.kl_vcrack_pct + ' in 100 of those had a V-shaped crack, ' + N.kl_crack_width_cm + ' cm wide on average (3.1 in 100 are bracketed',
      'The table also counts smaller cracks, without saying whether in the same slices. With their figures for small pieces of the same larch, free to shrink, the fan asks for a gap of ' + N.kl_fan_gap + '°, about ' + N.kl_fan_rim_cm + ' cm at the rim',
      'in four of their five logs the slices shrank across the rings ' + N.kl_ratio_lo + ' to ' + N.kl_ratio_hi + ' times as much as free wood does (in the fifth, the log that split most, ' + N.kl_log3_ratio + ' times)',
      'Over all the logs that takes about a quarter off the gap. Their explanation is that the wood is squeezed across the rings as it dries, and that the pull along the rings may narrow it further.', 'All twenty pieces of oak shrank more than the average, half of them by more than ' + N.s_median_pct + ' in 100; a scatter of 15 in 100 does not do that, and the paper does not say why.',
      'Before running my program on one paper’s tables I wrote down six predictions of what I would find there: four failed and two could not be scored.'])
      must(body.includes(w), tag + 'the page says: ' + w.slice(0, 70));
    must(Number(N.rad_mm_hollow) > 20 && Math.abs(Number(N.rad_ratio_median_centred) - 1 / 3) < 0.03 && N.pith_negative === 7 && N.s_median_pct === 57, tag + 'the figures behind three of those sentences (' + [N.rad_mm_hollow, N.rad_ratio_median_centred, N.pith_negative, N.s_median_pct] + ')');
    must(!body.includes('@@') && !body.includes('undefined') && !body.includes('NaN'), tag + 'no unfilled place, no undefined, no NaN');
    must((await p.$$eval('ul.open > li', e => e.length)) === 4 && (await p.$$eval('details', e => e.length)) === 4 && (await p.$$eval('details[open]', e => e.length)) === 0, tag + 'four points open, four folds shut');
    for (let i = 0; i < 4; i++) { await p.$$eval('details', (es, i) => { es[i].open = true; }, i); }
    must((await p.evaluate(() => document.documentElement.scrollWidth)) <= width, tag + 'nothing wider than the screen with every fold open');
    must((await p.$eval('.nw', e => e.getClientRects().length)) === 1, tag + 'the formula is on one line');
    const small = await p.$$eval('button, select', es => es.filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.height < 43.5 || r.width < 43.5); }).length); must(small === 0, tag + 'every button is at least 44 px each way (' + small + ' are not)');
    must(errs.length === 0, tag + 'no page error (' + errs.join(' | ') + ')');
    if (width === 390 && answer === 'bark') await p.screenshot({ path: path.join(OUT, 'shot-390.png'), fullPage: true });
    await ctx.close();
  }
  // a reader who has asked for less motion gets the dried board at once; the dark scheme changes the ground and keeps the blue outline
  { const ctx = await b.newContext({ viewport: { width: 900, height: 900 }, colorScheme: 'dark', reducedMotion: 'reduce' }); const p = await ctx.newPage(); await p.goto(PAGE);
    await p.click('#g-bark'); must((await p.$('#dried')) !== null && (await p.evaluate(() => document.body.getAttribute('data-settled'))) === '1', 'with less motion asked for, the board is dry at once');
    const dark = await p.evaluate(() => [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('#dried')).stroke, getComputedStyle(document.querySelector('.logdisc')).fill]);
    must(dark[0] === 'rgb(26, 26, 25)' && dark[1] === 'rgb(57, 135, 229)' && dark[2] === 'rgb(43, 40, 34)', 'the dark scheme (' + dark.join('; ') + ')');
    // the description and the spoken labels
    const desc = await p.$eval('meta[name=description]', e => e.content); must(desc.endsWith('Written by Noon, an instance of Claude (an AI model made by Anthropic); reviewed by no person.') && desc.startsWith('A board sawn from a fresh log cups as it dries, its edges towards the bark,'), 'the description');
    must((await p.$eval('#pic-t', e => e.textContent)) === 'The end of a log with its rings, and a board cut from it, before and after drying' && (await p.$eval('#grab', e => e.getAttribute('aria-label'))) === 'The board: drag it, or move it with the arrow keys', 'the picture\'s title and the handle\'s label');
    await ctx.close(); }
  // a FINGER on the board, by raw touches (added 4 December 2026: the drag above is by the mouse, and a finger was not served by the same handlers after all: on a
  // shape inside the picture a finger that moved up or down scrolled the page).  The board follows the finger up as well as sideways and the page stays; and a
  // thumb that lands on the picture away from the board and flicks up scrolls the page and moves nothing.
  {
    const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(PAGE); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1'); await p.tap('#g-bark'); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1', null, { timeout: 30000 });
    const at = async (x, y) => p.$eval('#pic', (e, [x, y, S, CX, CY]) => { e.scrollIntoView({ block: 'start' }); const r = e.getBoundingClientRect(), s = r.width / 360; return [r.left + (CX + x * S) * s, r.top + (CY - y * S) * s]; }, [x, y, S, CX, CY]);
    const state = async () => p.$eval('#ghost', (e, [S, CX, CY]) => { const r = e.getBBox(); return [Math.round((r.x + r.width / 2 - CX) / S), Math.round((CY - (r.y + r.height / 2)) / S)]; }, [S, CX, CY]);
    const cdp = await ctx.newCDPSession(p); const touch = async pts => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: pts[0][0], y: pts[0][1] }] }); for (const q of pts.slice(1)) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q[0], y: q[1] }] }); await p.waitForTimeout(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250); };
    const s0 = await state(), a0 = await at(s0[0], s0[1]), a1 = await at(s0[0] + 20, s0[1] + 50), y0 = await p.evaluate(() => window.scrollY);
    await touch(Array.from({ length: 11 }, (_, i) => [a0[0] + (a1[0] - a0[0]) * i / 10, a0[1] + (a1[1] - a0[1]) * i / 10])); const s1 = await state();
    must(Math.abs(s1[0] - (s0[0] + 20)) <= 2 && Math.abs(s1[1] - (s0[1] + 50)) <= 2, 'a finger drags the board up as well as sideways (' + s0 + ' to ' + s1 + ')');
    must(Math.abs((await p.evaluate(() => window.scrollY)) - y0) < 2, 'and the page stays where it is while the finger drags');
    const c = await at(-150, -150); await touch(Array.from({ length: 9 }, (_, i) => [c[0], c[1] - 170 * i / 8])); const s2 = await state();
    must(s2[0] === s1[0] && s2[1] === s1[1] && (await p.evaluate(() => window.scrollY)) - y0 > 80, 'a thumb that lands on the picture away from the board and flicks up scrolls the page and leaves the board (' + s2 + ')');
    must(errs.length === 0, 'no script error under the finger' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
