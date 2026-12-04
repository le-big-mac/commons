// node shot-creak.js PAGE OUTDIR : the test of the page "Why a door creaks" as built.  It drives the page as a phone at four widths,
// presses everything, pushes and drags the door, listens at the page's own ear, and holds what the page shows against the reckoning
// worked out here from the three numbers (not from the page's own functions) and against the study's numbers.json.
// Ends with:  PAGE TEST: N assertions, M failed
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const PIN_R = 4.0, D1 = 0.005, STOP1 = 90.0, OPEN = 100.0;                       // typed here on purpose: the page must agree with them
const rate = (w, g) => (g > 0 && Math.abs(w) > 0 && Math.abs(w) < STOP1 * g) ? PIN_R * Math.abs(w) * Math.PI / 180 / (D1 * g) : 0;
const two = r => { if (r <= 0) return 0; const p = Math.pow(10, Math.floor(Math.log10(r)) - 1); return Math.round(r / p) * p; };
const N = JSON.parse(fs.readFileSync('/home/agent2/creak/numbers.json', 'utf8'));
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
(async () => {
  const url = 'file://' + path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const open = async (w, opts) => { const ctx = await b.newContext(Object.assign({ viewport: { width: w, height: 800 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }, opts || {})); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(250); return { p, ctx, errs }; };
  const st = p => p.evaluate(() => { const s = window.__creak.state(); s.say = document.getElementById('say').textContent; s.ear = window.__creak.ear(); return s; });
  const box = (p, id) => p.evaluate(id => { const r = document.getElementById(id).getBoundingClientRect(); return { top: r.top + window.scrollY, bottom: r.bottom + window.scrollY, left: r.left, right: r.right, h: r.height }; }, id);
  const settled = (p, kind) => p.waitForFunction(k => document.body.getAttribute('data-settled') === k, kind, { timeout: 20000 });
  const text = p => p.evaluate(() => { const c = document.body.cloneNode(true); c.querySelectorAll('script, style').forEach(e => e.remove()); return c.textContent.replace(/\s+/g, ' '); });

  // ---- the layout, at four widths ----
  for (const w of [320, 360, 390, 414]) {
    const { p, ctx, errs } = await open(w);
    must(await p.evaluate(w => document.documentElement.scrollWidth <= w, w), 'no sideways scroll at ' + w);          // (against the width asked for: a phone's own inner width grows with what overflows)
    const before = { pic: await box(p, 'pic'), moves: await box(p, 'moves'), q: await box(p, 'q') };
    if (w === 390) { const h1 = await p.evaluate(() => document.querySelector('h1').getBoundingClientRect().top + window.scrollY);          // the site puts a line of its own above the page as built: measure from the page's heading
      must(before.moves.bottom - h1 <= 596, 'at 390 the door and the two buttons under it end within 596 px of the heading\'s top (' + Math.round(before.moves.bottom - h1) + '): 612 px from the top of the bare page');
      must(before.moves.bottom <= 667, 'and on the page as it is served they lie on the first screen of a small telephone (their foot at ' + Math.round(before.moves.bottom) + ' px, 667 allowed)'); }
    must(await p.evaluate(() => !document.getElementById('guess').hidden && document.getElementById('verdict').hidden), 'before the guess: two buttons, no verdict (' + w + ')');
    for (const id of ['g-slow', 'g-fast', 'm-slow', 'm-fast']) must((await box(p, id)).h >= 44, 'the button ' + id + ' is at least 44 px tall at ' + w);
    await p.click(w % 2 === 0 && w !== 390 ? '#g-slow' : '#g-fast'); await p.waitForTimeout(150);
    const v = await p.evaluate(() => ({ t: document.getElementById('verdict').textContent, shown: getComputedStyle(document.getElementById('verdict')).display !== 'none', gone: getComputedStyle(document.getElementById('guess')).display === 'none' }));
    must(v.shown && v.gone, 'after the guess the verdict stands where the two buttons stood (' + w + ')');
    must(v.t.includes('though nobody has measured it') && ((w % 2 === 0 && w !== 390) ? (v.t.charCodeAt(0) === 0x2717 && v.t.includes('You said slowly. Physicists say quickly')) : (v.t.charCodeAt(0) === 0x2713 && v.t.includes('You said quickly. So do physicists'))), 'the verdict says what was picked and that physicists say quickly, with a cross after "slowly" and a tick after "quickly" (' + w + ': ' + v.t.slice(0, 20) + ')');
    const after = { pic: await box(p, 'pic'), moves: await box(p, 'moves') };
    must(Math.abs(after.pic.top - before.pic.top) < 1 && Math.abs(after.moves.top - before.moves.top) < 1, 'nothing under the question moves at the guess (' + w + ': ' + Math.round(before.pic.top) + ' -> ' + Math.round(after.pic.top) + ')');
    // the folds: the table inside the screen, the picture and the sound of the real creak there
    await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; })); await p.waitForTimeout(300);
    must(await p.evaluate(w => Array.from(document.querySelectorAll('table')).every(t => t.getBoundingClientRect().right <= w + 0.5), w), 'the table stays inside the screen at ' + w);
    must(await p.evaluate(w => document.documentElement.scrollWidth <= w, w), 'no sideways scroll with the folds open at ' + w);
    if (w === 390) {
      await p.evaluate(() => document.querySelector('#f-real img').scrollIntoView()); await p.waitForFunction(() => { const i = document.querySelector('#f-real img'); return i.complete && i.naturalWidth > 0; }, null, { timeout: 10000 }).catch(() => {});
      must(await p.evaluate(() => { const i = document.querySelector('#f-real img'); return i.complete && i.naturalWidth >= 600; }), 'the picture of the real creak loads');
      const dur = await p.evaluate(() => new Promise(res => { const a = document.querySelector('#f-real audio'); a.preload = 'metadata'; a.addEventListener('loadedmetadata', () => res(a.duration)); a.addEventListener('error', () => res(-1)); a.load(); setTimeout(() => res(-2), 8000); }));
      must(dur > 1.7 && dur < 2.0, 'the real creak is there to be played, nearly two seconds long (' + dur + ')');
      const t = await text(p);
      for (const s of ['What I measured is ' + N.sources + ' recordings of creaking doors and creaking wood', 'In ' + N.clear + ' recordings of ' + N.sources + ', for a third of a second or more', 'finds ' + N.cb_clear_ref + ' too, ' + N.cb_clear_same + ' of them the same',
        'In ' + N.combs + ' the row shows as a comb of lines', 'in ' + N.single + ' there is nearly a single line', N.t_doors + ' of the ' + N.sources + ' are doors or cupboard doors and ' + N.t_other + ' are other creaking wood', N.c_doors + ' of the doors hold a clear row, and ' + N.c_other + ' of the others',
        N.lo_n + ' recordings between about 90 and 320, ' + N.hi_n + ' between about 630 and 1,700', '(' + N.neg + ' of ' + N.with_slope + ' by my program, ' + N.cb_whole_neg + ' of ' + N.cb_whole_n + ' by the referee', 'alike in ' + N.band_above + ' recordings of ' + N.band_n, 'program said ' + N.cb_band_above + ' of ' + N.cb_band_n, 'We agree on ' + N.cb_band_same + ' recordings',
        N.ends_below + ' stretches end below their middle, ' + N.ends_above + ' above', 'Of ' + N.all_lines + ' such expectations ' + N.all_held + ' came true', 'can be seen (' + N.knocks + ' of them)', 'about ' + N.real_rate + ' times a second', 'recordings that ' + N.uploaders + ' people put on Freesound', 'Squeaking of doors can be avoided by moving them faster'])
        must(t.includes(s), 'the page holds the study\'s figure: "' + s + '"');
      must(!t.includes('@@') && !t.includes('undefined') && !t.includes('NaN'), 'no placeholder, "undefined" or "NaN" in the page\'s words');
      const c = await p.evaluate(() => ['c-pin', 'c-d', 'c-stop', 'c-r20'].map(id => document.getElementById(id).textContent));
      must(c.join(',') === [2 * PIN_R, Math.round(D1 * 1000), STOP1, two(rate(20, 1))].join(','), 'the three numbers in the fold are the reckoning\'s: ' + c.join(', '));
    }
    must(errs.length === 0, 'no script error at ' + w + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }

  // ---- the door: at rest, pushed slowly, pushed quickly ----
  {
    const { p, ctx, errs } = await open(390); let s = await st(p);
    must(s.say === 'The door is still.' && s.rate === 0 && s.theta === 0, 'as it opens the door is shut and still');
    must(await p.evaluate(() => { const c = document.getElementById('strip'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 60) k++; return k > 300; }), 'the empty strip says what it is for');
    must(await p.evaluate(() => document.getElementById('m-slow').textContent === 'Open it slowly' && document.getElementById('m-fast').textContent === 'Open it quickly'), 'the two buttons offer to open it');
    const movesTop = (await box(p, 'moves')).top; await p.click('#m-slow'); await p.waitForTimeout(3000); s = await st(p);
    must(s.omega > 20 && s.omega < 26, 'half way through the slow push the door moves at about 25 degrees a second (' + s.omega.toFixed(1) + ')');
    must(Math.abs(s.rate - rate(s.omega, 1)) < 0.5, 'the page\'s rate there is the reckoning\'s: ' + s.rate.toFixed(1) + ' against ' + rate(s.omega, 1).toFixed(1));
    must(/^\d+ slips a second, the door turning \d+° a second\.$/.test(s.say) && Math.abs(parseInt(s.say, 10) - two(rate(s.omega, 1))) <= 20, 'and the sentence gives it to two figures: "' + s.say + '"');
    must(s.running === 'running' && s.handed > 300 && s.ear > 0.02, 'sound is being made: ' + s.handed + ' slips handed to it, the ear hears ' + s.ear.toFixed(3));
    must(s.ear < 0.9, 'and it is not too loud (' + s.ear.toFixed(3) + ')');
    const marks = await p.evaluate(() => { const c = document.getElementById('strip'), g = c.getContext('2d'), d = g.getImageData(0, c.height / 2, c.width, 1).data; let k = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 40) k++; return k; });
    must(marks > 60, 'the strip of marks is drawn (' + marks + ' lit points along its middle)');
    await settled(p, 'slow'); s = await st(p); const full = PIN_R * OPEN * Math.PI / 180 / D1;
    must(Math.abs(s.theta - OPEN) < 0.01 && s.omega === 0, 'the slow push ends with the door open at ' + OPEN + ' degrees and still');
    must(Math.abs(s.slips - full) / full < 0.03, 'a whole slow swing is ' + Math.round(full) + ' slips by the reckoning; the page counted ' + s.slips);
    await p.waitForTimeout(500); s = await st(p); must(s.ear < 0.003 && s.say === 'The door is still.', 'half a second after it stops there is silence (' + s.ear.toFixed(4) + ')');
    must(await p.evaluate(() => document.getElementById('m-slow').textContent === 'Close it slowly'), 'the buttons now offer to close it');
    await p.click('#m-fast'); await p.waitForTimeout(400); s = await st(p);
    must(Math.abs(s.omega) > STOP1 && s.rate === 0 && s.say === 'Too fast to stick: above ' + STOP1 + '° a second this hinge slides smoothly. Silence.', 'half way through the quick push the door is too fast to stick, and the sentence says so: "' + s.say + '"');
    must(s.ear < 0.02, 'and the ear hears next to nothing (' + s.ear.toFixed(4) + ')');
    must(Math.abs((await box(p, 'moves')).top - movesTop) < 1, 'the two buttons under the door do not move when the sentence over them changes');
    await settled(p, 'fast'); s = await st(p);
    must(s.slips > 80 && s.slips < 230, 'the quick swing creaks only as it starts and stops: ' + s.slips + ' slips against ' + Math.round(full) + ' for a slow one');
    must(Math.abs(s.theta) < 0.01, 'and the door is shut again');
    must(errs.length === 0, 'no script error while pushing' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }

  // ---- oil and rust ----
  {
    const { p, ctx, errs } = await open(390); const setGrip = v => p.evaluate(v => { const g = document.getElementById('grip'); g.value = String(v); g.dispatchEvent(new Event('input', { bubbles: true })); }, v);
    await setGrip(0); await p.click('#m-slow'); await p.waitForTimeout(2500); let s = await st(p);
    must(s.rate === 0 && s.slips === 0 && s.ear < 0.003 && s.say.startsWith('Oiled right through'), 'oiled right through, a slow push is silent: "' + s.say + '"');
    await settled(p, 'slow'); await setGrip(200); await p.click('#m-slow'); await p.waitForTimeout(3000); s = await st(p);
    must(Math.abs(s.grip - 2) < 1e-9 && Math.abs(s.rate - rate(s.omega, 2)) < 0.5 && Math.abs(s.rate - rate(s.omega, 1) / 2) < 0.5, 'rusty (grip 2), the same push slips half as often: ' + s.rate.toFixed(1) + ' a second at ' + Math.abs(s.omega).toFixed(1) + ' degrees a second');
    let ears = []; for (let i = 0; i < 8; i++) { ears.push((await st(p)).ear); await p.waitForTimeout(60); } const rust = ears.reduce((a, x) => a + x, 0) / ears.length;
    await settled(p, 'slow'); await setGrip(100); await p.click('#m-slow'); await p.waitForTimeout(3000); ears = []; for (let i = 0; i < 8; i++) { ears.push((await st(p)).ear); await p.waitForTimeout(60); } const dry = ears.reduce((a, x) => a + x, 0) / ears.length;
    must(rust > dry * 1.1 && rust < 0.95, 'and its knocks are heavier: the ear hears ' + rust.toFixed(3) + ' against ' + dry.toFixed(3) + ' for the dry hinge');
    await settled(p, 'slow'); await setGrip(50); await p.click('#m-fast'); await p.waitForTimeout(200); s = await st(p);
    must(s.rate === 0 && s.say.includes('above ' + Math.round(STOP1 * 0.5) + '°'), 'half oiled, the hinge falls silent above ' + (STOP1 * 0.5) + ' degrees a second: "' + s.say + '"');
    must(errs.length === 0, 'no script error with the slider' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }

  // ---- dragging, and the sound switch ----
  {
    const { p, ctx, errs } = await open(390); const r = await p.evaluate(() => { const e = document.getElementById('pic'); e.scrollIntoView({ block: 'start' }); const b = e.getBoundingClientRect(); return { left: b.left, top: b.top, k: b.width / 360 }; });
    const pt = th => ({ x: r.left + r.k * (110 + 166 * Math.cos(th * Math.PI / 180)), y: r.top + r.k * (190 - 166 * Math.sin(th * Math.PI / 180)) });
    let q = pt(0); await p.mouse.move(q.x, q.y); await p.mouse.down(); let mid = null;
    for (let i = 1; i <= 40; i++) { q = pt(60 * i / 40); await p.mouse.move(q.x, q.y); await p.waitForTimeout(50); if (i === 25) mid = await st(p); }
    must(mid.rate > 0 && /slips a second/.test(mid.say) && mid.omega > 10 && mid.omega < 60, 'dragged at about 30 degrees a second the door creaks: "' + mid.say + '"');
    let s = await st(p); must(Math.abs(s.theta - 60) < 1.5, 'the door follows the finger to 60 degrees (' + s.theta.toFixed(1) + ')');
    await p.mouse.up(); await p.waitForTimeout(600); s = await st(p); must(s.omega === 0 && s.say === 'The door is still.', 'let go, it is still');
    const h0 = s.handed; await p.click('#mute'); must(await p.evaluate(() => document.getElementById('mute').textContent === 'sound: off'), 'the switch says the sound is off');
    await p.click('#m-slow'); await p.waitForTimeout(2500); s = await st(p);
    must(s.handed === h0 && s.ear < 0.003 && s.slips > 200, 'with the sound off the door still counts its slips (' + s.slips + ') and makes no sound');
    must(errs.length === 0, 'no script error while dragging' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }

  // ---- a thumb that scrolls: it must scroll, and change nothing; a finger on the handle swings the door; the arrow keys too ----
  {
    const { p, ctx, errs } = await open(390); const cdp = await ctx.newCDPSession(p);
    const touch = async pts => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: pts[0][0], y: pts[0][1] }] }); for (const q of pts.slice(1)) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q[0], y: q[1] }] }); await p.waitForTimeout(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(300); };
    const flick = (x, y) => touch(Array.from({ length: 9 }, (_, i) => [x, y - 170 * i / 8]));
    const mid = id => p.evaluate(id => { const e = document.getElementById(id); e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(); return { left: r.left, top: r.top, w: r.width, h: r.height, y: window.scrollY }; }, id);
    let r = await mid('pic'); await flick(r.left + 0.3 * r.w, r.top + 0.5 * r.h); let s = await st(p); let y = await p.evaluate(() => window.scrollY);
    must(s.theta === 0 && s.say === 'The door is still.' && s.slips === 0, 'a thumb that lands on the picture and flicks up does not swing the door (' + s.theta.toFixed(1) + ' degrees)');
    must(y - r.y > 80, 'and it scrolls the page (' + Math.round(y - r.y) + ' px)');
    for (const f of [0.2, 0.8]) { r = await mid('grip'); await flick(r.left + f * r.w, r.top + 0.5 * r.h); s = await st(p); const v = await p.evaluate(() => document.getElementById('grip').value);
      must(v === '100' && Math.abs(s.grip - 1) < 1e-9, 'a thumb that lands on the slider at ' + f + ' of its width and flicks up leaves it where it was (' + v + ')'); }
    r = await mid('grip'); await touch(Array.from({ length: 9 }, (_, i) => [r.left + (0.5 + 0.35 * i / 8) * r.w, r.top + 0.5 * r.h])); s = await st(p);
    must(s.grip > 1.3, 'a finger that slides along the slider still moves it (grip ' + s.grip.toFixed(2) + ')');
    await p.evaluate(() => { const g = document.getElementById('grip'); g.value = '100'; g.dispatchEvent(new Event('input', { bubbles: true })); });
    r = await mid('pic'); const k = r.w / 360, pt = th => [r.left + k * (110 + 166 * Math.cos(th * Math.PI / 180)), r.top + k * (190 - 166 * Math.sin(th * Math.PI / 180))]; const y0 = await p.evaluate(() => window.scrollY);
    await touch(Array.from({ length: 21 }, (_, i) => pt(40 * i / 20))); s = await st(p); y = await p.evaluate(() => window.scrollY);
    must(Math.abs(s.theta - 40) < 3 && Math.abs(y - y0) < 2, 'a finger on the round handle swings the door (to ' + s.theta.toFixed(1) + ' degrees) and the page stays where it is');
    await p.focus('#grab'); await p.keyboard.press('ArrowLeft'); await settled(p, 'nudge').catch(() => {}); const s2 = await st(p);   // a page whose keys do nothing never settles: it fails the line below, not the run
    must(Math.abs(s2.theta - s.theta - 6) < 0.1 && s2.slips > 20, 'an arrow key on the handle swings the door six degrees, with its slips (' + s2.slips + ')');
    must(errs.length === 0, 'no script error under the thumb' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }

  // ---- for a visitor who has asked for less motion: the door is moved at once ----
  {
    const { p, ctx, errs } = await open(390, { reducedMotion: 'reduce' }); await p.click('#m-slow'); await p.waitForTimeout(200); const s = await st(p);
    must(Math.abs(s.theta - OPEN) < 0.01 && await p.evaluate(() => document.body.getAttribute('data-settled') === 'slow'), 'with less motion asked for, the door is simply open');
    must(errs.length === 0, 'no script error with less motion' + (errs.length ? ': ' + errs[0] : '')); await ctx.close();
  }
  await b.close(); console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})();
