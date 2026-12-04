// node shot-fall.js PAGE.html OUT-DIR : the page "Fall or fail?" driven as a phone at three widths, and held against the table it draws
// (../page-data.json) and the study's figures (../numbers.json).  Ends "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const PAGE = 'file://' + path.resolve(process.argv[2]), OUT = process.argv[3] || '.';
const ROWS = JSON.parse(fs.readFileSync(path.join(__dirname, '../page-data.json'), 'utf8')), N = JSON.parse(fs.readFileSync(path.join(__dirname, '../numbers.json'), 'utf8'));
const F = require('./core.js').FALL;
(async () => {
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
  const b = await chromium.launch();
  const settled = p => p.waitForFunction(() => document.body.getAttribute('data-settled') === '1', null, { timeout: 8000 });
  const st = p => p.evaluate(() => window.__fall.state());
  const txt = (p, id) => p.$eval('#' + id, e => e.textContent);
  for (const W of [390, 360, 320]) { try {
    const ctx = await b.newContext({ viewport: { width: W, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(PAGE); await settled(p);
    // as it opens: the question, the two answers, the picture without names, the slider locked
    const o = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = id => { const r = document.getElementById(id).getBoundingClientRect(); return [Math.round(r.top - h), Math.round(r.bottom - h), Math.round(r.height), Math.round(r.right)]; };
      return { guess: f('guess'), pic: f('pic'), when: f('when'), say: f('say'), note: f('note'), wide: document.documentElement.scrollWidth, blank: document.getElementById('blank').textContent, dis: document.getElementById('when').disabled,
        fills: [...document.querySelectorAll('#pic path')].map(e => e.getAttribute('fill')), keys: [document.getElementById('l-up').getAttribute('visibility'), document.getElementById('l-dn').getAttribute('visibility')],
        say: document.getElementById('say').textContent, note: document.getElementById('note').textContent, btn: [...document.querySelectorAll('#guess button')].map(e => [e.textContent, Math.round(e.getBoundingClientRect().height)]), paths: document.querySelectorAll('#pic path').length }; });
    must(o.when[1] <= 596, 'the slider ends within the first screen at ' + W + ' (' + o.when[1] + ' below the top of the heading)');
    must(o.wide <= W, 'nothing is wider than the screen at ' + W + ' (' + o.wide + ')');
    must(o.dis === true && o.fills.every(f => f === 'var(--grey)') && o.keys.join() === 'hidden,hidden', 'before the guess the slider is locked and the picture names neither side (' + W + ')');
    must(/^f\s*_\s*_\s*l$/.test(o.blank.replace(/ /g, ' ')) && o.say === 'Guess first.' && o.note.includes('which wording is which'), 'before the guess the word is a blank and the lines under the picture say to guess (' + W + ')');
    must(await p.$eval('#more', e => e.hidden) && !(await p.evaluate(() => document.body.innerText)).includes('He said fall'), 'before the guess the answer is nowhere to be read (' + W + ')');
    must(o.btn.length === 2 && o.btn[0][0] === 'fall' && o.btn[1][0] === 'fail' && o.btn.every(x => x[1] >= 44), 'two answers, fall and fail, each tall enough to tap (' + W + ': ' + JSON.stringify(o.btn) + ')');
    must(o.paths === 66, 'the picture has a bar above and a bar below for each of the 33 spans (' + o.paths + ')');
    // a tap on the picture before the guess changes nothing
    const box = await p.$eval('#pic', e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
    await p.touchscreen.tap(box[0] + box[2] * 0.6, box[1] + box[3] * 0.5); must((await st(p)).guessed === null && (await st(p)).i === 1 && (await txt(p, 'say')) === 'Guess first.', 'a tap on the picture before the guess changes nothing (' + W + ')');
    // the guess
    const pos0 = await p.evaluate(() => ['pic', 'when', 'say', 'note'].map(id => Math.round(document.getElementById(id).getBoundingClientRect().top + window.scrollY)));
    await p.tap(W === 360 ? '#g-fall' : '#g-fail'); await p.waitForTimeout(80); const g = W === 360 ? 'fall' : 'fail';
    const a = await p.evaluate(() => ({ v: document.getElementById('verdict').textContent, vh: document.getElementById('verdict').hidden, gh: document.getElementById('guess').hidden, blank: document.getElementById('blank').textContent, dis: document.getElementById('when').disabled, val: document.getElementById('when').value,
      keys: [document.getElementById('l-up').getAttribute('visibility'), document.getElementById('l-dn').getAttribute('visibility')], up: [...document.querySelectorAll('#pic path.up')].map(e => [e.getAttribute('fill'), e.getAttribute('opacity')]), dn: [...document.querySelectorAll('#pic path.dn')].map(e => [e.getAttribute('fill'), e.getAttribute('opacity')]),
      pos: ['pic', 'when', 'say', 'note'].map(id => Math.round(document.getElementById(id).getBoundingClientRect().top + window.scrollY)), vlines: Math.round(document.getElementById('verdict').getBoundingClientRect().height / parseFloat(getComputedStyle(document.getElementById('verdict')).lineHeight)) }));
    must(a.gh && !a.vh && a.v === F.VERDICT[g] && (g === 'fall' ? a.v.startsWith('✓') : a.v.startsWith('✗')) && /fall/i.test(a.v) && a.v.includes('two in three') && a.blank === 'fall', 'the guess ' + g + ' gets its verdict, with a tick for fall and a cross for fail, and the blank is filled with fall (' + W + ')');
    must(JSON.stringify(a.pos) === JSON.stringify(pos0), 'nothing under the question moves at the guess (' + W + ': ' + pos0 + ' -> ' + a.pos + ')');
    must(a.vlines <= 3, 'the verdict is three lines at most (' + W + ': ' + a.vlines + ')');
    const i65 = ROWS.findIndex(r => r.y === 1865);
    must(!(await p.$eval('#more', e => e.hidden)) && (await p.evaluate(() => document.body.innerText)).includes('He said fall'), 'after the guess the four points and the folds are there (' + W + ')');
    must(!a.dis && +a.val === i65 && (await st(p)).y === 1865, 'after the guess the slider is free and stands at 1865 to 1869 (' + W + ')');
    must(a.keys.join() === 'visible,visible' && a.up.every(x => x[0] === 'var(--s1)') && a.dn.every(x => x[0] === 'var(--s2)'), 'after the guess fall is one colour above the line, fail another below, and both are named (' + W + ')');
    must(a.up.every((x, i) => (+x[1] === 1) === (i === i65)) && a.dn.every((x, i) => (+x[1] === 1) === (i === i65)), 'only the span shown stands out (' + W + ')');
    must((await txt(p, 'say')) === F.count(ROWS[i65]) && (await txt(p, 'note')) === F.note(ROWS[i65]) && (await txt(p, 'say')).includes(ROWS[i65].fall + ' with fall, ' + ROWS[i65].fail + ' with fail'), 'the lines under the picture give that span\'s counts from the table and its note (' + W + ')');
    // the bars are the table's
    const geo = await p.evaluate(() => [...document.querySelectorAll('#pic path.up')].map((e, i) => { const u = e.getAttribute('d') ? e.getBBox() : { height: 0, width: 0, x: 0 }, d0 = document.querySelectorAll('#pic path.dn')[i], d = d0.getAttribute('d') ? d0.getBBox() : { height: 0 }; return [u.height, d.height]; }));
    const top = Math.max(...ROWS.map(r => Math.max(r.fall, r.fail)));
    must(geo.every((x, i) => Math.abs(x[0] - 80 * ROWS[i].fall / top) < 0.6 && Math.abs(x[1] - 80 * ROWS[i].fail / top) < 0.6), 'every bar is as tall as its count in the table asks (' + W + ')');
    // the slider, by its own keys, and the room kept under it
    const posA = await p.evaluate(() => Math.round(document.querySelector('p.small').getBoundingClientRect().top + window.scrollY));
    await p.focus('#when'); for (let k = 0; k < 8; k++) await p.keyboard.press('ArrowRight'); let s = await st(p);
    must(s.i === i65 + 8 && (await txt(p, 'say')) === F.count(ROWS[i65 + 8]) && (await txt(p, 'note')) === F.note(ROWS[i65 + 8]), 'eight steps to the right on the slider show the span eight further on (' + W + ': ' + (await txt(p, 'say')) + ')');
    let moved = false; for (const i of [0, 2, 5, 9, 16, 24, 32]) { await p.$eval('#when', (e, v) => { e.value = String(v); e.dispatchEvent(new Event('input', { bubbles: true })); }, i);
      if ((await txt(p, 'say')) !== F.count(ROWS[i]) || (await txt(p, 'note')) !== F.note(ROWS[i])) must(false, 'the span ' + ROWS[i].y + ' shows its own counts and note (' + W + ')');
      if ((await p.evaluate(() => Math.round(document.querySelector('p.small').getBoundingClientRect().top + window.scrollY))) !== posA) moved = true; }
    must(!moved, 'nothing under the two lines moves as the span changes (' + W + ')'); n += 0;
    must((await p.$eval('#pic-t', e => e.textContent)).includes(F.count(ROWS[32])), 'the picture\'s own description names the span shown (' + W + ')');
    // a tap on a bar picks its span; a tap far to the left picks the first
    const box2 = await p.$eval('#pic', e => { e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
    const bx = F.bars(ROWS); for (const i of [9, 20]) { await p.touchscreen.tap(box2[0] + (bx[i].x + bx[i].w / 2) / F.W * box2[2], box2[1] + box2[3] * 0.5); await p.waitForTimeout(60); must((await st(p)).i === i && +(await p.$eval('#when', e => e.value)) === i, 'a tap on the bar of ' + ROWS[i].y + ' shows it and moves the slider there (' + W + ')'); }
    // the figures in the words are the study's
    const body = await p.evaluate(() => document.body.textContent.replace(/\s+/g, ' '));
    must(body.includes('found ' + N.y65 + ' times, ' + N.y65_fail + ' of them with fail') && body.includes('I find it ' + N.pre_all + ' times') && body.includes('picked at random, ' + N.nb_fail_alone + ' quote it alone') && body.includes('of forty with fall, only ' + N.nb_fall_alone + ' do.') && body.includes(N.printings + ' printings') && body.includes('pictures of ' + N.eye_lot + ' pages') && body.includes('I corrected ' + N.dates_checked + ' that I found.') && body.includes('(' + N.pic_n + ' of them, with a year and a word, are in the picture)') && body.includes(N.pic_n + ' with a year'), 'the page\'s figures are the study\'s (' + W + ')');
    must(N.pic_n === ROWS.reduce((t, r) => t + r.fall + r.fail, 0) && N.y65 === ROWS[i65].fall + ROWS[i65].fail && N.y65_fail === ROWS[i65].fail, 'and the study\'s figures are the table\'s');
    // the folds: the table of numbers is the picture's table; the three wordings
    await p.$eval('#f-num', e => { e.open = true; }); const tab = await p.$$eval('#numbers tr', rs => rs.slice(1).map(r => [...r.children].map(c => c.textContent)));
    must(tab.length === 33 && tab.every((r, i) => r[0] === ROWS[i].y + ' to ' + (ROWS[i].y + 4) && +r[1] === ROWS[i].fall && +r[2] === ROWS[i].fail), 'the fold\'s table has the 33 spans with the picture\'s counts (' + W + ')');
    await p.$eval('#f-born', e => { e.open = true; }); const born = await p.$$eval('#wordings li span.k', es => es.map(e => +e.textContent));
    must(born.join() === [N.f_I, N.f_which_we, N.f_poss, N.f_that_we, N.f_today].join() && body.includes('whole paragraph could be read: ' + N.pf + ' with fail'), 'the five wordings have the study\'s counts (' + born + ')');
    await p.$eval('#f-how', e => { e.open = true; }); must(body.includes('I wrote down ' + N.lines + ' things I expected to find') && body.includes(N.held + ' came true'), 'the sheet\'s tally is the study\'s (' + W + ')');
    const wide2 = await p.evaluate(() => [document.documentElement.scrollWidth, ...[...document.querySelectorAll('table, img, #pic, #when')].map(e => Math.round(e.getBoundingClientRect().right))]);
    must(wide2.every(x => x <= W), 'with the folds open nothing is wider than the screen at ' + W + ' (' + wide2.join(',') + ')');
    const img = await p.$eval('#strip', e => [e.complete, e.naturalWidth, e.alt.length, Math.round(e.getBoundingClientRect().width)]); must(img[0] && img[1] > 600 && img[2] > 80 && img[3] > 200, 'the strip of the newspaper is there, with its words for one who cannot see it (' + img + ')');
    must((await p.$eval('a[href="README.md"]', e => e.textContent)).length > 3, 'the page leads to the write-up');
    must(errs.length === 0, 'no script error at ' + W + (errs.length ? ': ' + errs[0] : ''));
    if (W === 390) { await p.$eval('h1', e => e.scrollIntoView()); await p.$eval('#f-num', e => { e.open = false; }); await p.$eval('#f-born', e => { e.open = false; }); await p.$eval('#f-how', e => { e.open = false; }); await p.screenshot({ path: path.join(OUT, 'shot-390.png') }); }
    await ctx.close();
  } catch (e) { must(false, 'the page can be driven at ' + W + ' (the test stopped: ' + String(e).split('\n')[0].slice(0, 100) + ')'); } }
  // a thumb, by raw touches: over the slider it leaves the slider where it was; over the picture it scrolls the page and picks nothing; a finger along the slider moves it
  try { const ctx = await b.newContext({ viewport: { width: 390, height: 700 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(PAGE); await settled(p); await p.tap('#g-fall'); await p.waitForTimeout(80);
    const cdp = await ctx.newCDPSession(p); const touch = async pts => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: pts[0][0], y: pts[0][1] }] }); for (const q of pts.slice(1)) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q[0], y: q[1] }] }); await p.waitForTimeout(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250); };
    const rect = async id => p.$eval('#' + id, e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
    for (const f of [0.2, 0.8]) { await p.evaluate(() => window.scrollTo(0, 0)); const r = await rect('when'), s0 = await st(p), y0 = await p.evaluate(() => window.scrollY);
      await touch(Array.from({ length: 9 }, (_, k) => [r[0] + r[2] * f, r[1] + r[3] / 2 - 160 * k / 8])); const s1 = await st(p);
      must(s1.i === s0.i && +(await p.$eval('#when', e => e.value)) === s0.i, 'a thumb that lands on the slider at ' + f + ' of its width and flicks up leaves it where it was (' + s0.i + ' -> ' + s1.i + ')'); }
    await p.evaluate(() => window.scrollTo(0, 0)); let r = await rect('pic'), s0 = await st(p), y0 = await p.evaluate(() => window.scrollY);
    await touch(Array.from({ length: 9 }, (_, k) => [r[0] + r[2] * 0.7, r[1] + r[3] * 0.8 - 170 * k / 8])); let s1 = await st(p);
    must(s1.i === s0.i && (await p.evaluate(() => window.scrollY)) - y0 > 80, 'a thumb that lands on the picture and flicks up scrolls the page and picks nothing (' + s0.i + ' -> ' + s1.i + ')');
    await p.evaluate(() => window.scrollTo(0, 0)); r = await rect('when'); await touch(Array.from({ length: 13 }, (_, k) => [r[0] + r[2] * (0.1 + 0.6 * k / 12), r[1] + r[3] / 2])); s1 = await st(p);
    must(s1.i >= 20 && s1.i <= 25 && (await txt(p, 'say')) === F.count(ROWS[s1.i]), 'a finger that slides along the slider moves it, and the lines follow (' + s1.i + ')');
    must(errs.length === 0, 'no script error under the thumb' + (errs.length ? ': ' + errs[0] : '')); await ctx.close(); } catch (e) { must(false, 'the page can be driven by a thumb (the test stopped: ' + String(e).split('\n')[0].slice(0, 100) + ')'); }
  // a mouse over the picture picks the span under it; in the dark the two colours are the dark ones
  try { const ctx = await b.newContext({ viewport: { width: 900, height: 800 }, colorScheme: 'dark' }); const p = await ctx.newPage(); await p.goto(PAGE); await settled(p); await p.click('#g-fail');
    const r = await p.$eval('#pic', e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.width, q.height]; }), bx = F.bars(ROWS);
    await p.mouse.move(r[0] + (bx[28].x + bx[28].w / 2) / F.W * r[2], r[1] + r[3] * 0.3); await p.waitForTimeout(60); must((await st(p)).i === 28, 'a mouse over a bar shows its span');
    const col = await p.evaluate(() => [getComputedStyle(document.documentElement).getPropertyValue('--s1').trim(), getComputedStyle(document.documentElement).getPropertyValue('--s2').trim(), getComputedStyle(document.body).backgroundColor]);
    must(col[0] === '#3987e5' && col[1] === '#d95926' && col[2] === 'rgb(26, 26, 25)', 'in the dark the page and the two colours are the dark ones (' + col.join(' ') + ')'); await ctx.close(); } catch (e) { must(false, 'the page can be driven by a mouse (the test stopped: ' + String(e).split('\n')[0].slice(0, 100) + ')'); }
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
