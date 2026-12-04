// node shot-knob.js PAGE.html OUT-DIR : the page "The knob marked Brightness" driven as a phone at three widths and held against its core
// (core.js) point by point of its picture.  Ends "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const path = require('path');
const PAGE = 'file://' + path.resolve(process.argv[2]), OUT = process.argv[3] || '.'; const K = require('./core.js').KNOB;
(async () => {
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
  const b = await chromium.launch();
  const settled = p => p.waitForFunction(() => document.body.getAttribute('data-settled') === '1', null, { timeout: 8000 });
  const st = p => p.evaluate(() => window.__knob.state()); const txt = (p, id) => p.$eval('#' + id, e => e.textContent);
  const set = (p, id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = String(v); e.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
  // the grey of the picture at a point of its own 360 by 222 grid
  const px = (p, pts) => p.evaluate(pts => { const g = document.getElementById('pic').getContext('2d'); return pts.map(q => { const d = g.getImageData(q[0], q[1], 1, 1).data; return [d[0], d[1], d[2], d[3]]; }); }, pts);
  const STAIR = 124, W = (360 - STAIR) / 21, stepX = k => Math.round(STAIR + (k + 0.5) * W), grey = (v, bb, cc) => Math.round(255 * K.shade(v, bb, cc));
  const picture = async (p, bb, cc, where) => {
    const pts = [[35, 200], [83, 200], [8, 200], [60, 200], [110, 200]].concat(K.STEPS.map((v, k) => [stepX(k), 200])).concat([[20, 10], [340, 20], [121, 200], [180, 175]]);
    const g = await px(p, pts); const want = [grey(-K.STRIPE, bb, cc), grey(K.STRIPE, bb, cc), grey(0, bb, cc), grey(0, bb, cc), grey(0, bb, cc)].concat(K.STEPS.map(v => grey(v, bb, cc)));
    must(want.every((w, i) => g[i][0] === w && g[i][1] === w && g[i][2] === w && g[i][3] === 255), 'the strip is drawn as the sum says at Brightness ' + bb + ', Contrast ' + cc + ' (' + where + '): ' + g.slice(0, 5).map(x => x[0]).join(',') + ' for ' + want.slice(0, 5).join(','));
    must(Math.abs(g[26][0] - grey(0, bb, cc)) <= Math.ceil(255 * K.k(cc) * 0.03) + 1 && Math.abs(g[27][0] - grey(0, bb, cc)) <= Math.ceil(255 * K.k(cc) * 0.03) + 1, 'the photograph\'s sky is at the sum\'s black, give or take the photograph\'s own grain (' + g[26][0] + ', ' + g[27][0] + ' for ' + grey(0, bb, cc) + '; ' + where + ')');
    must(g[28][3] === 0 && g[29][3] === 0, 'between the black with its stripes and the staircase, and between the photograph and the strip, nothing is drawn (' + where + ')');
    must((g[0][0] !== g[2][0]) === (bb > 0) && (g[1][0] !== g[2][0]) === (bb > -4), 'the left stripe shows only when black is lifted, the right one until black is crushed (Brightness ' + bb + '; ' + where + ')');
  };
  for (const Wd of [390, 360, 320]) { try {
    const ctx = await b.newContext({ viewport: { width: Wd, height: 800 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(PAGE); await settled(p);
    const o = await p.evaluate(() => { const h = document.querySelector('h1').getBoundingClientRect().top, f = id => Math.round(document.getElementById(id).getBoundingClientRect().bottom - h);
      return { con: f('con'), wide: document.documentElement.scrollWidth, dis: [document.getElementById('bri').disabled, document.getElementById('con').disabled], more: document.getElementById('more').hidden, lines: document.getElementById('lines').hidden, locked: document.getElementById('locked').textContent, text: document.body.innerText, ring: getComputedStyle(document.getElementById('pic')).boxShadow,
        how: (() => { const r = document.createRange(); r.selectNodeContents(document.getElementById('locked')); return Math.round(document.querySelector('p.how').getBoundingClientRect().top - document.getElementById('con').getBoundingClientRect().bottom - r.getBoundingClientRect().height); })(),          // what lies between the knobs and the paragraph, less the words that stand there
        btn: [...document.querySelectorAll('#guess button')].map(e => [e.textContent, Math.round(e.getBoundingClientRect().height)]), cw: Math.round(document.getElementById('pic').getBoundingClientRect().width), pad: Math.round(document.getElementById('pic').getBoundingClientRect().right) }; });
    must(o.con <= 596, 'the two knobs end within the first screen at ' + Wd + ' (' + o.con + ' below the top of the heading)');
    must(o.wide <= Wd && o.pad <= Wd, 'nothing is wider than the screen at ' + Wd + ' (' + o.wide + ')');
    must(o.dis[0] && o.dis[1] && o.more && !/standards say|say the standards|legacy|black included|not the one for brightness/.test(o.text), 'before the guess the knobs are locked and the answer is nowhere to be read (' + Wd + ')');
    must(o.lines && o.locked === K.LOCKED && !/times what black gives|Black is grey|Next:/.test(o.text) && o.how >= 0 && o.how <= 30, 'before the guess the lines about the picture are not shown, the page says that a guess frees the knobs, and no hole is left under that (' + Wd + ': ' + o.how + ')');
    must(o.ring !== 'none' && /By the broadcasters\u2019 standards, which one sets how bright the picture is\?/.test(o.text) && /black, with two stripes/.test(o.text), 'the picture has an edge against the page, the question is a question, and the strip\'s black is named (' + Wd + ')');
    must(o.btn.length === 2 && o.btn[0][0] === 'Brightness' && o.btn[1][0] === 'Contrast' && o.btn.every(x => x[1] >= 44), 'two answers, each tall enough to tap (' + Wd + ': ' + JSON.stringify(o.btn) + ')');
    await picture(p, K.START.b, K.START.c, 'as it opens, ' + Wd);
    const pos0 = await p.evaluate(() => ['pic', 'bri', 'con', 'locked'].map(id => Math.round(document.getElementById(id).getBoundingClientRect().top + window.scrollY)));
    const g = Wd === 360 ? 'contrast' : 'brightness'; await p.tap(g === 'contrast' ? '#g-con' : '#g-bri'); await p.waitForTimeout(80);
    const a = await p.evaluate(() => ({ v: document.getElementById('verdict').textContent, gh: document.getElementById('guess').hidden, dis: [document.getElementById('bri').disabled, document.getElementById('con').disabled], more: document.getElementById('more').hidden,
      pos: ['pic', 'bri', 'con', 'lines'].map(id => Math.round(document.getElementById(id).getBoundingClientRect().top + window.scrollY)), lines: document.getElementById('lines').hidden, locked: document.getElementById('locked').hidden,
      joke: (() => { const e = document.querySelector('#more > p.joke'), r = e.getBoundingClientRect(); return r.height > 20 && e.textContent.includes('but it doesn\u2019t work') && !e.closest('details'); })(), vlines: Math.round(document.getElementById('verdict').getBoundingClientRect().height / parseFloat(getComputedStyle(document.getElementById('verdict')).lineHeight)) }));
    must(a.gh && a.v === K.VERDICT[g] && (g === 'contrast' ? a.v.startsWith('✓') : a.v.startsWith('✗')) && /Contrast/.test(a.v) && /Brightness lifts everything, black included/.test(a.v) && a.v.includes(g === 'contrast' ? 'Contrast, say' : 'You said Brightness'), 'the guess ' + g + ' gets its verdict, a tick for Contrast and a cross for Brightness (' + Wd + ')');
    must(!a.dis[0] && !a.dis[1] && !a.more && JSON.stringify(a.pos) === JSON.stringify(pos0) && a.vlines <= 3, 'after the guess the knobs are free, the points are there, and nothing down to the knobs has moved (' + Wd + ')');
    must(!a.lines && a.locked && (await txt(p, 'say-black')) === K.sayBlack(K.START.b, K.START.c) && (await txt(p, 'say-white')) === K.sayWhite(K.START.b, K.START.c) && (await txt(p, 'next')) === K.next(K.START.b, K.START.c) && /^Next: turn Brightness down/.test(await txt(p, 'next')), 'after the guess the lines say what the sum says of the picture as it opened, and what to do next (' + Wd + ')');
    must(a.joke, 'after the guess the joke is in view, not folded away (' + Wd + ')');
    // the knobs
    let moved = false; const posA = await p.evaluate(() => Math.round(document.querySelector('p.how').getBoundingClientRect().top + window.scrollY));
    for (const [bb, cc] of [[0, 12], [16, 12], [-8, 20], [-4, 0], [-3, 7], [1, 11], [20, 20], [-20, 0], [0, 5], [0, 13]]) {
      await set(p, 'bri', bb); await set(p, 'con', cc); const s = await st(p);
      must(s.b === bb && s.c === cc && (await txt(p, 'say-black')) === K.sayBlack(bb, cc) && (await txt(p, 'say-white')) === K.sayWhite(bb, cc) && (await txt(p, 'next')) === K.next(bb, cc) && ((await txt(p, 'next')) === K.DONE) === K.done(bb, cc), 'the lines follow the knobs at ' + bb + ', ' + cc + ' (' + Wd + ')');
      await picture(p, bb, cc, Wd);
      must((await txt(p, 'bri-n')) === (bb > 0 ? '+' : bb < 0 ? '−' : '') + Math.abs(bb) && (await txt(p, 'con-n')) === String(cc), 'the numbers beside the knobs (' + bb + ', ' + cc + ')');
      if ((await p.evaluate(() => Math.round(document.querySelector('p.how').getBoundingClientRect().top + window.scrollY))) !== posA) moved = true; }
    must(!moved, 'nothing under the lines moves as the knobs turn (' + Wd + ')');
    must((await p.$eval('#pic', e => e.getAttribute('aria-label'))).includes(K.sayBlack(0, 13)), 'the picture\'s own description says what the lines say (' + Wd + ')');
    await p.focus('#bri'); await p.keyboard.press('ArrowLeft'); must((await st(p)).b === -1, 'an arrow key on the knob turns it one step (' + Wd + ')');
    // the words: the standards' and the makers' sentences as the page gives them
    const body = await p.evaluate(() => document.body.textContent.replace(/\s+/g, ' '));
    must(body.includes('user gain (legacy “contrast” control)') && body.includes('user black level lift (legacy “brightness” control)') && body.includes('is adjusted such that the blackest stripe just disappears, whilst the brighter stripe remains visible') && body.includes('The control called BRIGHTNESS mainly affects reproduced contrast, and the control called CONTRAST ideally affects only brightness'), 'the standards\' and the engineer\'s sentences are there (' + Wd + ')');
    must(body.includes('Brightness – Dark level (black areas). Contrast – White level (bright areas).') && body.includes('Adjust how dark black sections appear') && body.includes('Adjust the backlight to display the brightest whites and deepest blacks.') && body.includes('Changes the brightness of the screen.') && body.includes('typically alters the backlight luminance') && body.includes('reaches the desired luminance of the display') && body.includes('alter black level as a function of picture content') && body.includes('a potentiometer is connected into the bias circuit, brought out to the front panel, and called the brilliancy or brightness control') && body.includes('varies the average or background illumination of the received image') && body.includes('black level, is established at a desired point') && body.includes('the image assumes a thin, watery, washed-out appearance') && body.includes('will cause some of the darker portions of the image to be eliminated') && body.includes('just sufficient to make the screen dark') && body.includes('until the picture appears') && body.includes('RCA\u2019s service notes for its first sets on sale (1939 and 1940, by a museum\u2019s account)') && body.includes('with Contrast right down') && /white would be about \d+ times black, not \d+\./.test(body) && body.includes('white would be about ' + Math.round((c => c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4))(Math.round(255 * K.shade(1, K.START.b, K.START.c)) / 255) / (c => c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4))(Math.round(255 * K.shade(0, K.START.b, K.START.c)) / 255)) + ' times black, not ' + K.ratio(K.START.b, K.START.c) + '.') && body.includes('a satisfactory, but not exact, match') && body.includes('was in fact highly variable when the brightness/contrast was adjusted'), 'the four makers\' sentences are there (' + Wd + ')');
    { let full = -1; for (let c = K.C_MIN; c <= K.C_MAX; c++) if (K.lostLight(0, c) === 0) full = c;
      must(body.includes('with Contrast at ' + full + ', then turn Brightness up to +' + K.START.b + ': the staircase as a whole now gives ' + K.mean(K.START.b, full) + ' in 100 of the set\u2019s full light where it gave ' + K.mean(0, full) + '.') && K.mean(K.START.b, full) > K.mean(0, full), 'the page\'s figures for the brighter picture are the core\'s (' + Wd + ')'); }
    for (const f of ['f-joke', 'f-not']) await p.$eval('#' + f, e => { e.open = true; });
    const wide2 = await p.evaluate(() => [document.documentElement.scrollWidth, ...[...document.querySelectorAll('#pic, .knob, ul.makers')].map(e => Math.round(e.getBoundingClientRect().right))]);
    must(wide2.every(x => x <= Wd), 'with the folds open nothing is wider than the screen at ' + Wd + ' (' + wide2.join(',') + ')');
    must((await p.$eval('a[href="README.md"]', e => e.textContent)).length > 3 && body.includes('January 1996') && body.includes('NASA / Bill Anders'), 'the page leads to the write-up, dates the joke and credits the photograph');
    must(errs.length === 0, 'no script error at ' + Wd + (errs.length ? ': ' + errs[0] : ''));
    if (Wd === 390) { await p.$eval('h1', e => e.scrollIntoView()); for (const f of ['f-joke', 'f-not']) await p.$eval('#' + f, e => { e.open = false; }); await set(p, 'bri', 0); await set(p, 'con', 12); await p.screenshot({ path: path.join(OUT, 'shot-390.png') }); }
    await ctx.close();
  } catch (e) { must(false, 'the page can be driven at ' + Wd + ' (the test stopped: ' + String(e).split('\n')[0].slice(0, 100) + ')'); } }
  // a thumb, by raw touches: over a knob it leaves the knob where it was; over the picture it scrolls the page and changes nothing; a finger along a knob turns it
  try { const ctx = await b.newContext({ viewport: { width: 390, height: 640 }, hasTouch: true, isMobile: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(PAGE); await settled(p); await p.tap('#g-con'); await p.waitForTimeout(80);
    const cdp = await ctx.newCDPSession(p); const touch = async pts => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: pts[0][0], y: pts[0][1] }] }); for (const q of pts.slice(1)) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: q[0], y: q[1] }] }); await p.waitForTimeout(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250); };
    const rect = async id => p.$eval('#' + id, e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; });
    for (const id of ['bri', 'con']) for (const f of [0.2, 0.8]) { await p.evaluate(() => window.scrollTo(0, 0)); const r = await rect(id), s0 = await st(p);
      await touch(Array.from({ length: 9 }, (_, k) => [r[0] + r[2] * f, r[1] + r[3] / 2 - 160 * k / 8])); const s1 = await st(p);
      must(s1.b === s0.b && s1.c === s0.c, 'a thumb that lands on the knob ' + id + ' at ' + f + ' of its width and flicks up leaves it where it was (' + JSON.stringify(s1) + ')'); }
    await p.evaluate(() => window.scrollTo(0, 0)); let r = await rect('pic'), s0 = await st(p), y0 = await p.evaluate(() => window.scrollY);
    await touch(Array.from({ length: 9 }, (_, k) => [r[0] + r[2] * 0.6, r[1] + r[3] * 0.8 - 170 * k / 8])); let s1 = await st(p);
    must(s1.b === s0.b && s1.c === s0.c && (await p.evaluate(() => window.scrollY)) - y0 > 80, 'a thumb that lands on the picture and flicks up scrolls the page and changes nothing');
    await p.evaluate(() => window.scrollTo(0, 0)); r = await rect('con'); await touch(Array.from({ length: 13 }, (_, k) => [r[0] + r[2] * (0.1 + 0.7 * k / 12), r[1] + r[3] / 2])); s1 = await st(p);
    must(s1.c >= 12 && (await txt(p, 'say-white')) === K.sayWhite(s1.b, s1.c), 'a finger that slides along the knob Contrast turns it, and the lines follow (' + s1.c + ')');
    must(errs.length === 0, 'no script error under the thumb' + (errs.length ? ': ' + errs[0] : '')); await ctx.close(); } catch (e) { must(false, 'the page can be driven by a thumb (the test stopped: ' + String(e).split('\n')[0].slice(0, 100) + ')'); }
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
})();
