/* node shot-smiley.js PAGE OUTDIR : the smiley page driven as a visitor would, and measured.
   Ends with "PAGE TEST: N assertions, M failed"; a test that stops counts as a failure and exits 2.

   WHAT IT ASSERTS (and what a broken copy would have to keep true to pass):
   A  the page loads without a script error at four sizes; the picture in the source (drawn at build time)
      is the picture the script draws; the first sentence and equation are the core's.
   B  the dots: as many as the core's exact-checked count, each ON the line and ON the curve by the test's own
      arithmetic, crossings filled, touches hollow.
   C  the button lays the line at y = 3: six dots, the sentence says 6, and the line passes inside both eyes.
   D  each of the four sliders moved ALONE: line, dots, sentence, curve and equation each follow, at a setting
      where each would be wrong if it had not been redrawn.
   E  nothing below a changing line moves: over every face and every kind of sentence, the tops of the button
      and of the four sliders stay where they were (to a tenth of a pixel).
   F  a phone's first screen: the foot of the button within the budget (660 px at 390 wide, less the 48 px the
      public build's line takes when it is not there).
   G  the picture read back from pixels: outline and mouth dark where the core says the curve is, light just
      inside the mouth and the eye (the loops are not filled), the line and a dot in their own colour; again in
      the dark scheme.
   H  the folds are shut at load, each opens, the tables have their rows, every link to a file finds its file.
   I  no sideways overflow at any size with every fold open.
   J  without JavaScript: the picture, the sentence and the equation are there, the controls are not, and a
      sentence says so.
   K  a thumb that lands on a slider while scrolling changes nothing; a finger that slides along it moves it.
   L  the words that do not change are the pinned ones (pinned-words.json), the description and the picture's
      spoken label among them.
   M  on a slow phone (CPU x4) one step of a face slider is redrawn within 250 ms. */
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs'); const crypto = require('crypto');
const HERE = __dirname;
const core = require(path.join(HERE, 'core.js'));
const S = JSON.parse(fs.readFileSync(path.join(HERE, 'settings.json'), 'utf8'));
const PAGE = path.resolve(process.argv[2]); const OUT = process.argv[3] || path.join(HERE, 'shots');
const URL = 'file://' + PAGE;
let asserts = 0, fails = 0;
function must(cond, what) { asserts++; if (!cond) { fails++; console.log('FAILED: ' + what); } }
const P0 = { F: S.F, c: Number(S.c0), m: Number(S.m0), a: S.a, b: S.b };
const near = (a, b, t) => Math.abs(a - b) <= t;

async function state(p) { return await p.evaluate(() => {
  const g = id => document.getElementById(id);
  const dots = Array.from(document.querySelectorAll('#dots circle')).map(c => ({ x: Number(c.getAttribute('cx')), y: Number(c.getAttribute('cy')), touch: c.getAttribute('class') === 'touch' }));
  return { say: g('say').textContent, eq: g('eq').textContent, d: g('curve').getAttribute('d'), y1: Number(g('line').getAttribute('y1')), y2: Number(g('line').getAttribute('y2')), dots,
           h: Number(g('sH').value), s: Number(g('sS').value), m: Number(g('sM').value), c: Number(g('sC').value), st: window.SMILEYSTATE ? window.SMILEYSTATE() : null };
}); }
/* set ONE slider as a visitor's drag would: its value, then the input event */
async function slide(p, id, v) { await p.evaluate(({ id, v }) => { const el = document.getElementById(id); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); }, { id, v: String(v) }); }
/* what the page should show for a face and a line, by the core (itself checked against exact arithmetic) */
function expect(P, h, s) { const r = core.meet(P, h, s); return { say: core.sentence(r.cross.length, r.touch.length), cross: r.cross, touch: r.touch, eq: core.equation(P), d: core.path(core.loops(P, S.L, S.n)), y1: h - 9 * s, y2: h + 9 * s }; }
function checkState(st, P, h, s, label) {
  const e = expect(P, h, s);
  must(st.say === e.say, label + ': the sentence is "' + e.say + '" (it is "' + st.say + '")');
  must(st.eq === e.eq, label + ': the equation is the core\'s (it is "' + st.eq + '")');
  must(st.d === e.d, label + ': the curve drawn is the core\'s curve for this face');
  must(near(st.y1, e.y1, 1e-9) && near(st.y2, e.y2, 1e-9), label + ': the line runs from y = ' + e.y1 + ' to ' + e.y2 + ' (it runs ' + st.y1 + ' to ' + st.y2 + ')');
  must(st.dots.length === e.cross.length + e.touch.length, label + ': ' + (e.cross.length + e.touch.length) + ' dots (there are ' + st.dots.length + ')');
  must(st.dots.filter(d => d.touch).length === e.touch.length, label + ': ' + e.touch.length + ' hollow dots for touches');
  let onLine = true, onCurve = true;
  for (const d of st.dots) {
    if (!near(d.y, h + s * d.x, 2e-3)) onLine = false;
    /* on the curve: f changes sign across the dot along the line (a crossing), or f is tiny there (a touch) */
    const e1 = 0.02, fa = core.f(P, d.x - e1, h + s * (d.x - e1)), fb = core.f(P, d.x + e1, h + s * (d.x + e1));
    if (!d.touch && !((fa > 0) !== (fb > 0))) onCurve = false;
    if (d.touch && !(Math.abs(core.f(P, d.x, h + s * d.x)) < 1e-3 * Math.max(Math.abs(fa), Math.abs(fb), 1))) onCurve = false;
  }
  must(onLine, label + ': every dot lies on the line');
  must(onCurve, label + ': every dot lies on the curve');
}
/* a point of the picture, in page pixels */
async function px(p, x, y) { return await p.evaluate(({ x, y }) => { const r = document.getElementById('pic').getBoundingClientRect(); return { x: r.left + (x + 9) / 18 * r.width, y: r.top + (9 - y) / 18 * r.height + window.scrollY, sx: r.left + (x + 9) / 18 * r.width, sy: r.top + (9 - y) / 18 * r.height }; }, { x, y }); }
function png(buf) { const { PNG } = (() => { try { return require('pngjs'); } catch (e) { return {}; } })(); return PNG ? PNG.sync.read(buf) : null; }

(async () => {
  let b;
  try {
    b = await chromium.launch();
    const SIZES = [[390, 760, 'phone'], [360, 640, 'small'], [320, 700, 'narrow'], [600, 800, 'mid'], [640, 800, 'mid2'], [1000, 900, 'desk']];
    const src = fs.readFileSync(PAGE, 'utf8');
    const d0 = (src.match(/<path id="curve" d="([^"]*)"/) || [])[1] || '';
    for (const [w, h, name] of SIZES) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(String(e)));
      await p.goto(URL);
      const L = name + ' ' + w + 'x' + h;
      /* A */
      must(errs.length === 0, L + ': no script error (' + errs.slice(0, 1).join('') + ')');
      let st = await state(p);
      must(d0.length > 1000 && st.d === d0, L + ': the picture in the source is the picture the script draws');
      must(st.st && st.st.P.m === P0.m && st.st.P.c === P0.c && st.h === Number(S.h.start) && st.s === Number(S.s.start), L + ': the page starts at the first face and the first line');
      checkState(st, P0, Number(S.h.start), Number(S.s.start), L + ' at load');
      const byline = await p.evaluate(() => !!document.querySelector('p.noon-by'));
      /* F */
      const foot = await p.evaluate(() => document.getElementById('eyes').getBoundingClientRect().bottom + window.scrollY);
      if (name === 'phone') { const budget = 660 - (byline ? 0 : 48); console.log('   first screen at 390: the button ends at ' + foot.toFixed(1) + ' px; budget ' + budget); must(foot <= budget, L + ': the button is on a phone\'s first screen (' + foot.toFixed(1) + ' against ' + budget + ')'); }
      if (name === 'small') { const budget = 640 - (byline ? 0 : 48); console.log('   at 360 by 640: the button ends at ' + foot.toFixed(1) + ' px; the screen is ' + budget); }
      /* E: tops of the controls, remembered */
      const tops = async () => await p.evaluate(() => ['eyes', 'sH', 'sS', 'sM', 'sC'].map(id => document.getElementById(id).getBoundingClientRect().top + window.scrollY));
      const tops0 = await tops();
      /* C */
      await p.click('#eyes');
      st = await state(p);
      must(st.h === Number(S.eyes.h) && st.s === Number(S.eyes.s), L + ': the button lays the line at y = ' + S.eyes.h);
      checkState(st, P0, Number(S.eyes.h), Number(S.eyes.s), L + ' after the button');
      must(st.say === 'The line crosses the curve 6 times.', L + ': through both eyes the sentence says 6 times');
      must(core.f(P0, 4, 3) / core.f(P0, 0, 3) < 0 && core.f(P0, -4, 3) / core.f(P0, 0, 3) < 0, L + ': the line y = 3 passes inside both eyes (the test\'s own arithmetic)');
      /* D: each slider alone, from the button's state */
      await slide(p, 'sH', 0.5); st = await state(p);
      checkState(st, P0, 0.5, 0, L + ' height alone to 0.5');
      must(st.say === 'The line crosses the curve twice.', L + ': the height alone, to a line between eyes and mouth: twice ("' + st.say + '")');
      await slide(p, 'sH', -3.5); st = await state(p);
      checkState(st, P0, -3.5, 0, L + ' height alone to -3.5');
      await slide(p, 'sS', 1); st = await state(p);
      checkState(st, P0, -3.5, 1, L + ' tilt alone to 1');
      const sayBefore = st.say, dBefore = st.d, eqBefore = st.eq;
      await slide(p, 'sM', -1.5); st = await state(p);
      checkState(st, { ...P0, m: -1.5 }, -3.5, 1, L + ' grin alone to -1.5');
      must(st.d !== dBefore && st.eq !== eqBefore, L + ': the grin alone redraws the curve and rewrites the equation');
      await slide(p, 'sC', 0.25); st = await state(p);
      checkState(st, { ...P0, m: -1.5, c: 0.25 }, -3.5, 1, L + ' ink alone to 0.25');
      /* a face slider must also recount the line: a line that crosses the wide grin and misses the narrow one */
      await slide(p, 'sS', 0); await slide(p, 'sH', -3.5); await slide(p, 'sC', 1); await slide(p, 'sM', -3);
      const wide = (await state(p)).say;
      await slide(p, 'sM', -4.5); st = await state(p);
      checkState(st, { ...P0, m: -4.5 }, -3.5, 0, L + ' grin alone to -4.5 under a line at -3.5');
      must(st.say !== wide, L + ': narrowing the grin alone changes the count under a line that crossed it ("' + wide + '" then "' + st.say + '")');
      /* a touch: the line along the level where the grin begins touches the mouth's two corners */
      await slide(p, 'sM', -3); await slide(p, 'sH', -3); st = await state(p);
      checkState(st, P0, -3, 0, L + ' the line along y = -3');
      must(st.say === 'The line crosses the curve twice and touches it twice.', L + ': along y = -3 the line crosses twice and touches twice ("' + st.say + '")');
      /* E: over every face and every kind of sentence the controls stay put */
      let moved = 0, worst = 0;
      const eqH0 = await p.evaluate(() => document.getElementById('eq').getBoundingClientRect().height);
      let eqChanged = 0;
      for (const m of S.m) for (const c of S.c) {
        await slide(p, 'sM', m); await slide(p, 'sC', c);
        const t = await tops(); const dmax = Math.max(...t.map((v, i) => Math.abs(v - tops0[i]))); if (dmax > 0.1) moved++; worst = Math.max(worst, dmax);
        const eh = await p.evaluate(() => document.getElementById('eq').getBoundingClientRect().height); if (Math.abs(eh - eqH0) > 0.1) eqChanged++;
      }
      await slide(p, 'sM', S.m0); await slide(p, 'sC', S.c0);
      const kinds = {};
      for (let hh = Number(S.h.min); hh <= Number(S.h.max); hh += Number(S.h.step)) for (const ss of [0, 0.25, -1, 2]) {
        await slide(p, 'sH', hh); await slide(p, 'sS', ss);
        const t = await tops(); const dmax = Math.max(...t.map((v, i) => Math.abs(v - tops0[i]))); if (dmax > 0.1) moved++; worst = Math.max(worst, dmax);
        kinds[await p.textContent('#say')] = 1;
      }
      must(moved === 0, L + ': the button and the sliders never move, over 48 faces and ' + (37 * 4) + ' lines (moved in ' + moved + ' states, by up to ' + worst.toFixed(1) + ' px)');
      must(eqChanged === 0, L + ': the equation keeps one height over 48 faces');
      must(Object.keys(kinds).length >= 5, L + ': the lines tried made at least five kinds of sentence (' + Object.keys(kinds).length + ')');
      /* H: folds */
      const folds = ['fold-slow', 'fold-seems', 'fold-circle', 'fold-product', 'fold-faces', 'fold-old'];
      const shut = await p.evaluate(ids => ids.map(id => { const d = document.getElementById(id); return d.getBoundingClientRect().height - d.querySelector('summary').getBoundingClientRect().height; }), folds);
      must(shut.every(v => v < 14), L + ': the six folds are shut at load (' + shut.map(v => v.toFixed(0)).join(' ') + ')');
      for (const id of folds) await p.click('#' + id + ' summary');
      const open = await p.evaluate(ids => ids.map(id => { const d = document.getElementById(id); return d.getBoundingClientRect().height - d.querySelector('summary').getBoundingClientRect().height; }), folds);
      must(open.every(v => v > 60), L + ': each fold opens (' + open.map(v => v.toFixed(0)).join(' ') + ')');
      /* I */
      const over = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      must(over <= 0, L + ': nothing reaches past the right edge with every fold open (' + over + ' px)');
      const picBox = await p.evaluate(() => { const r = document.getElementById('pic').getBoundingClientRect(); return { w: r.width, h: r.height, l: r.left, r: r.right }; });
      must(near(picBox.w, picBox.h, 0.6) && picBox.l >= 0 && picBox.r <= w && picBox.w >= 250, L + ': the picture is a square of at least 250 px inside the screen (' + picBox.w.toFixed(0) + ' by ' + picBox.h.toFixed(0) + ')');
      if (name === 'phone' || name === 'desk') {
        must((await p.locator('#moat tr').count()) === 7 && (await p.locator('#faces tr').count()) === 8, L + ': the two tables have their rows (six widths of mouth; seven faces)');
        const links = await p.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href')));
        const local = links.filter(l => !/^https?:/.test(l) && !l.startsWith('#') && !l.startsWith('../'));
        const dir = path.dirname(PAGE);
        const missing = local.filter(l => !fs.existsSync(path.join(dir, l)) && !fs.existsSync(path.join(dir, l.replace(/\.md$/, '.html'))) && !fs.existsSync(path.join(dir, l.replace(/\.html$/, '.md'))));
        must(local.length >= 6 && missing.length === 0, L + ': every link to a file finds its file (' + local.length + ' links; missing: ' + missing.join(' ') + ')');
        await p.screenshot({ path: path.join(OUT, name + '-all.png'), fullPage: true });
      }
      await ctx.close();
    }

    /* G: the picture read back from pixels, light and dark */
    for (const scheme of ['light', 'dark']) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, colorScheme: scheme });
      const p = await ctx.newPage(); await p.goto(URL);
      await p.click('#eyes');
      const box = await p.evaluate(() => { const r = document.getElementById('pic').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; });
      const shot = await p.screenshot({ clip: { x: box.x, y: box.y, width: box.w, height: box.h } });
      fs.writeFileSync(path.join(OUT, 'pic-' + scheme + '.png'), shot);
      /* decode by drawing the PNG into a canvas in the page */
      const pix = await p.evaluate(async ({ b64, pts }) => {
        const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
        const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0);
        return { w: img.width, h: img.height, v: pts.map(q => { const X = Math.round((q[0] + 9) / 18 * img.width), Y = Math.round((9 - q[1]) / 18 * img.height); const d = g.getImageData(Math.min(img.width - 1, X), Math.min(img.height - 1, Y), 1, 1).data; return [d[0], d[1], d[2]]; }) };
      }, { b64: shot.toString('base64'), pts: (() => {
        const ls = core.loops(P0, S.L, S.n).slice().sort((u, v) => v.length - u.length);
        const face = ls[0], mouth = ls[1], eye = ls[2];
        const lowest = lp => lp.reduce((a, q) => q[1] < a[1] ? q : a);
        const mid = lp => [lp.reduce((a, q) => a + q[0], 0) / lp.length, lp.reduce((a, q) => a + q[1], 0) / lp.length];
        const cross = core.meet(P0, 3, 0).cross;
        return [face[Math.floor(face.length / 3)], lowest(mouth), [0, -5], mid(eye), [0, 3], [cross[0], 3], [0, 1.2], [0, -7.3]];
      })() });
      const lum = c => 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2];
      const [onFace, onMouth, inMouth, inEye, onLine, onDot, blank, belowMouth] = pix.v;
      const ground = lum(blank), ink = scheme === 'light' ? (v => lum(v) < ground - 90) : (v => lum(v) > ground + 90);
      const orange = v => v[0] > 180 && v[0] - v[2] > 100 && v[0] - v[1] > 50;
      must(ink(onFace), scheme + ': the outline is inked where the core says it runs (' + onFace + ' on ' + blank + ')');
      must(ink(onMouth), scheme + ': the mouth\'s lowest point is inked (' + onMouth + ')');
      must(Math.abs(lum(inMouth) - ground) < 12, scheme + ': inside the mouth is bare ground: the loops are not filled (' + inMouth + ')');
      must(Math.abs(lum(inEye) - ground) < 60 || orange(inEye), scheme + ': inside the eye is not ink (' + inEye + ')');
      must(orange(onLine), scheme + ': the line is in its own colour (' + onLine + ')');
      must(orange(onDot), scheme + ': a dot sits where the line crosses the outline (' + onDot + ')');
      must(Math.abs(lum(belowMouth) - ground) < 12, scheme + ': between mouth and outline is bare ground (' + belowMouth + ')');
      must(scheme === 'light' ? ground > 200 : ground < 60, scheme + ': the ground is ' + (scheme === 'light' ? 'light' : 'dark') + ' (' + blank + ')');
      await ctx.close();
    }

    /* J: without JavaScript */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, javaScriptEnabled: false });
      const p = await ctx.newPage(); await p.goto(URL);
      const r = { d: await p.getAttribute('#curve', 'd'), say: (await p.textContent('#say')).trim(), eq: (await p.textContent('#eq')).trim(),
                  dots: await p.locator('#dots circle').count(), btn: await p.locator('#eyes').boundingBox(), sl: await p.locator('#sH').boundingBox(),
                  ns: await p.locator('noscript p').count() };
      const e = expect(P0, Number(S.h.start), Number(S.s.start));
      must(r.d === e.d, 'no script: the picture is there, and is the core\'s');
      must(r.say === e.say && r.eq === e.eq, 'no script: the sentence and the equation are the core\'s ("' + r.say + '")');
      must(r.dots === e.cross.length + e.touch.length, 'no script: the dots are there');
      must(r.btn === null && r.sl === null, 'no script: the button and the sliders have no box');
      const txt = await p.content();
      must(/The button and the sliders need JavaScript/.test(txt), 'no script: a sentence says what needs JavaScript');
      await ctx.close();
    }

    /* K: a scrolling thumb, and a sliding finger, by raw touches */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
      const p = await ctx.newPage(); await p.goto(URL);
      const cdp = await ctx.newCDPSession(p);
      for (const id of ['sH', 'sS', 'sM', 'sC']) {
        await p.evaluate(i => document.getElementById(i).scrollIntoView({ block: 'center' }), id);
        await p.waitForTimeout(150);
        const before = await state(p), y0 = await p.evaluate(() => window.scrollY);
        const bx = await p.locator('#' + id).boundingBox();
        const x = bx.x + bx.width * 0.8, y = bx.y + bx.height / 2;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
        for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + k, y: y - 22 * k }] }); await p.waitForTimeout(16); }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
        await p.waitForTimeout(350);
        const after = await state(p), y1 = await p.evaluate(() => window.scrollY);
        must(y1 !== y0, 'thumb on ' + id + ': the page scrolled under the thumb (' + y0 + ' to ' + y1 + ')');
        must(after.h === before.h && after.s === before.s && after.m === before.m && after.c === before.c && after.say === before.say && after.d === before.d && after.eq === before.eq,
          'thumb on ' + id + ': a scrolling thumb changes nothing (sliders ' + [before.h, before.s, before.m, before.c] + ' then ' + [after.h, after.s, after.m, after.c] + ')');
      }
      /* a finger that slides along the height slider moves it, and the page follows */
      await p.evaluate(() => document.getElementById('sH').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
      const bx = await p.locator('#sH').boundingBox(); const y = bx.y + bx.height / 2;
      const before = await state(p);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: bx.x + bx.width * 0.5, y }] });
      for (let k = 1; k <= 8; k++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: bx.x + bx.width * (0.5 + 0.035 * k), y }] }); await p.waitForTimeout(16); }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      await p.waitForTimeout(200);
      const after = await state(p);
      must(after.h > before.h, 'a finger sliding along the height slider moves it (' + before.h + ' to ' + after.h + ')');
      checkState(after, P0, after.h, after.s, 'after the sliding finger');
      await ctx.close();
    }

    /* L: pinned words */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 } });
      const p = await ctx.newPage(); await p.goto(URL);
      const words = await p.evaluate(() => {
        const norm = t => t.replace(/\s+/g, ' ').trim();
        const out = { title: document.title, description: document.querySelector('meta[name=description]').getAttribute('content'), picture: norm(document.querySelector('#pic title').textContent) };
        const skip = new Set(['say', 'eq']);
        let i = 0;
        document.querySelectorAll('h1, p, summary, th, td, label, button, noscript').forEach(el => { if (skip.has(el.id) || el.classList.contains('noon-by') || el.closest('.noon-by')) return; out['t' + (i++) + ' ' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')] = norm(el.textContent); });
        return out;
      });
      const pinFile = path.join(HERE, 'pinned-words.json');
      if (process.env.PIN === 'yes') { fs.writeFileSync(pinFile, JSON.stringify(words, null, 1)); console.log('   pinned ' + Object.keys(words).length + ' pieces of text'); }
      const pinned = fs.existsSync(pinFile) ? JSON.parse(fs.readFileSync(pinFile, 'utf8')) : {};
      const keys = new Set([...Object.keys(words), ...Object.keys(pinned)]);
      const diff = [...keys].filter(k => words[k] !== pinned[k]);
      must(diff.length === 0 && Object.keys(pinned).length > 40, 'the unchanging words are the pinned ones (' + Object.keys(pinned).length + ' pieces; different: ' + diff.slice(0, 4).join(' | ') + ')');
      console.log('   words: sha256 ' + crypto.createHash('sha256').update(JSON.stringify(words)).digest('hex').slice(0, 16));
      await ctx.close();
    }

    /* M: a slow phone */
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 });
      const p = await ctx.newPage(); await p.goto(URL);
      const cdp = await ctx.newCDPSession(p);
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      const t = await p.evaluate(async () => {
        const out = { face: [], line: [] }; const sM = document.getElementById('sM'), sH = document.getElementById('sH');
        for (const v of ['-4', '-2', '-1', '-3']) { const t0 = performance.now(); sM.value = v; sM.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.face.push(performance.now() - t0); }
        for (const v of ['3', '-5', '0']) { const t0 = performance.now(); sH.value = v; sH.dispatchEvent(new Event('input', { bubbles: true })); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); out.line.push(performance.now() - t0); }
        return out;
      });
      console.log('   slow phone (CPU x4): a step of the grin ' + t.face.map(v => v.toFixed(0)).join(', ') + ' ms; a step of the line ' + t.line.map(v => v.toFixed(0)).join(', ') + ' ms (each with two frames of waiting)');
      must(Math.max(...t.face) < 250, 'slow phone: a step of a face slider is redrawn within 250 ms (' + Math.max(...t.face).toFixed(0) + ')');
      must(Math.max(...t.line) < 120, 'slow phone: a step of the line is redrawn within 120 ms (' + Math.max(...t.line).toFixed(0) + ')');
      await ctx.close();
    }
  } catch (e) {
    fails++; console.log('STOPPED: ' + String(e && e.stack || e).split('\n').slice(0, 3).join(' | '));
    console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed (the test stopped)');
    if (b) await b.close();
    process.exit(2);
  }
  await b.close();
  console.log('PAGE TEST: ' + asserts + ' assertions, ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
