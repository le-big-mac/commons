/* shot-quote.js PAGE [OUTDIR] -- drive the page as built, in a headless browser, and hold it against the core and the data.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.
   A  at fourteen widths: no script error; as loaded the first saying's two forms are on the buttons, nothing is answered, the picture is its empty
      frame and "next" cannot be pressed;
      through all nineteen sayings, before and after a choice, the three changing lines keep one height and the "next" button and the foot of the
      page one place; the buttons lie inside the screen and are 44 px high; nothing is wider than the screen with every fold open
   B  at 390 wide, all nineteen sayings played by the page's own buttons, a seeded mix of right and wrong choices: after each choice the answer, the
      two legend sentences, the picture, the heavy and the struck-through button, the tally and the place are the core's; a second press changes
      nothing; after the nineteenth the button leads round to the first, which still shows its answer
   B' the marks after a choice, measured: the original heavy with a tick in its corner; a wrong choice struck through with a cross
   C  on a phone's first screen (390 by 660, less 48 for the site's line if it is not there): both forms of the first saying are in view
   D  "next", pressed from below the game, brings the new question back into view; real keys, clicks and a finger: Enter and Space on a form; a finger's tap; a pointer over the picture shows the core's words for the decade and
      leaving takes them away; before a choice the picture shows nothing under a pointer
   E  with scripts off: the game has no box and a sentence says so; the picture of all nineteen and the table are there and are the core's
   F  a thumb that scrolls the page from a form's button, the "next" button or the picture changes nothing
   G  the words that do not change are the pinned ones (pinned-words.json; PIN=yes writes them)
   H  light and dark: the ground is light or dark; the two lines' end marks have the two hues of each (read from pixels)
   I  left alone the page changes nothing by itself
   J  the picture of all nineteen in the page is the core's, and its table's rows are the core's */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const HERE = __dirname; const PAGE = path.resolve(process.argv[2]); const DATA = JSON.parse(fs.readFileSync(path.join(HERE, 'data.json'), 'utf8'));
const core = require(path.join(HERE, 'core.js')).init(DATA); const OUT = process.argv[3] || path.join(HERE, 'shots'); const URL = 'file://' + PAGE; const SEQ = DATA.seq;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; if (fails <= 40) console.log('FAILED: ' + what); } }
const WIDTHS = [320, 340, 360, 375, 390, 393, 412, 430, 480, 540, 600, 640, 768, 1024];
const WORDS = JSON.parse(fs.readFileSync(path.join(HERE, 'words.json'), 'utf8'));
let norm = null;                                                       /* a page that writes the core's pictures back as a browser does */
async function N(raw) { return await norm.evaluate(r => { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = r; return g.innerHTML; }, raw); }
async function read(p) { return await p.evaluate(() => { const g = id => document.getElementById(id); const bt = k => { const e = g('b' + k); return { text: e.textContent, cls: e.className, pressed: e.getAttribute('aria-pressed') }; };
  return { st: window.QUOTESTATE ? window.QUOTESTATE() : null, where: g('where').textContent, b: [bt(0), bt(1)], ans: g('ans').textContent, say: g('say').textContent, say2: g('say2').textContent, note: g('note').textContent, scene: g('scene').innerHTML, tip: g('tip').innerHTML,
    next: g('next').textContent, nextOff: g('next').disabled, tally: g('tally').textContent }; }); }
async function checkOpen(r, pos, good, done, label) { const i = SEQ[pos], bt = core.buttons(i);
  must(r.st && r.st.pos === pos && r.st.saying === i && r.st.pick === undefined && r.st.good === good && r.st.done === done, label + ': the page is at this saying, unanswered (' + JSON.stringify(r.st) + ')');
  must(r.where === core.place(pos) + ': which is the original wording?', label + ': the place and the question are said ("' + r.where + '")');
  must(r.b[0].text === bt[0] && r.b[1].text === bt[1] && r.b.every(x => x.cls === '' && x.pressed === 'false'), label + ': the two forms stand on the buttons, neither marked (' + JSON.stringify(r.b) + ')');
  must(r.ans === '' && r.say === '' && r.say2 === '' && r.note === '' && r.scene === await N(core.blank(WORDS.wait1, WORDS.wait2)) && !r.scene.includes('<path') && r.tip === '', label + ': no answer, no sentences, and the picture\'s empty frame with its two waiting lines before a choice');
  must(r.nextOff === true && r.tally === core.tally(good, done), label + ': "next" cannot be pressed; the tally is the core\'s ("' + r.tally + '")'); }
async function checkDone(r, pos, pick, good, done, label) { const i = SEQ[pos], bt = core.buttons(i), W = core.words(i, pick), rt = core.right(i);
  must(r.st && r.st.pos === pos && r.st.saying === i && r.st.pick === pick && r.st.good === good && r.st.done === done, label + ': the page is at this saying with this choice (' + JSON.stringify(r.st) + ')');
  must(r.b[0].text === bt[0] && r.b[1].text === bt[1], label + ': the two forms stand on the buttons');
  must(r.b[rt].cls === 'true' + (pick === rt ? ' picked' : '') && r.b[1 - rt].cls === 'false' + (pick === 1 - rt ? ' picked' : ''), label + ': the author\'s words are the heavy button, the other is the false one, the chosen one is marked chosen (' + r.b.map(x => x.cls) + ')');
  must(r.b[pick].pressed === 'true' && r.b[1 - pick].pressed === 'false', label + ': the chosen button says it is pressed');
  must(r.ans === W[0], label + ': the answer is "' + W[0] + '" (it is "' + r.ans + '")');
  must(r.say === W[1] && r.say2 === W[2], label + ': the two legend sentences are the core\'s ("' + r.say + '" / "' + r.say2 + '")');
  must(r.note === core.note(i) && r.note.length > 40, label + ': the note under them is the core\'s ("' + r.note + '")');
  must(r.scene === await N(core.scene(i)), label + ': the picture drawn is the core\'s');
  must(r.nextOff === false && r.next === (pos === core.count() - 1 ? 'again from the first ›' : 'the next saying ›') && r.tally === core.tally(good, done), label + ': "next" can be pressed and says where it leads; the tally is "' + core.tally(good, done) + '" (' + r.next + ' / ' + r.tally + ')'); }
(async () => {
  let b;
  try {
    b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
    const src = fs.readFileSync(PAGE, 'utf8'); const byline = /class="noon-by"/.test(src);
    const ctx0 = await b.newContext(); norm = await ctx0.newPage(); await norm.setContent('<svg id="s"></svg>');
    let seed = 1926; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * n); };
    const PICKS = SEQ.map(() => rnd(2));
    /* A, C */
    for (const w of WIDTHS) {
      const ctx = await b.newContext({ viewport: { width: w, height: 660 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(URL); await p.waitForTimeout(150); const Lb = 'width ' + w;
      await checkOpen(await read(p), 0, 0, 0, Lb + ', as loaded');
      if (w === 390) { const budget = byline ? 660 : 612; const pos = await p.evaluate(() => ['b0', 'b1'].map(id => document.getElementById(id).getBoundingClientRect().bottom));
        console.log('   first screen at 390: the first form ends at ' + pos[0].toFixed(1) + ', the second at ' + pos[1].toFixed(1) + ' px; budget ' + budget);
        must(pos[0] <= budget && pos[1] <= budget, Lb + ': both forms of the first saying are on the first screen (' + pos.map(v => v.toFixed(1)) + ' of ' + budget + ')'); await p.screenshot({ path: path.join(OUT, 'phone-first.png') }); }
      const hs = []; const geo = () => p.evaluate(() => ['ans', 'say', 'say2', 'note'].map(id => document.getElementById(id).getBoundingClientRect().height).concat([document.getElementById('next').getBoundingClientRect().top - document.getElementById('ans').getBoundingClientRect().top, document.getElementById('foot').getBoundingClientRect().top - document.getElementById('next').getBoundingClientRect().top]));
      const tops = [];                                                  /* the two forms' buttons differ in height from saying to saying: what is under them is measured from the answer line down */
      for (let pos = 0; pos < core.count(); pos++) { hs.push(await geo());
        const btn = await p.evaluate(() => ['b0', 'b1', 'next'].map(id => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left, r.right, r.height]; }));
        must(btn.every(r => r[0] >= 0 && r[1] <= w + 0.5 && r[2] >= 43.5), Lb + ', saying ' + (pos + 1) + ': the three buttons lie inside the screen and are 44 px high (' + JSON.stringify(btn.map(r => r.map(Math.round))) + ')');
        await p.locator('#b' + PICKS[pos]).click(); hs.push(await geo()); tops.push(await p.evaluate(() => document.getElementById('forms').getBoundingClientRect().height));
        const r = await read(p); must(r.ans === core.words(SEQ[pos], PICKS[pos])[0], Lb + ': saying ' + (pos + 1) + ' shows its answer');
        if (w === 390 && pos === 0) await p.screenshot({ path: path.join(OUT, 'phone-picked.png'), fullPage: true });
        await p.locator('#next').click(); }
      must(hs.every(x => x.every((v, i) => Math.abs(v - hs[0][i]) < 0.5)), Lb + ': the changing lines keep one height, and "next" and the foot one distance below the answer line, over all nineteen sayings before and after a choice (' + JSON.stringify([hs[0].map(Math.round), hs[hs.length - 1].map(Math.round)]) + ')');
      await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(80);
      const wide = await p.evaluate(() => { const out = []; const W = document.documentElement.clientWidth; document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > 0 && r.right > W + 0.5 && !e.closest('.scroll') && !e.closest('svg')) out.push(e.tagName + ' ' + Math.round(r.right)); }); return [document.documentElement.scrollWidth, W, out.slice(0, 4)]; });
      must(wide[0] <= wide[1] && wide[2].length === 0, Lb + ': nothing is wider than the screen with every fold open (' + JSON.stringify(wide) + ')');
      if (w === 390) await p.screenshot({ path: path.join(OUT, 'phone-open.png'), fullPage: true });
      must(errs.length === 0, Lb + ': no script error (' + errs.join(' ;; ').slice(0, 200) + ')'); await ctx.close();
    }
    /* B */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const seen = new Set(); let good = 0, done = 0;
      for (let pos = 0; pos < core.count(); pos++) { const i = SEQ[pos], k = PICKS[pos];
        await checkOpen(await read(p), pos, good, done, 'saying ' + (pos + 1) + ', before a choice');
        await p.locator('#next').click({ force: true }).catch(() => {}); must((await read(p)).st.pos === pos, 'saying ' + (pos + 1) + ': "next" does nothing before a choice');
        await p.locator('#b' + k).click(); done++; if (k === core.right(i)) good++;
        let r = await read(p); await checkDone(r, pos, k, good, done, 'saying ' + (pos + 1) + ', choice ' + k); seen.add(r.scene);
        await p.locator('#b' + (1 - k)).click(); await p.locator('#b' + k).click(); r = await read(p); await checkDone(r, pos, k, good, done, 'saying ' + (pos + 1) + ', pressed again');
        await p.locator('#next').click(); }
      must(seen.size === core.count(), 'the nineteen sayings draw nineteen different pictures (' + seen.size + ')');
      must(good > 3 && good < 16, 'the seeded choices are a mix of right and wrong (' + good + ' right of ' + done + ')');
      await checkDone(await read(p), 0, PICKS[0], good, done, 'round to the first saying, which keeps its answer');
      await ctx.close(); }
    /* the marks after a choice, measured and not supposed: the original heavy with a tick in its corner; a wrong choice struck through with a cross in its corner */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 900 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      const wrongK = 1 - core.right(SEQ[0]); await p.locator('#b' + wrongK).click(); await p.waitForTimeout(100);
      const st = await p.evaluate(() => [0, 1].map(k => { const e = document.getElementById('b' + k); const cs = getComputedStyle(e), bf = getComputedStyle(e, '::before'); const r = e.getBoundingClientRect();
        return { cls: e.className, weight: Number(cs.fontWeight), deco: cs.textDecorationLine, mark: bf.content, pos: bf.position, right: parseFloat(bf.right), top: parseFloat(bf.top), bw: parseFloat(bf.width), w: r.width, h: r.height, border: parseFloat(cs.borderTopWidth) }; }));
      const T = st[core.right(SEQ[0])], F = st[wrongK];
      must(T.weight >= 600 && T.mark === '"\u2713"' && T.pos === 'absolute' && T.right > 0 && T.right < 20 && T.top >= 0 && T.top < 12 && T.border >= 2 && T.deco === 'none', 'after a wrong choice the original is heavy, with a tick in its upper right corner and a thicker edge (' + JSON.stringify(T) + ')');
      must(F.cls === 'false picked' && F.deco === 'line-through' && F.mark === '"\u2717"' && F.pos === 'absolute' && F.right > 0 && F.right < 20 && F.top >= 0 && F.top < 12 && F.weight < 600, 'the wrong choice is struck through, with a cross in its upper right corner (' + JSON.stringify(F) + ')');
      await p.locator('#next').click(); await p.locator('#b' + core.right(SEQ[1])).click(); await p.waitForTimeout(100);
      const st2 = await p.evaluate(() => [0, 1].map(k => { const e = document.getElementById('b' + k); return { deco: getComputedStyle(e).textDecorationLine, mark: getComputedStyle(e, '::before').content }; }));
      must(st2[core.right(SEQ[1])].mark === '"\u2713"' && st2[1 - core.right(SEQ[1])].deco === 'none' && ['none', 'normal', '""'].includes(st2[1 - core.right(SEQ[1])].mark), 'after a right choice the other form has no cross and is not struck through (' + JSON.stringify(st2) + ')');
      await ctx.close(); }
    /* on a phone, "next" is pressed from far below the question: the new question and both its forms must come back into view */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#b0').click(); await p.locator('#next').scrollIntoViewIfNeeded(); await p.waitForTimeout(100);
      const before = await p.evaluate(() => [window.scrollY, document.getElementById('where').getBoundingClientRect().top]);
      await p.locator('#next').click(); await p.waitForTimeout(200);
      const after = await p.evaluate(() => [window.scrollY, document.getElementById('where').getBoundingClientRect().top, document.getElementById('b1').getBoundingClientRect().bottom, window.innerHeight]);
      must(before[0] > 100 && before[1] < 0, 'on a phone the "next" button lies so far down that the question is off the screen when it is pressed (scrolled ' + Math.round(before[0]) + ', question at ' + Math.round(before[1]) + ')');
      must(after[1] >= 0 && after[1] < 60 && after[2] <= after[3], 'on a phone "next" brings the new question to the top of the screen with both forms in view (question at ' + Math.round(after[1]) + ', second form ends at ' + Math.round(after[2]) + ' of ' + after[3] + ')');
      await ctx.close(); }
    /* D */
    { const ctx = await b.newContext({ viewport: { width: 900, height: 900 }, hasTouch: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      let pb = await p.locator('#pic').boundingBox(); await p.mouse.move(pb.x + pb.width / 2, pb.y + pb.height / 2); await p.waitForTimeout(80); let r = await read(p);
      must(r.tip === '', 'before a choice a pointer over the picture shows nothing');
      await p.mouse.move(5, 5); await p.locator('#b1').focus(); await p.keyboard.press('Enter'); let good = core.right(SEQ[0]) === 1 ? 1 : 0; await checkDone(await read(p), 0, 1, good, 1, 'Enter on the second form');
      pb = await p.locator('#pic').boundingBox(); const k = pb.width / core.W; const xd = d => pb.x + (core.ML + (d + 0.5) / 22 * (core.W - core.ML - core.MR)) * k;
      await p.mouse.move(xd(11), pb.y + pb.height / 2); await p.waitForTimeout(80); r = await read(p);
      must(r.st.hov === 11 && r.tip === await N(core.tipbox(SEQ[0], 11)) && r.tip.includes(core.tip(SEQ[0], 11)), 'a pointer over the 1910s shows the core\'s words ("' + core.tip(SEQ[0], 11) + '")');
      await p.mouse.move(xd(0), pb.y + pb.height / 2); await p.waitForTimeout(80); r = await read(p); must(r.st.hov === 0 && r.tip.includes(core.tip(SEQ[0], 0)), 'and over the 1800s, theirs ("' + core.tip(SEQ[0], 0) + '")');
      await p.mouse.move(pb.x + pb.width / 2, pb.y + pb.height + 200); await p.waitForTimeout(80); r = await read(p); must(r.st.hov === null && r.tip === '', 'the pointer gone, the words are gone');
      await p.locator('#next').focus(); await p.keyboard.press('Space'); await checkOpen(await read(p), 1, good, 1, 'Space on "next"');
      await p.locator('#b0').focus(); await p.keyboard.press('Space'); if (core.right(SEQ[1]) === 0) good++; await checkDone(await read(p), 1, 0, good, 2, 'Space on the first form');
      await p.locator('#next').click(); await p.waitForTimeout(150); const bx = await p.locator('#b1').boundingBox(); const vh = await p.evaluate(() => [document.getElementById('where').getBoundingClientRect().top, window.innerHeight]);
      must(vh[0] >= 0 && vh[0] < vh[1] && bx.y >= 0 && bx.y + bx.height <= vh[1], '"next", pressed from below, brings the new question and its two forms into view (question at ' + Math.round(vh[0]) + ', second form ' + Math.round(bx.y) + ' to ' + Math.round(bx.y + bx.height) + ' of ' + vh[1] + ')');
      await p.touchscreen.tap(bx.x + bx.width / 2, bx.y + bx.height / 2); await p.waitForTimeout(150); if (core.right(SEQ[2]) === 1) good++;
      await checkDone(await read(p), 2, 1, good, 3, 'a finger\'s tap on the second form');
      await p.locator('#pic').scrollIntoViewIfNeeded(); pb = await p.locator('#pic').boundingBox(); await p.touchscreen.tap(xd(15), pb.y + pb.height / 2); await p.waitForTimeout(150); r = await read(p);
      must(r.st.hov === 15 && r.tip.includes(core.tip(SEQ[2], 15)), 'a finger\'s tap on the picture shows the decade\'s words ("' + core.tip(SEQ[2], 15) + '")');
      await p.touchscreen.tap(xd(15), pb.y + pb.height / 2); await p.waitForTimeout(150); r = await read(p); must(r.st.hov === null && r.tip === '', 'a second tap on the same decade takes them away');
      await ctx.close(); }
    /* E, J */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(URL);
      for (const sel of ['#game', '#b0', '#b1', '#next', '#pic']) must((await p.locator(sel).boundingBox()) === null, 'no script: ' + sel + ' has no box');
      must(/The game needs JavaScript/.test(await p.content()), 'no script: a sentence says what needs it');
      must((await p.locator('#all .ring').count()) === 19 && (await p.locator('#all .dot').count()) === 19 && (await p.locator('#tab tbody tr').count()) === 19, 'no script: the picture of all nineteen (nineteen rings, nineteen dots) and the table of nineteen rows are in the page');
      await ctx.close(); }
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(100);
      const got = await p.evaluate(() => { const s = document.getElementById('all'); const t = s.querySelector('title'); const c = s.cloneNode(true); c.querySelector('title').remove(); return { all: c.innerHTML, view: s.getAttribute('viewBox'), table: Array.from(document.getElementById('tab').tBodies[0].rows).map(r => Array.from(r.cells).map(c => c.textContent)) }; });
      must(got.all === await N(core.all()) && got.view === '0 0 ' + core.AW + ' ' + core.allHeight(), 'the picture of all nineteen in the page is the core\'s');
      must(JSON.stringify(got.table) === JSON.stringify(core.table().map(x => [x[0] + x[1] + x[4], x[2], x[3]])), 'the table of all nineteen is the core\'s (the two wordings and a mark in its first column, then two figures)');
      must(core.table().filter(x => x[4]).length === 6, 'six of its rows carry a mark');
      const box = await p.evaluate(() => { const d = document.getElementById('all19'); const closed = d.getBoundingClientRect().height; d.open = true; return [closed, d.getBoundingClientRect().height, document.getElementById('all').getBoundingClientRect().height]; });
      must(box[0] < 90 && box[1] > 300 && box[2] > 200, 'the fold of all nineteen is shut at first and opens on its picture (' + box.map(Math.round) + ')'); await ctx.close(); }
    /* F */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 660 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const cdp = await ctx.newCDPSession(p);
      const sweep = async (sel, name) => {
        await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.waitForTimeout(150);
        const before = await read(p), y0 = await p.evaluate(() => window.scrollY); const bx = await p.locator(sel).boundingBox(); const x = bx.x + bx.width * 0.5, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await read(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + name + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(JSON.stringify(after) === JSON.stringify(before), 'thumb on ' + name + ': a scrolling thumb changes nothing (' + JSON.stringify(before.st) + ' then ' + JSON.stringify(after.st) + ')'); };
      await sweep('#b0', 'the first form, unanswered'); await sweep('#b1', 'the second form, unanswered');
      await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(200); await p.locator('#b0').click(); await p.waitForTimeout(100);
      await sweep('#pic', 'the picture'); await sweep('#next', 'the "next" button'); await sweep('#b1', 'a form, answered');
      await ctx.close(); }
    /* G */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(100);
      const words = await p.evaluate(() => { const t = id => (document.getElementById(id) || { textContent: '' }).textContent.replace(/\s+/g, ' ').trim(); const o = { title: document.title, h1: document.querySelector('h1').textContent, description: document.querySelector('meta[name=description]').getAttribute('content'), lead: t('lead'), picture: t('pic-t'), allpicture: t('all-t'), foot: t('foot'),
          group: document.getElementById('forms').getAttribute('aria-label'), thead: document.querySelector('#tab thead').textContent.replace(/\s+/g, ' ').trim(), key: (document.querySelector('.key') || { textContent: '' }).textContent.replace(/\s+/g, ' ').trim(), noscript: (document.querySelector('body noscript') || { textContent: '' }).textContent.replace(/\s+/g, ' ').trim() };
        let k = 0; document.querySelectorAll('body > p:not(#lead):not(#foot), body > ul, details').forEach(e => { const c = e.cloneNode(true); c.querySelectorAll('tbody, svg').forEach(x => x.remove()); o['part' + (k++)] = c.textContent.replace(/\s+/g, ' ').trim(); }); return o; });
      const pf = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pf, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of unchanging words'); }
      const pinned = fs.existsSync(pf) ? JSON.parse(fs.readFileSync(pf, 'utf8')) : {}; const diff = Object.keys(Object.assign({}, pinned, words)).filter(k => pinned[k] !== words[k]);
      must(diff.length === 0 && Object.keys(words).length >= 12, 'the unchanging words are the pinned ones (' + Object.keys(words).length + ' pieces; different: ' + diff.join(', ') + ')'); await ctx.close(); }
    /* H */
    for (const scheme of ['light', 'dark']) { const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, colorScheme: scheme, deviceScaleFactor: 1 }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150);
      await p.locator('#b0').click(); await p.waitForTimeout(100);
      const pts = await p.evaluate(() => { const c = sel => { const r = document.querySelector(sel).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }; return [[4, document.getElementById('pic').getBoundingClientRect().top + 5], c('#scene .dtrue'), c('#scene .dwrong')]; });
      const shot = await p.screenshot({ clip: { x: 0, y: 0, width: 390, height: 900 } }); const px = await p.evaluate(async ({ b64, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0); return pts.map(q => Array.from(x.getImageData(Math.round(q[0]), Math.round(q[1]), 1, 1).data).slice(0, 3)); }, { b64: shot.toString('base64'), pts });
      const lum = v => 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; const want = scheme === 'light' ? [[42, 120, 214], [235, 104, 52]] : [[57, 135, 229], [217, 89, 38]]; const near = (a, c) => a.every((v, i) => Math.abs(v - c[i]) <= 3);
      must(scheme === 'light' ? lum(px[0]) > 200 : lum(px[0]) < 60, scheme + ': the page\'s ground is ' + scheme + ' (' + px[0] + ')');
      must(near(px[1], want[0]) && near(px[2], want[1]), scheme + ': the end marks of the author\'s line and of the wrong form\'s have the two hues (' + px[1] + ' and ' + px[2] + ')'); await ctx.close(); }
    /* I */
    { const ctx = await b.newContext({ viewport: { width: 390, height: 760 } }); const p = await ctx.newPage(); await p.goto(URL); await p.waitForTimeout(150); const a = await read(p); await p.waitForTimeout(700); const c = await read(p);
      must(JSON.stringify(a) === JSON.stringify(c), 'left alone the page changes nothing by itself'); await ctx.close(); }
    await b.close();
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed'); process.exit(fails ? 1 : 0);
  } catch (e) { console.log('STOPPED: ' + String(e).slice(0, 300)); console.log('PAGE TEST: ' + asserts + ' assertions, ' + (fails + 1) + ' failed (the test stopped)'); if (b) await b.close(); process.exit(2); }
})();
