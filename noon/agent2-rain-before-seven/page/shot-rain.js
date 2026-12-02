/* shot-rain.js PAGE [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core and the data.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; nothing wider than the screen with every fold open; every button inside the screen and 44 px high; the
      changing lines keep one height and the foot of the page one place over forty settings (the longest wordings among them)
   B  at 390 wide, 150 settings reached by the page's own buttons and sliders: the three lines, the picture, the three labels, the sliders,
      the pressed buttons and the table of every hour are the core's
   C  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there): the answer, the picture and the hour's slider are in view
   D  real keys, clicks and a finger: an arrow key on a slider; the step buttons, round the clock for the hour and stopping at 1 and 12 for the wait;
      a click on a bar; the button back to the rhyme; Enter and Space on buttons; a finger's tap; a pointer over a bar shows the core's words and
      leaving takes them away
   E  with scripts off: the opening picture, words and table are there; the buttons and sliders have no box; a sentence says so
   F  a thumb that scrolls the page from a slider, a button, a step button or the picture changes nothing; a finger sliding along a slider moves it
   G  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   H  light and dark: the ground is light or dark; the chosen bar and another bar have the two blues of each (read from pixels)
   I  left alone the page changes nothing by itself */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const HERE = __dirname; const PAGE = path.resolve(process.argv[2]); const DATA = JSON.parse(fs.readFileSync(path.join(HERE, 'data.json'), 'utf8'));
const core = require(path.join(HERE, 'core.js')).init(DATA); const OUT = process.argv[3] || path.join(HERE, 'shots'); const URL = 'file://' + PAGE;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; if (fails <= 40) console.log('FAILED: ' + what); } }
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024];
let norm = null;                                                       /* a page that writes the core's pictures back as a browser does */
async function N(raw) { return await norm.evaluate(r => { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = r; return g.innerHTML; }, raw); }
async function read(p) { return await p.evaluate(() => { const g = id => document.getElementById(id); const pr = (id, a) => Array.from(g(id).querySelectorAll('button[' + a + ']')).filter(b => b.getAttribute('aria-pressed') === 'true').map(b => Number(b.getAttribute(a)));
  return { st: window.RAINSTATE ? window.RAINSTATE() : null, say: g('say').textContent, say2: g('say2').textContent, note: g('note').textContent, scene: g('scene').innerHTML, tip: g('tip').innerHTML, hlab: g('hlab').textContent, tlab: g('tlab').textContent, wlab: g('wlab').textContent,
    hour: Number(g('hour').value), wait: Number(g('wait').value), place: pr('place', 'data-c'), kind: pr('kind', 'data-q'), seas: pr('seas', 'data-s'),
    table: Array.from(g('tab').tBodies[0].rows).map(r => Array.from(r.cells).map(c => c.textContent)), on: Array.from(g('tab').tBodies[0].rows).map((r, i) => r.className === 'on' ? i + 1 : 0).filter(x => x) }; }); }
async function check(r, c, q, s, h, w, label) { const rec = core.rec(c, q), W = core.words(rec, s, h, w);
  must(r.st && r.st.c === c && r.st.q === q && r.st.rec === rec && r.st.s === s && r.st.h === h && r.st.wait === w, label + ': the page is at this setting (' + JSON.stringify(r.st) + ')');
  must(r.say === W[0], label + ': the bold sentence is "' + W[0] + '" (it is "' + r.say + '")');
  must(r.say2 === W[1], label + ': the line on all days is the core\'s ("' + r.say2 + '")');
  must(r.note === core.note(rec, s, h, w), label + ': the note is the core\'s ("' + r.note + '")');
  must(r.scene === await N(core.scene(rec, s, h, w)), label + ': the picture drawn is the core\'s');
  must(r.hlab === core.clock(h) && r.tlab === core.clock(core.later(h, w)) && r.wlab === w + (w === 1 ? ' hour on' : ' hours on') && r.hour === h && r.wait === w, label + ': the labels and sliders say the hour of the rain, the later hour and the wait (' + [r.hlab, r.tlab, r.wlab, r.hour, r.wait] + ')');
  must(r.place.length === 1 && r.place[0] === c && r.kind.length === 1 && r.kind[0] === q && r.seas.length === 1 && r.seas[0] === s, label + ': one button of each group is pressed, the right one (' + [r.place, r.kind, r.seas] + ')');
  must(JSON.stringify(r.table) === JSON.stringify(core.table(rec, s, w).map(x => x.map(String))) && r.on.length === 1 && r.on[0] === h, label + ': the table of every hour is the core\'s, with the chosen hour marked'); }
async function setTo(p, c, q, s, h, w) {                               /* by the page's own controls: buttons, then the sliders by keys */
  await p.locator('#place button[data-c="' + c + '"]').click(); await p.locator('#kind button[data-q="' + q + '"]').click(); await p.locator('#seas button[data-s="' + s + '"]').click();
  for (const [id, v] of [['hour', h], ['wait', w]]) { await p.locator('#' + id).focus(); let cur = await p.evaluate(i => Number(document.getElementById(i).value), id); let guard = 0;
    while (cur !== v && guard++ < 30) { await p.keyboard.press(cur < v ? 'ArrowRight' : 'ArrowLeft'); cur = await p.evaluate(i => Number(document.getElementById(i).value), id); } } }
(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    const ctx0 = await b.newContext(); norm = await ctx0.newPage(); await norm.setContent('<svg id="s"></svg>');
    /* the settings: the rhyme in each of the four records, the longest wordings, and others spread over everything */
    const longest = []; { const all = []; for (const r of core.RECS) for (let s = 0; s < 3; s++) for (let h = 1; h <= 24; h++) for (let w = 1; w <= 12; w++) all.push([core.words(r, s, h, w)[0].length + core.note(r, s, h, w).length, r, s, h, w]);
      all.sort((x, y) => y[0] - x[0]); for (const a of all.slice(0, 12)) longest.push([['uk', 'ub'].includes(a[1]) ? 0 : 1, ['de', 'uk'].includes(a[1]) ? 0 : 1, a[2], a[3], a[4]]); }
    const spread = []; let seed = 12345; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * n); };
    for (let c = 0; c < 2; c++) for (let q = 0; q < 2; q++) spread.push([c, q, 0, 7, 4]);
    while (spread.length < 150) spread.push([rnd(2), rnd(2), rnd(3), 1 + rnd(24), 1 + rnd(12)]);
    /* A, C */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      await check(await read(p), 0, 0, 0, 7, 4, Lb + ', as loaded');
      if (w === 390) { const budget = byline ? 660 : 612; const pos = await p.evaluate(() => ['say', 'pic', 'hour'].map(id => document.getElementById(id).getBoundingClientRect().bottom));
        console.log('   first screen at 390: the bold sentence ends at ' + pos[0].toFixed(1) + ', the picture at ' + pos[1].toFixed(1) + ', the hour\'s slider at ' + pos[2].toFixed(1) + ' px; budget ' + budget);
        must(pos[0] <= budget && pos[1] <= budget && pos[2] <= budget, Lb + ': the answer, the picture and the hour\'s slider are on the first screen (' + pos.map(v => v.toFixed(1)) + ' of ' + budget + ')'); await p.screenshot({ path: path.join(OUT, 'phone-first.png') }); }
      const btn = await p.evaluate(() => Array.from(document.querySelectorAll('button')).filter(x => x.getBoundingClientRect().width > 0).map(x => { const r = x.getBoundingClientRect(); return [r.left, r.right, r.height]; }));
      must(btn.length === 12 && btn.every(r => r[0] >= 0 && r[1] <= w + 0.5 && r[2] >= 43.5), Lb + ': the twelve buttons lie inside the screen and are 44 px high (' + JSON.stringify(btn.map(r => r.map(Math.round))) + ')');
      const hs = [];
      for (const [c, q, s, h, wt] of longest.concat(spread.slice(0, 28))) { await setTo(p, c, q, s, h, wt); const r = await read(p); must(r.st.rec === core.rec(c, q) && r.say === core.words(core.rec(c, q), s, h, wt)[0], Lb + ': a setting shows its sentence (' + [c, q, s, h, wt] + ')');
        hs.push(await p.evaluate(() => ['say', 'say2', 'note'].map(id => document.getElementById(id).getBoundingClientRect().height).concat([document.getElementById('foot').getBoundingClientRect().top + window.scrollY]))); }
      must(hs.every(x => x.every((v, i) => Math.abs(v - hs[0][i]) < 0.5)), Lb + ': the changing lines keep one height and the foot one place over ' + hs.length + ' settings (' + JSON.stringify([hs[0].map(Math.round), hs[hs.length - 1].map(Math.round)]) + ')');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const wide = await p.evaluate(() => { const out = []; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > 0 && r.right > W + 0.5 && !e.closest('.scroll') && !e.closest('svg')) out.push(e.tagName + ' ' + Math.round(r.right)); }); return [document.documentElement.scrollWidth, W, out.slice(0, 4)]; });
      must(wide[0] <= wide[1] && wide[2].length === 0, Lb + ': nothing is wider than the screen with every fold open (' + JSON.stringify(wide) + ')');
      const tb = await p.evaluate(() => { const e = document.querySelector('.scroll'); return [e.scrollWidth, e.clientWidth]; });
      must(w < 360 || tb[0] <= tb[1], Lb + ': the table of every hour fits its place without a sideways scroll (' + tb + ')');
      if (w === 390) await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true });
      must(errs.length === 0, Lb + ': no script error (' + errs.join(' ;; ').slice(0, 200) + ')'); await ctx.close();
    }
    /* B */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const seen = new Set();
      for (const [c, q, s, h, w] of spread) { await setTo(p, c, q, s, h, w); const r = await read(p); await check(r, c, q, s, h, w, 'setting ' + [core.PLACE[c], core.KIND[q], core.SEAS[s], h, w].join(', ')); seen.add(r.scene); }
      must(seen.size > 140, 'the 150 settings draw more than 140 different pictures (' + seen.size + ')'); await ctx.close(); }
    /* D */
    { const ctx = await b.newContext({ viewport: { width: 900, height: 900 }, hasTouch: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#hour').focus(); await p.keyboard.press('ArrowRight'); await check(await read(p), 0, 0, 0, 8, 4, 'an arrow key on the hour\'s slider');
      await p.locator('#hminus').click(); await p.locator('#hminus').click(); await check(await read(p), 0, 0, 0, 6, 4, 'the step button, twice back');
      for (let k = 0; k < 6; k++) await p.locator('#hminus').click(); await check(await read(p), 0, 0, 0, 24, 4, 'back past one o\'clock: midnight');
      await p.locator('#hplus').click(); await check(await read(p), 0, 0, 0, 1, 4, 'on past midnight: one o\'clock');
      for (let k = 0; k < 5; k++) await p.locator('#wminus').click(); await check(await read(p), 0, 0, 0, 1, 1, 'the wait stops at one hour');
      for (let k = 0; k < 14; k++) await p.locator('#wplus').click(); await check(await read(p), 0, 0, 0, 1, 12, 'the wait stops at twelve hours');
      await p.locator('#back').click(); await check(await read(p), 0, 0, 0, 7, 4, 'the button back to the rhyme');
      await p.locator('#kind button[data-q="1"]').focus(); await p.keyboard.press('Enter'); await check(await read(p), 0, 1, 0, 7, 4, 'Enter on "any drop"');
      await p.locator('#place button[data-c="1"]').focus(); await p.keyboard.press('Space'); await check(await read(p), 1, 1, 0, 7, 4, 'Space on "Germany"');
      await p.locator('#back').click(); await check(await read(p), 1, 1, 0, 7, 4, 'back to the rhyme keeps the country and what counts');
      const pb = await p.locator('#pic').boundingBox(); const k = pb.width / core.W;
      await p.mouse.click(pb.x + core.cx(15) * k, pb.y + core.py(30) * k); await check(await read(p), 1, 1, 0, 15, 4, 'a click on the bar of three in the afternoon');
      await p.mouse.move(pb.x + core.cx(20) * k, pb.y + core.py(20) * k); await p.waitForTimeout(80); let r = await read(p);
      must(r.st.hov === 20 && r.tip === await N(core.tipbox(core.rec(1, 1), 0, 20, 4)) && r.tip.includes(core.tip(core.rec(1, 1), 0, 20, 4)), 'a pointer over the bar of eight in the evening shows the core\'s words ("' + core.tip(core.rec(1, 1), 0, 20, 4) + '")');
      must(r.st.h === 15, 'a pointer over a bar chooses nothing');
      await p.mouse.move(pb.x + pb.width / 2, pb.y + pb.height + 150); await p.waitForTimeout(80); r = await read(p); must(r.st.hov === null && r.tip === '', 'the pointer gone, the words are gone');
      const bx = await p.locator('#seas button[data-s="2"]').boundingBox(); await p.touchscreen.tap(bx.x + bx.width / 2, bx.y + bx.height / 2); await p.waitForTimeout(150); await check(await read(p), 1, 1, 2, 15, 4, 'a finger\'s tap on "winter"');
      await p.touchscreen.tap(pb.x + core.cx(3) * k, pb.y + core.py(30) * k); await p.waitForTimeout(150); r = await read(p); await check(r, 1, 1, 2, 3, 4, 'a finger\'s tap on the bar of three in the morning'); must(r.tip === '', 'a tap leaves no pointer words');
      await ctx.close(); }
    /* E */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(URL); const R0 = core.rec(0, 0), W = core.words(R0, 0, 7, 4);
      must((await p.locator('#say').textContent()) === W[0] && (await p.locator('#say2').textContent()) === W[1] && (await p.locator('#note').textContent()) === core.note(R0, 0, 7, 4), 'no script: the rhyme\'s three lines are there');
      must((await p.locator('#scene .bar').count()) === 24 && (await p.locator('#scene .bar.on').count()) === 1 && (await p.locator('#scene .all').count()) === 1, 'no script: the picture is there, 24 bars, one of them chosen, and the line of all days');
      must((await p.locator('#tab tbody tr').count()) === 24 && (await p.locator('#tab tbody tr.on').count()) === 1, 'no script: the table of every hour is there');
      for (const sel of ['#rec', '#seas', '#hour', '#wait', '#hplus']) must((await p.locator(sel).boundingBox()) === null, 'no script: ' + sel + ' has no box');
      must(/The buttons and sliders need JavaScript/.test(await p.content()), 'no script: a sentence says what needs it'); await ctx.close(); }
    /* F */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const cdp = await ctx.newCDPSession(p);
      for (const [sel, fx, name] of [['#hour', 0.8, 'the hour\'s slider'], ['#wait', 0.85, 'the wait\'s slider'], ['#kind button[data-q="1"]', 0.5, 'a button'], ['#hplus', 0.5, 'a step button'], ['#pic', 0.7, 'the picture'], ['#back', 0.5, 'the button back to the rhyme']]) {
        await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(150);
        const before = await read(p), y0 = await p.evaluate(() => window.scrollY); const bx = await p.locator(sel).boundingBox(); const x = bx.x + bx.width * fx, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await read(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + name + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(JSON.stringify(after) === JSON.stringify(before), 'thumb on ' + name + ': a scrolling thumb changes nothing (' + JSON.stringify(before.st) + ' then ' + JSON.stringify(after.st) + ')'); }
      await p.evaluate(() => document.getElementById('hour').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      const bx = await p.locator('#hour').boundingBox(); const y = bx.y + bx.height / 2; const before = await read(p);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: bx.x + bx.width * 0.3, y }] });
      for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: bx.x + bx.width * (0.3 + 0.06 * k), y }] }); await p.waitForTimeout(16); }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(200); const after = await read(p);
      must(before.st.h === 7 && after.st.h >= 16 && after.st.h <= 22, 'a finger sliding along the hour\'s slider moves the hour to where it stops (' + before.st.h + ' to ' + after.st.h + ')'); await check(after, 0, 0, 0, after.st.h, 4, 'after the sliding finger');
      await ctx.close(); }
    /* G */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(100);
      const words = await p.evaluate(() => { const t = id => (document.getElementById(id) || { textContent: '' }).textContent.replace(/\s+/g, ' ').trim(); const o = { title: document.title, h1: document.querySelector('h1').textContent, description: document.querySelector('meta[name=description]').getAttribute('content'), lead: t('lead'), picture: t('pic-t'), foot: t('foot'),
          buttons: Array.from(document.querySelectorAll('button')).map(x => x.textContent + (x.getAttribute('aria-label') ? ' [' + x.getAttribute('aria-label') + ']' : '')).join(' | '), groups: ['place', 'kind', 'seas'].map(i => document.getElementById(i).getAttribute('aria-label')).join(' | '),
          sliders: ['hour', 'wait'].map(i => document.getElementById(i).getAttribute('aria-label')).join(' | '), labels: Array.from(document.querySelectorAll('.rail .lab')).map(e => e.firstChild.textContent.trim()).join(' | '), thead: document.querySelector('#tab thead').textContent.replace(/\s+/g, ' ').trim() };
        let k = 0; document.querySelectorAll('body > ul, details').forEach(e => { const c = e.cloneNode(true); c.querySelectorAll('tbody').forEach(x => x.remove()); o['part' + (k++)] = c.textContent.replace(/\s+/g, ' ').trim(); }); return o; });
      const pf = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pf, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of unchanging words'); }
      const pinned = fs.existsSync(pf) ? JSON.parse(fs.readFileSync(pf, 'utf8')) : {}; const diff = Object.keys(Object.assign({}, pinned, words)).filter(k => pinned[k] !== words[k]);
      must(diff.length === 0 && Object.keys(words).length >= 18, 'the unchanging words are the pinned ones (' + Object.keys(words).length + ' pieces; different: ' + diff.join(', ') + ')'); await ctx.close(); }
    /* H */
    for (const scheme of ['light', 'dark']) { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, colorScheme: scheme, deviceScaleFactor: 1 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      const pos = await p.evaluate(({ W, x7, x3, y }) => { const r = document.getElementById('pic').getBoundingClientRect(); const k = r.width / W; return [[4, r.top + 5], [r.left + x7 * k, r.top + y * k], [r.left + x3 * k, r.top + y * k]]; }, { W: core.W, x7: core.cx(7), x3: core.cx(3), y: core.py(20) });
      const shot = await p.screenshot({ clip: { x: 0, y: 0, width: 390, height: 760 } }); const px = await p.evaluate(async ({ b64, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0); return pts.map(q => Array.from(x.getImageData(Math.round(q[0]), Math.round(q[1]), 1, 1).data).slice(0, 3)); }, { b64: shot.toString('base64'), pts: pos });
      const lum = v => 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; const want = scheme === 'light' ? [[42, 120, 214], [134, 182, 239]] : [[57, 135, 229], [24, 79, 149]]; const near = (a, c) => a.every((v, i) => Math.abs(v - c[i]) <= 3);
      must(scheme === 'light' ? lum(px[0]) > 200 : lum(px[0]) < 60, scheme + ': the page\'s ground is ' + scheme + ' (' + px[0] + ')');
      must(near(px[1], want[0]) && near(px[2], want[1]), scheme + ': the chosen bar and another bar have the two blues (' + px[1] + ' and ' + px[2] + ')'); await ctx.close(); }
    /* I */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const a = await read(p); await p.waitForTimeout(700); const c = await read(p);
      must(JSON.stringify(a) === JSON.stringify(c), 'left alone the page changes nothing by itself'); await ctx.close(); }
    await b.close();
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed'); process.exit(fails ? 1 : 0);
  } catch (e) { console.log('STOPPED: ' + String(e).slice(0, 300)); console.log('PAGE TEST: ' + asserts + ' assertions, ' + (fails + 1) + ' failed (the test stopped)'); if (b) await b.close(); process.exit(2); }
})();
