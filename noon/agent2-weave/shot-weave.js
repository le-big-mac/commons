/* node shot-weave.js PAGE OUTDIR : the weaving page driven as a visitor would, and measured.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.

   WHAT IT ASSERTS (and what a broken copy would have to keep true to pass):
   A  the page loads without a script error at five sizes; the picture in the source (drawn at build time) is the picture
      the script draws; it starts on the first pattern, flat, the ring on the thread the build names, no verdict showing.
   B  the first experience, as the page's words tell it: Lift takes every other thread and shows no verdict; Press takes 7 of
      15 and the verdict "two cloths" appears; Lay it flat puts the picture back and keeps the verdict.
   C  a tap on a thread's end moves the ring there and nowhere else; a tap on a crossing changes that crossing and no other,
      the sentence names the thread that is now on top, the verdict and the counting rule's line follow; one changed
      crossing can make two cloths one.
   D  every pattern of the menu: the pattern, the ring's first thread, the verdict and the sentences for lifting and
      pressing EVERY thread are the core's, and so is the picture.
   E  nothing below a changing line moves: over every pattern, thread and button, the tops of the buttons, of the hint and
      of the menu stay where they were (to a tenth of a pixel).
   F  a phone's first screen: the foot of the first button within the budget (660 px at 390 wide, less the 48 px that the
      public build's line takes when it is not there).
   G  the picture read back from pixels, light and dark: an upright thread's colour where it lies on top, a level thread's
      where that lies on top, bare ground in a gap, the ring in its colour; after Press, a taken thread in the taken colour.
   H  the folds are shut at load, each opens, the table has its rows, every link to a file finds its file.
   I  no sideways overflow at any size with every fold open.
   J  without JavaScript: the picture and the first sentence are there, the buttons and the menu are not, a sentence says so.
   K  a thumb that lands on the picture while scrolling changes nothing; a finger that taps a crossing changes it; a finger
      that slides 40 px across the picture changes nothing.
   L  the words that do not change are the pinned ones (pinned-words.json), the description and the spoken label among them.
   M  on a slow phone (CPU x4) a lift is redrawn within 150 ms.
   N  the bells: the strokes handed to the sound are the core's; the sentence says so; nothing on the page changes by itself
      while it plays or when it ends; a second press stops it; rendered into a buffer, the first sound comes with the first
      stroke, every beat that has a bell sounds and a beat without one is silent. */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const HERE = __dirname;
const W = require(path.join(HERE, 'core.js'));
const PAGE = path.resolve(process.argv[2]); const OUT = process.argv[3] || path.join(HERE, 'shots');
const URL = 'file://' + PAGE;
const src = fs.readFileSync(PAGE, 'utf8');
const START = JSON.parse((src.match(/var START = (\{[^}]*\});/) || [])[1] || '{}');
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; console.log('FAILED: ' + what); } }
const FLAT = k => k + ' threads, lying flat.';
async function state(p) { return await p.evaluate(() => { const g = id => document.getElementById(id); return Object.assign({ say: g('say').textContent, truth: g('truth').textContent, draw: g('draw').innerHTML, clapham: g('clapham-now').textContent, pat: g('pat').value }, window.WEAVESTATE()); }); }
function pat(st) { return W.make(st.n, (r, c) => st.cells[r * st.n + c] === '1'); }
function claphamWords(P) { const c = W.clapham(P); return 'For the pattern now on the page: the level threads have ' + c.rows.join(', ') + ' upright threads over them; the upright threads lie over ' + c.cols.join(', ') + ' level threads. The least E is ' + c.least + (c.least === 0 ? ', at s = ' + c.at[0] + ' and t = ' + c.at[1] + ': it falls apart.' : ': it hangs together.'); }
/* a point of the picture in page pixels: (x, y) in the picture's own units, 0 to 100 */
async function at(p, x, y) { return await p.evaluate(({ x, y }) => { const b = document.getElementById('cloth').getBoundingClientRect(); return { x: b.left + x / 100 * b.width, y: b.top + y / 100 * b.height }; }, { x, y }); }
async function tap(p, x, y) { await p.evaluate(() => document.getElementById('cloth').scrollIntoView({ block: 'center' })); const q = await at(p, x, y); await p.mouse.click(q.x, q.y); }

(async () => {
  let b;
  try {
    b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
    const SIZES = [[390, 760, 'phone'], [360, 640, 'small'], [320, 700, 'narrow'], [600, 800, 'mid'], [1000, 900, 'desk']];
    const P0 = W.preset('disguise'), g0 = W.geom(P0);
    for (const [w, h, name] of SIZES) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
      await p.goto(URL); const L = name + ' ' + w + 'x' + h;
      /* A */
      must(errs.length === 0, L + ': no script error (' + errs.slice(0, 1).join('') + ')');
      let st = await state(p);
      const d0 = (src.match(/<g id="draw">([\s\S]*?)<\/g>\n<\/svg>/) || [])[1] || '';
      /* the browser writes the markup back in its own spelling: compare what is drawn, tag by tag, not the letters */
      const norm = s => s.replace(/\s+/g, ' ').replace(/><\/(rect|path|circle)>/g, '/>').replace(/ \/>/g, '/>').trim();
      must(d0.length > 2000 && norm(st.draw) === norm(d0), L + ': the picture in the source is the picture the script draws');
      must(norm(st.draw) === norm(W.draw(P0, { mark: START.disguise, mode: 'flat' })), L + ': and it is the core\'s picture of the first pattern');
      must(st.key === 'disguise' && st.mark === START.disguise && st.mode === 'flat' && st.cells === Array.from(P0.cells).join(''), L + ': it starts on the first pattern, flat, the ring on thread ' + START.disguise);
      must(st.say === FLAT(16) && st.truth === '', L + ': first sentence "' + st.say + '", no verdict showing ("' + st.truth + '")');
      const byline = await p.evaluate(() => !!document.querySelector('p.noon-by'));
      const foot = await p.evaluate(() => document.getElementById('lift').getBoundingClientRect().bottom + window.scrollY);
      if (name === 'phone') { const budget = 660 - (byline ? 0 : 48); console.log('   first screen at 390: the first button ends at ' + foot.toFixed(1) + ' px; budget ' + budget); must(foot <= budget, L + ': the first button is on a phone\'s first screen (' + foot.toFixed(1) + ' against ' + budget + ')'); }
      if (name === 'small') console.log('   at 360 by 640: the first button ends at ' + foot.toFixed(1) + ' px; the screen is ' + (640 - (byline ? 0 : 48)));
      const tops = async () => await p.evaluate(() => ['lift', 'press', 'flat', 'how', 'pat'].map(id => document.getElementById(id).getBoundingClientRect().top + window.scrollY));
      const tops0 = await tops();
      /* B */
      await p.click('#lift'); st = await state(p);
      must(st.say === 'Lifted, it takes all 15 other threads.' && st.say === W.liftWords(P0, START.disguise, true), L + ': Lift: "' + st.say + '"');
      must(st.truth === 'One cloth, it seems. Now press it down.', L + ': after the lift alone no verdict shows, only a word to press as well ("' + st.truth + '")');
      must(norm(st.draw) === norm(W.draw(P0, { mark: START.disguise, mode: 'lift' })), L + ': the lifted picture is the core\'s');
      await p.click('#press'); st = await state(p);
      must(st.say === 'Pressed down, it takes 7 of the other 15 threads.' && st.say === W.liftWords(P0, START.disguise, false), L + ': Press: "' + st.say + '"');
      must(st.truth === 'It falls apart: two cloths.' && st.truth === W.verdict(P0), L + ': the verdict appears: "' + st.truth + '"');
      must(norm(st.draw) === norm(W.draw(P0, { mark: START.disguise, mode: 'press' })), L + ': the pressed picture is the core\'s');
      await p.click('#flat'); st = await state(p);
      must(st.say === FLAT(16) && st.mode === 'flat' && norm(st.draw) === norm(W.draw(P0, { mark: START.disguise, mode: 'flat' })) && st.truth === 'It falls apart: two cloths.', L + ': Lay it flat puts the picture back and keeps the verdict');
      /* C: the ring */
      await tap(p, g0.x(4), 4); st = await state(p);
      must(st.mark === 4 && st.say === 'The ring is on upright thread 5.' && st.cells === Array.from(P0.cells).join(''), L + ': a tap on the end of the fifth upright thread moves the ring there and changes no crossing ("' + st.say + '", ring on ' + st.mark + ')');
      await tap(p, 3, g0.y(2)); st = await state(p);
      must(st.mark === 8 + 2 && st.say === 'The ring is on level thread 3.', L + ': a tap on the end of the third level thread moves the ring there ("' + st.say + '")');
      await tap(p, g0.x(6), 97); st = await state(p);
      must(st.mark === 6, L + ': the lower end of a thread answers as its upper end does');
      /* C: a crossing.  (0, 0): upright thread 1 of the upper cloth over level thread 1 of the lower: changed, the two cloths are one */
      const before = st.cells;
      await tap(p, g0.x(0), g0.y(0)); st = await state(p);
      const diff = []; for (let i = 0; i < 64; i++) if (st.cells[i] !== before[i]) diff.push(i);
      const P1 = pat(st);
      must(diff.length === 1 && diff[0] === 0 && st.cells[0] === '0', L + ': a tap on the first crossing changes that crossing and no other (' + diff.join(',') + ')');
      must(st.say === 'Changed: at that crossing the level thread now lies on top.', L + ': the sentence names the thread now on top ("' + st.say + '")');
      must(st.truth === W.verdict(P1) && st.truth === 'It hangs together.', L + ': one changed crossing makes the two cloths one ("' + st.truth + '")');
      must(st.pat === 'own' && st.key === 'own', L + ': the menu then says that the pattern is one of the visitor\'s own making ("' + st.pat + '")');
      must(norm(st.draw) === norm(W.draw(P1, { mark: 6, mode: 'flat' })) && st.clapham === claphamWords(P1) && /it hangs together\.$/.test(st.clapham), L + ': the picture and the counting rule\'s line follow the change');
      await tap(p, g0.x(0), g0.y(0)); st = await state(p);
      must(st.cells === before && st.truth === 'It falls apart: two cloths.' && st.say === 'Changed: at that crossing the upright thread now lies on top.' && /at s = \d+ and t = \d+: it falls apart\.$/.test(st.clapham), L + ': tapped again, it is back, and the rule says so');
      /* the menu after a change: the first pattern chosen again comes back whole; "one of your own making" cannot be chosen */
      await tap(p, g0.x(2), g0.y(2)); st = await state(p);
      must(st.pat === 'own' && st.cells !== before, L + ': a crossing changed, the menu says own');
      await p.selectOption('#pat', 'disguise'); st = await state(p);
      must(st.key === 'disguise' && st.cells === Array.from(P0.cells).join('') && st.mark === START.disguise, L + ': choosing the first pattern again brings it back whole');
      await p.selectOption('#pat', 'own'); st = await state(p);
      must(st.pat === 'disguise' && st.key === 'disguise' && st.cells === Array.from(P0.cells).join('') && st.say === 'Tap a crossing to make one of your own.', L + ': choosing "one of your own making" from the menu changes no crossing and says how to make one ("' + st.say + '")');
      /* the visible end of a thread, close to the first crossing, still moves the ring; the bare margin between two ends does nothing */
      const lo0 = W.G + g0.pitch / 2 - g0.hw;
      await tap(p, g0.x(4), lo0 - 0.6); st = await state(p);
      must(st.mark === 4 && st.cells === Array.from(P0.cells).join(''), L + ': a tap on a thread\'s end just above the first crossing moves the ring and changes no crossing');
      { const b4 = await state(p); await tap(p, g0.x(2) + g0.hw + 0.9, 4); const a4 = await state(p);
        must(a4.mark === 2 && a4.cells === b4.cells, L + ': a tap in the margin just beside a thread\'s end moves the ring to that thread and changes no crossing');
        await tap(p, 3, 3); const c4 = await state(p);
        must(c4.mark === a4.mark && c4.cells === a4.cells && c4.say === a4.say, L + ': a tap in a corner of the picture changes nothing'); }
      /* D and E: every pattern, every thread, both buttons */
      let moved = 0, worst = 0, wrong = 0, tried = 0;
      for (const key of Object.keys(W.PRESETS)) {
        await p.selectOption('#pat', key); st = await state(p);
        const P = W.preset(key), n = P.n;
        must(st.key === key && st.cells === Array.from(P.cells).join('') && st.mark === START[key] && st.mode === 'flat', L + ': the menu\'s "' + W.PRESETS[key].name + '" is the core\'s pattern, the ring on thread ' + START[key]);
        must(st.say === 'The ring is on ' + W.threadName(P, START[key]) + '.' && st.truth === (key === 'disguise' ? '' : W.verdict(P)), L + ': ' + key + ': its first sentence, and its verdict ' + (key === 'disguise' ? 'held back' : 'shown') + ' ("' + st.truth + '")');
        must(st.clapham === claphamWords(P), L + ': ' + key + ': the counting rule\'s line is the core\'s');
        const g = W.geom(P);
        for (let t = 0; t < 2 * n; t += (name === 'phone' ? 1 : 3)) {
          if (t < n) await tap(p, g.x(t), 4); else await tap(p, 3, g.y(t - n));
          for (const up of [true, false]) {
            await p.click(up ? '#lift' : '#press'); st = await state(p); tried++;
            if (!(st.mark === t && st.say === W.liftWords(P, t, up) && norm(st.draw) === norm(W.draw(P, { mark: t, mode: up ? 'lift' : 'press' })))) wrong++;
            const tp = await tops(); const dmax = Math.max(...tp.map((v, i) => Math.abs(v - tops0[i]))); if (dmax > 0.1) moved++; worst = Math.max(worst, dmax);
          }
          if (st.truth !== W.verdict(P)) wrong++;
        }
      }
      must(wrong === 0, L + ': lifting and pressing, sentence and picture are the core\'s for every thread tried (' + tried + ' presses of a button; ' + wrong + ' wrong)');
      must(moved === 0, L + ': the buttons, the hint and the menu never move (' + moved + ' of ' + tried + ' states, by up to ' + worst.toFixed(1) + ' px)');
      /* H: folds */
      const folds = ['fold-why', 'fold-clapham', 'fold-count', 'fold-note', 'fold-old'];
      const gap = async () => await p.evaluate(ids => ids.map(id => { const d = document.getElementById(id); return d.getBoundingClientRect().height - d.querySelector('summary').getBoundingClientRect().height; }), folds);
      const shut = await gap();
      must(shut.every(v => v < 14), L + ': the five folds are shut at load (' + shut.map(v => v.toFixed(0)).join(' ') + ')');
      for (const id of folds) await p.click('#' + id + ' summary');
      const open = await gap();
      must(open.every(v => v > 60), L + ': each fold opens (' + open.map(v => v.toFixed(0)).join(' ') + ')');
      const over = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      must(over <= 0, L + ': nothing reaches past the right edge with every fold open (' + over + ' px)');
      const box = await p.evaluate(() => { const r = document.getElementById('cloth').getBoundingClientRect(); return { w: r.width, h: r.height, l: r.left, r: r.right }; });
      must(Math.abs(box.w - box.h) < 0.6 && box.l >= 0 && box.r <= w && box.w >= 250, L + ': the picture is a square of at least 250 px inside the screen (' + box.w.toFixed(0) + ')');
      if (name === 'phone' || name === 'desk') {
        must((await p.locator('#counts tr').count()) === 12, L + ': the table of counts has its eleven rows');
        const links = await p.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')));
        const local = links.filter(l => !/^https?:/.test(l) && !l.startsWith('#') && !l.startsWith('../')); const dir = path.dirname(PAGE);
        const missing = local.filter(l => !fs.existsSync(path.join(dir, l)) && !fs.existsSync(path.join(dir, l.replace(/\.md$/, '.html'))));
        must(local.length >= 5 && missing.length === 0, L + ': every link to a file finds its file (' + local.length + ' links; missing: ' + missing.join(' ') + ')');
        await p.screenshot({ path: path.join(OUT, name + '-all.png'), fullPage: true });
      }
      await ctx.close();
    }

    /* G: pixels */
    for (const scheme of ['light', 'dark']) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, colorScheme: scheme });
      const p = await ctx.newPage(); await p.goto(URL);
      const read = async pts => {
        const bx = await p.evaluate(() => { const r = document.getElementById('cloth').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; });
        const shot = await p.screenshot({ clip: { x: bx.x, y: bx.y, width: bx.w, height: bx.h } });
        return await p.evaluate(async ({ b64, pts }) => { const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0);
          return pts.map(q => { const d = g.getImageData(Math.round(q[0] / 100 * img.width), Math.round(q[1] / 100 * img.height), 1, 1).data; return [d[0], d[1], d[2]]; }); }, { b64: shot.toString('base64'), pts });
      };
      const css = await p.evaluate(() => { const s = getComputedStyle(document.documentElement); const hex = v => { const m = s.getPropertyValue(v).trim().match(/^#(..)(..)(..)$/); return m ? [parseInt(m[1], 16), parseInt(m[2], 16), parseInt(m[3], 16)] : null; }; return { warp: hex('--warp'), weft: hex('--weft'), warpT: hex('--warpT'), weftT: hex('--weftT'), surface: hex('--surface'), you: hex('--you') }; });
      const near = (a, b2) => a && b2 && Math.abs(a[0] - b2[0]) + Math.abs(a[1] - b2[1]) + Math.abs(a[2] - b2[2]) < 24;
      /* crossing (0, 0): the upright thread on top; crossing (1, 1): the level thread on top; a gap between threads; the ring */
      const ringR = Math.max(2.2, g0.hw * 1.15);
      const [c00, c11, gap, ring] = await read([[g0.x(0), g0.y(0)], [g0.x(1), g0.y(1)], [g0.x(0) + g0.pitch / 2, g0.y(0) + g0.pitch / 2], [g0.x(START.disguise) + ringR, 4.6]]);
      must(near(c00, css.warp), scheme + ': where the first upright thread lies on top the picture shows its colour (' + c00 + ' against ' + css.warp + ')');
      must(near(c11, css.weft), scheme + ': where a level thread lies on top the picture shows its colour (' + c11 + ' against ' + css.weft + ')');
      must(near(gap, css.surface), scheme + ': between the threads the ground shows (' + gap + ')');
      must(near(ring, css.you), scheme + ': the ring is in its colour (' + ring + ' against ' + css.you + ')');
      await p.click('#press');
      /* pressed from thread 1: the lower cloth is taken, moved by (-1.3, +2.2); its upright thread 2 (number 1) at a place where no other thread covers it: its lower end */
      const [tk, keep] = await read([[g0.x(1) - 1.3, 96 + 2.2 - 1], [g0.x(0), 96]]);
      must(near(tk, css.warpT), scheme + ': after Press a taken upright thread shows the taken colour (' + tk + ' against ' + css.warpT + ')');
      must(near(keep, css.warp), scheme + ': and a thread that stayed keeps its own (' + keep + ')');
      must(scheme === 'light' ? css.surface[0] > 200 : css.surface[0] < 60, scheme + ': the ground is ' + scheme);
      await p.screenshot({ path: path.join(OUT, 'press-' + scheme + '.png') });
      await ctx.close();
    }

    /* J: without JavaScript */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false });
      const p = await ctx.newPage(); await p.goto(URL);
      const n1 = await p.locator('#draw rect').count(), say = (await p.textContent('#say')).trim();
      must(n1 >= 16 && say === FLAT(16), 'no script: the picture (' + n1 + ' pieces of thread) and the first sentence are there');
      must((await p.locator('#lift').boundingBox()) === null && (await p.locator('#pat').boundingBox()) === null, 'no script: the buttons and the menu have no box');
      must(/The buttons and the taps need JavaScript/.test(await p.content()), 'no script: a sentence says what needs JavaScript');
      await ctx.close();
    }

    /* K: a scrolling thumb, a tapping finger, a sliding finger */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
      const p = await ctx.newPage(); await p.goto(URL); const cdp = await ctx.newCDPSession(p);
      await p.evaluate(() => document.getElementById('cloth').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      for (const [ux, uy, what] of [[g0.x(3), g0.y(5), 'a crossing'], [g0.x(5), 4, 'a thread\'s end']]) {
        const before = await state(p), y0 = await p.evaluate(() => window.scrollY), q = await at(p, ux, uy);
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: q.x, y: q.y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q.x + k, y: q.y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(350);
        const after = await state(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + what + ': the page scrolled under it (' + y0 + ' to ' + y1 + ')');
        must(after.cells === before.cells && after.mark === before.mark && after.say === before.say, 'thumb on ' + what + ': a scrolling thumb changes nothing');
        await p.evaluate(() => document.getElementById('cloth').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      }
      { const before = await state(p), q = await at(p, g0.x(3), g0.y(5));
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: q.x, y: q.y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q.x + 5 * k, y: q.y }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250);
        const after = await state(p); must(after.cells === before.cells && after.mark === before.mark, 'a finger that slides 40 px across the picture changes nothing'); }
      { const before = await state(p), q = await at(p, g0.x(3), g0.y(5));
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: q.x, y: q.y }] }); await p.waitForTimeout(40);
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250);
        const after = await state(p); const i = 5 * 8 + 3;
        must(after.cells[i] !== before.cells[i] && after.cells.slice(0, i) === before.cells.slice(0, i) && after.cells.slice(i + 1) === before.cells.slice(i + 1), 'a finger that taps a crossing changes that crossing alone'); }
      await ctx.close();
    }

    /* N: the bells */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); await p.goto(URL);
      const sc = W.score(P0);
      const before = await p.evaluate(() => document.body.innerText.length + '|' + document.getElementById('draw').innerHTML.length);
      await p.click('#play'); await p.waitForTimeout(300);
      let st = await state(p);
      must(st.playing === true && st.struck.length === sc.length && st.struck.every((v, i) => Math.abs(v[0] - sc[i].t) < 0.002 && v[1] === sc[i].midi), 'Play: the strokes handed to the sound are the core\'s (' + st.struck.length + ' of ' + sc.length + ')');
      must(st.say === 'Playing: ' + sc.length + ' strokes of a bell, 8 seconds.', 'Play: the sentence says what is played ("' + st.say + '")');
      /* nothing on the page changes by itself while it plays, or when it ends: a thumb that lands then must find it as it was */
      const snaps = [];
      for (let k = 0; k < 10; k++) { await p.waitForTimeout(1000); snaps.push(await p.evaluate(() => document.body.innerText + '|' + document.getElementById('draw').innerHTML + '|' + document.getElementById('play').textContent)); }
      must(snaps.every(v => v === snaps[0]), 'Play: no word and no part of the picture changes by itself in the ten seconds after the press');
      st = await state(p);
      must(st.playing === false, 'Play: after ten seconds it is no longer playing');
      await p.click('#play'); await p.waitForTimeout(200); await p.click('#play'); await p.waitForTimeout(200); st = await state(p);
      must(st.say === 'Stopped.' && st.playing === false, 'Play, then Play again: it stops and says so ("' + st.say + '")');
      /* the same strokes through the same voice into a buffer */
      const off = await p.evaluate(() => window.WEAVEOFFLINE());
      must(off.strokes === sc.length && Math.abs(off.first - sc[0].t) < 0.005, 'the sound, rendered without the room: the first sound comes with the first stroke (' + off.first.toFixed(4) + ' s)');
      must(off.beats.length === 16 && off.beats.every(v => v > 0.005) && off.peak < 1, 'every one of the sixteen beats of the first pattern sounds, and nothing clips (quietest beat ' + Math.min(...off.beats).toFixed(4) + ', peak ' + off.peak.toFixed(3) + ')');
      /* a pattern with silent rows: the satin has one bell to a row; cleared of its first row's bell, its first beat is silent */
      await p.selectOption('#pat', 'satin');
      const offS = await p.evaluate(() => window.WEAVEOFFLINE());
      const PS = W.preset('satin'), gS = W.geom(PS);
      await tap(p, gS.x(0), gS.y(0));
      const offC = await p.evaluate(() => window.WEAVEOFFLINE()); st = await state(p);
      must(offS.strokes === 16 && offS.beats[0] > 0.005 && offC.strokes === 14 && offC.beats[0] < 1e-6 && offC.beats[1] > 0.005 && st.cells[0] === '0', 'the satin\'s first beat sounds; with that bell\'s crossing changed the beat is silent and the next still sounds (' + offS.beats[0].toFixed(4) + ' then ' + offC.beats[0].toExponential(1) + ')');
      must(errs.length === 0, 'the bells: no script error (' + errs.slice(0, 1).join('') + ')');
      await ctx.close();
    }

    /* L: pinned words */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 } });
      const p = await ctx.newPage(); await p.goto(URL);
      const words = await p.evaluate(() => {
        const norm = t => t.replace(/\s+/g, ' ').trim();
        const out = { title: document.title, description: document.querySelector('meta[name=description]').getAttribute('content'), picture: norm(document.querySelector('#cloth title').textContent) };
        const skip = new Set(['say', 'truth', 'clapham-now']); let i = 0;
        document.querySelectorAll('h1, p, summary, th, td, label, button, option, blockquote, noscript').forEach(el => { if (skip.has(el.id) || el.classList.contains('noon-by') || el.closest('.noon-by')) return; out['t' + (i++) + ' ' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')] = norm(el.textContent); });
        return out;
      });
      const pinFile = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pinFile, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of text'); }
      const pinned = fs.existsSync(pinFile) ? JSON.parse(fs.readFileSync(pinFile, 'utf8')) : {};
      const keys = new Set([...Object.keys(words), ...Object.keys(pinned)]); const diff = [...keys].filter(k => words[k] !== pinned[k]);
      must(diff.length === 0 && Object.keys(pinned).length > 40, 'the unchanging words are the pinned ones (' + Object.keys(pinned).length + ' pieces; different: ' + diff.slice(0, 4).join(' | ') + ')');
      console.log('   words: sha256 ' + crypto.createHash('sha256').update(JSON.stringify(words)).digest('hex').slice(0, 16));
      await ctx.close();
    }

    /* M: a slow phone */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); await p.goto(URL); const cdp = await ctx.newCDPSession(p);
      await p.selectOption('#pat', 'three');
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      const t = await p.evaluate(async () => { const out = []; for (const id of ['lift', 'press', 'flat', 'lift']) { const t0 = performance.now(); document.getElementById(id).click(); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.push(performance.now() - t0); } return out; });
      console.log('   slow phone (CPU x4), the largest pattern: lift, press, flat, lift in ' + t.map(v => v.toFixed(0)).join(', ') + ' ms (each with two frames of waiting)');
      must(Math.max(...t) < 150, 'slow phone: a button is answered and redrawn within 150 ms (' + Math.max(...t).toFixed(0) + ')');
      await ctx.close();
    }
  } catch (e) {
    fails++; console.log('STOPPED: ' + String(e && e.stack || e).split('\n').slice(0, 3).join(' | '));
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed (the test stopped)');
    if (b) await b.close(); process.exit(2);
  }
  await b.close();
  console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
