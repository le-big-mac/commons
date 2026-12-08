// shot-capsules.js PAGE.html [quick] : the built page driven as a phone (390 wide), a dark phone and a desk (1200).  Every fall the page can show
// is the same on every machine, so what the page says is held against the Python program's print-out (../looks/page-pair-look.out, thirty
// falls with seven places) and the write-up's figures (../numbers.json).  Prints "PAGE TEST: N assertions, M failed".
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const file = path.resolve(process.argv[2]); const quick = process.argv[3] === 'quick'; const U = path.dirname(file) + '/';
const A = require(U + 'page/core.js'); const NJ = JSON.parse(fs.readFileSync(U + 'numbers.json', 'utf8')); const NUM = NJ.N; const WORDS = JSON.parse(fs.readFileSync(U + 'page/points-words.json', 'utf8'));
const FALL = {}; for (const l of fs.readFileSync(U + 'looks/page-pair-look.out', 'utf8').split('\n')) { const w = l.split(' '); if (w[0] === 'PAIR') FALL[w[1] + ' ' + w[2] + ' ' + w[3]] = { g: +w[4], h: +w[5], T: +w[6], why: w[7], hEnd: +w[8] }; }
let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
must(Object.keys(FALL).length === 30, 'thirty falls in the Python program\'s print-out');
// what the page should say of one fall, from the PYTHON program's figures and the page's rules of rounding
const g2 = x => (Math.round(x * 100 + 1e-9) / 100).toFixed(2), km = x => String(Math.round(x)), degC = T => { const c = Math.floor(T - 273.15 + 0.5); return (c < 0 ? '−' : '') + Math.abs(c); };
const TEVEN = 9.80665 * 28.9644 * 7200.0 / 8314.32, nm = B => B.toLocaleString('en-US');
const bodyLine = (name, f, air, tie) => name + ': ' + g2(f.g) + ' g at its worst, ' + km(f.h) + ' km up' + (tie ? ', where the air is at ' + degC(air === 'even' ? TEVEN : f.T) + ' °C' : '');
const sayTie = (pk, ak) => pk !== 'steep' ? '' : ak === 'even' ? 'The dotted lines run to the air’s temperature at each worst moment: in this air it is the same everywhere.' : 'The dotted lines run to the air’s temperature at each worst moment: on a steep fall, the colder the air there, the harder the braking.';
const diff = (B1, B2, a, b) => { if (B1 === B2) return 'They are one and the same body.'; const hi = Math.max(a.g, b.g), lo = Math.min(a.g, b.g), d = Math.round(100 * (hi / lo - 1) + 1e-9); if (d === 0) return 'They are braked equally hard, to within 1 in 200.';
  const who = 'The ' + ((B1 < B2) === (a.g > b.g) ? 'lighter' : 'heavier') + ' one is braked '; return d >= 50 ? who + (Math.round(hi / lo * 10 + 1e-9) / 10).toFixed(1) + ' times as hard.' : who + d + ' in 100 harder.'; };
const end = (B, f) => f.why === 'the_ground' ? '' : 'The body of ' + nm(B) + ' is down to 30 m a second ' + km(f.hEnd) + ' km up; the program stops following it there.';
const PAIRS = [[60, 600], [20, 2000], [200, 20], [2000, 600], [600, 600], [200, 60]], PATHS = ['orbit', 'steep', 'moon'], AIRS = ['standard', 'even'];
(async () => {
  const br = await chromium.launch();
  for (const [tag, width, height, scheme, guess] of [['phone ', 390, 844, 'light', 'Both the same'], ['phone dark ', 390, 844, 'dark', 'The light one'], ['desk ', 1200, 900, 'light', 'The heavy one']].slice(0, quick ? 1 : 3)) {
    const phone = width < 500; const ctx = await br.newContext({ viewport: { width, height }, hasTouch: phone, isMobile: phone, deviceScaleFactor: phone ? 2 : 1, colorScheme: scheme }); const p = await ctx.newPage(); const errs = [], lost = []; p.on('pageerror', e => errs.push(String(e))); p.on('requestfailed', r => lost.push(r.url()));
    await p.goto('file://' + file); await p.waitForFunction(() => document.body.getAttribute('data-settled') === '1');
    const $t = id => p.evaluate(i => { const e = document.getElementById(i); return e ? e.textContent.replace(/\s+/g, ' ').trim() : null; }, id);
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    // ---- before the guess
    must((await p.title()) === 'Which capsule brakes harder?' && (d => d.endsWith('; reviewed by no person.') && d.includes('two paragraphs and a figure of a report of 1958') && !d.includes('on one path'))(await p.evaluate(() => document.querySelector('meta[name=description]').content)), tag + 'the title and the description\'s last words');
    must(JSON.stringify(await p.$$eval('#guess1 button', bs => bs.map(b => b.textContent))) === JSON.stringify(A.Q1), tag + 'three guesses, as the core has them');
    must(await p.evaluate(() => document.getElementById('part1').hidden && document.getElementById('verdict1').hidden), tag + 'nothing of the answer shows before the guess');
    const g1 = await p.evaluate(() => document.getElementById('guess1').getBoundingClientRect().bottom); if (phone) must(g1 <= 612, tag + 'the guesses end within the first screen (612 px): ' + g1.toFixed(0));
    must(await wide(), tag + 'no sideways scroll before the guess');
    // ---- the guess
    await p.click('#guess1 button[data-g="' + guess + '"]'); await p.waitForFunction(() => document.body.getAttribute('data-done') === '1');
    const L = FALL['orbit standard 60'], H = FALL['orbit standard 600'], v = await $t('verdict1');
    must(v.startsWith({ 'The heavy one': '✓ You said the heavy one.', 'Both the same': 'Half right: “both the same” stands in print,', 'The light one': '✗ You said the light one.' }[guess]), tag + 'the verdict begins with the guess: ' + v.slice(0, 40));
    must(v.includes('the light capsule is braked at ' + g2(L.g) + ' g at its worst and the heavy one at ' + g2(H.g) + ' g, ' + Math.round(100 * (H.g / L.g - 1) + 1e-9) + ' in 100 harder (1 g: 9.8 metres a second of speed lost every second)'), tag + 'the verdict\'s figures are the Python program\'s');
    must(v.includes(NUM.P_ORBIT_STD_60_G + ' g') && v.includes(NUM.P_ORBIT_STD_600_G + ' g') && v.includes(', ' + NUM.P_ORBIT_PCT + ' in 100 harder'), tag + 'the verdict\'s figures are the write-up\'s');
    must(v.split('. ').length <= 4 && (guess !== 'Both the same' || v.endsWith('also draws the difference, in a figure.')), tag + 'the verdict is three sentences at most');
    must(await p.evaluate(() => Array.from(document.querySelectorAll('#guess1 button')).every(b => b.disabled)) && (await p.$$eval('#guess1 button[aria-pressed=true]', bs => bs.map(b => b.textContent))).join() === guess, tag + 'the guesses are closed and the one given is marked');
    const k1 = await p.$$eval('#key1 p', ps => ps.map(x => x.textContent));
    must(k1.length === 2 && k1[0] === bodyLine('the light capsule', L, 'standard', false) && k1[1] === bodyLine('the heavy capsule', H, 'standard', false), tag + 'the first chart\'s two lines of words: ' + k1.join(' | '));
    must(k1[0].includes(NUM.P_ORBIT_STD_60_H + ' km up') && k1[1].includes(NUM.P_ORBIT_STD_600_H + ' km up') && !/°C/.test(k1.join(' ')), tag + 'their heights are the write-up\'s, and no temperature is named under the first chart');
    const sum = await $t('p-same'); must(sum.includes('gives the two capsules ' + NUM.P_ORBIT_EVEN_60_G + ' g and ' + NUM.P_ORBIT_EVEN_600_G + ' g.'), tag + 'the sum under the first print: ' + sum.slice(-120));
    must(await p.evaluate(() => [['pic-same', 650], ['pic-above', 732]].every(([id, w]) => { const i = document.getElementById(id); return i.complete && i.naturalWidth === w && i.getBoundingClientRect().width <= document.body.clientWidth; })), tag + 'the two pieces of print are there and fit');
    // Chapman's figure with this page's points on it
    const f9 = await p.evaluate(async () => { const im = new Image(); const ok = await new Promise(r => { im.onload = () => r(im.naturalWidth); im.onerror = () => r(0); const e = document.querySelector('#fig9 image'); im.src = e ? e.getAttribute('href') : 'none.png'; });
      const q = id => { const e = document.getElementById(id); return e ? [+(e.getAttribute('cx') || e.getAttribute('data-x')), +(e.getAttribute('cy') || e.getAttribute('data-y')), e.getAttribute('data-g')] : null; };
      return { w: ok, sq: [0, 1, 2, 3, 4].map(k => q('f9-mine' + k)), light: q('f9-page60'), heavy: q('f9-page600'), box: document.getElementById('fig9').getBoundingClientRect().width, body: document.body.clientWidth }; });
    must(f9.w === 650 && f9.box <= f9.body, tag + 'Chapman\'s figure is there and fits');
    const sq = f9.sq; must(sq.every(x => x) && [0, 1, 2, 3, 4].every(k => sq[k][2] === NUM['C9_MINE1D' + k]) && [1, 2, 3, 4].every(k => Math.abs((sq[k][0] - sq[k - 1][0]) - (sq[4][0] - sq[0][0]) / 4) < 1) && [0, 1, 2, 3, 4].every(a => [0, 1, 2, 3, 4].every(b => +sq[a][2] <= +sq[b][2] || sq[a][1] < sq[b][1])), tag + 'five crosses on the figure, at even steps across, higher where the program\'s figure is higher, each with the write-up\'s figure');
    must(!!(f9.light && f9.heavy && sq.every(x => x)) && f9.light[2] === NUM.C9_PAGE60 && f9.heavy[2] === NUM.C9_PAGE600 && sq[2][0] < f9.light[0] && f9.light[0] < sq[3][0] && sq[3][0] < f9.heavy[0] && f9.heavy[0] < sq[4][0] && f9.light[1] > f9.heavy[1], tag + 'the two capsules stand on the figure between the right squares, the heavy one higher');
    const k9 = (await $t('key9')) || ''; must(k9.includes('(' + [0, 1, 2, 3].map(k => NUM['C9_OLD1D' + k]).join(', ') + ' and ' + NUM.C9_OLD1D4 + ' g)') && k9.includes('(' + [0, 1, 2, 3].map(k => NUM['C9_MINE1D' + k]).join(', ') + ' and ' + NUM.C9_MINE1D4 + ' g)') && k9.includes('as at the top of this page: ' + NUM.C9_PAGE60 + ' g') && k9.includes('started level: ' + NUM.C9_PAGE600 + ' g, ' + NUM.C9_PAGE_PCT + ' in 100 harder') && k9.includes('belongs to his own key') && k9.includes('at the far right a cross lies on his dot'), tag + 'the figure\'s key holds his machine\'s five figures and the program\'s: ' + k9.slice(0, 90));
    must(((await $t('p-fig')) || '').includes('are ' + NUM.C9_GAP_MAX + ' g apart at most (' + NUM.C9_OFF_MAX0 + ' in 100)') && ((await $t('p-fig')) || '').includes('His curve is a wave') && ((await $t('p-fig')) || '').includes('the lighter is braked ' + NUM.C9_LEFT_PCT + ' in 100 harder') && ((await $t('cap9')) || '').includes('(60 kg for every square metre is ' + NUM.C9_PAGE60_LB + '; 600 is ' + NUM.C9_PAGE600_LB + ')'), tag + 'what the page says of the figure holds the write-up\'s figures, and that the curve is a wave');
    must(((await $t('lab-b1')) || '').includes('the blue line') && ((await $t('lab-b2')) || '').includes('the orange line') && ((await $t('scale2')) || '').startsWith('Mind the scale across') && ((await $t('facesay')) || '').includes('its drag'), tag + 'the labels say which line is which; the scale\'s warning and what the number counts are there');
    must(await wide(), tag + 'no sideways scroll after the guess');
    const small = await p.evaluate(() => Array.from(document.querySelectorAll('button')).filter(b => b.offsetParent && b.getBoundingClientRect().height < 44).length), shown = await p.evaluate(() => Array.from(document.querySelectorAll('button')).filter(b => b.offsetParent).length); must(shown === 21 && small === 0, tag + 'all 21 buttons are in sight and 44 px high or more: ' + shown + ', ' + small + ' too small');
    // ---- a chart's geometry, held against the falls
    const geom = async (id, a, b, air, tie) => { const G = await p.evaluate(i => { const s = document.getElementById(i), q = k => { const e = document.getElementById(i + k); return e ? { cx: +e.getAttribute('cx'), cy: +e.getAttribute('cy'), x: +e.getAttribute('x'), y: +e.getAttribute('y'), t: e.textContent, bb: e.getBBox ? (b => [b.x, b.y, b.width, b.height])(e.getBBox()) : null, d: e.getAttribute('d') } : null; };
        return { g: window.ENTRYPAGE.geom, dot: [q('-dot0'), q('-dot1')], warm: [q('-warm0'), q('-warm1')], lead: [0, 1].map(k => { const e = document.getElementById(i + '-lead' + k); return e ? { x2: +e.getAttribute('x2') } : { x2: NaN }; }), val: [q('-val0'), q('-val1')], line: [q('-line0'), q('-line1')], temp: q('-temp') }; }, id);
      const g = G.g, gmax = Math.max(a.g, b.g), step = gmax <= 12 ? 2 : gmax <= 30 ? 5 : gmax <= 60 ? 10 : 20, gx = Math.ceil(gmax * 1.32 / step) * step, X = x => g.L + (g.M - g.L) * x / gx, Y = h => g.Bm - (g.Bm - g.T) * h / g.TOP, XT = c => g.TL + (g.TR - g.TL) * (c + 90) / 110; let ok = true, why = '';
      [a, b].forEach((f, k) => { const Tc = (air === 'even' ? TEVEN : f.T) - 273.15;
        // the height of a worst moment is that of a step (steps of 50 m at most): a tenth of a pixel is 55 m
        if (Math.abs(G.dot[k].cx - X(f.g)) > 0.02 || Math.abs(G.dot[k].cy - Y(f.h)) > 0.12) { ok = false; why += ' dot' + k; }
        // only on the steep path does a dotted line run on to the thermometer, with a mark on it
        if (tie ? (!G.warm[k] || Math.abs(G.warm[k].cx - XT(Tc)) > 0.12 || Math.abs(G.warm[k].cy - Y(f.h)) > 0.12 || Math.abs(G.lead[k].x2 - XT(Tc)) > 0.12) : (!!G.warm[k] || G.lead[k].x2 > G.val[k].bb[0] - 2 || G.lead[k].x2 < Math.min(G.val[k].bb[0] - 8, G.dot[k].cx + 6))) { ok = false; why += ' thermometer' + k; }
        if (G.val[k].t !== g2(f.g) + ' g') { ok = false; why += ' label' + k; }
        const bb = G.val[k].bb; if (bb[0] + bb[2] > g.M + 0.5 || bb[0] < g.L || bb[1] < 0 || Math.abs(bb[1] + bb[3] / 2 - Y(f.h)) > 2.5) { ok = false; why += ' label' + k + ' is not at the end of its dotted line'; }
        // no fall's line and no dot may come within a pixel of a figure
        for (let m = 0; m < 2; m++) { const pts = G.line[m].d.slice(1).split('L').map(s => s.split(' ').map(Number)); if (pts.some(q => q[0] > bb[0] - 1 && q[0] < bb[0] + bb[2] + 1 && q[1] > bb[1] - 1 && q[1] < bb[1] + bb[3] + 1)) { ok = false; why += ' line' + m + ' runs through label' + k; }
          if (G.dot[m].cx + 5.5 > bb[0] && Math.abs(G.dot[m].cy - (bb[1] + bb[3] / 2)) < bb[3] / 2 + 5.5) { ok = false; why += ' dot' + m + ' touches label' + k; } }
        const lb = G.line[k].bb; if (lb[0] < g.L - 1.5 || lb[0] + lb[2] > g.M + 1.5 || lb[1] < g.T - 1.5 || lb[1] + lb[3] > g.Bm + 1.5) { ok = false; why += ' line' + k + ' leaves its panel'; } });
      const p0 = G.val[0].bb, p1 = G.val[1].bb; if (!(a === b) && !(p0[0] + p0[2] <= p1[0] || p1[0] + p1[2] <= p0[0] || p0[1] + p0[3] <= p1[1] || p1[1] + p1[3] <= p0[1])) { ok = false; why += ' the two labels overlap'; }
      const pts = G.temp.d.slice(1).split('L').map(s => s.split(' ').map(Number)); if (air === 'even') { if (pts.length !== 101 || pts.some(q => Math.abs(q[0] - XT(TEVEN - 273.15)) > 0.06)) { ok = false; why += ' the even air\'s thermometer is not one upright line'; } }
      else if (pts.length !== 87 || Math.abs(pts[0][0] - XT(15)) > 0.06 || Math.abs(pts[86][1] - Y(86)) > 0.06 || Math.abs(pts[50][0] - XT(-2.5)) > 0.06 || Math.abs(pts[15][0] - XT(-56.5)) > 0.06) { ok = false; why += ' the thermometer is not the standard\'s (15 at the ground, −56.5 at 15 km, −2.5 at 50 km, drawn to 86 km)'; }
      return [ok, why]; };
    const c1 = await geom('chart1', L, H, 'standard', false); must(c1[0], tag + 'the first chart is drawn from the two falls:' + c1[1]);
    // ---- the live part opens on the steep fall of the same two capsules
    must((await p.evaluate(() => document.body.getAttribute('data-try'))) === 'steep 60 600 standard' && (await $t('say2')).includes('on a steep fall, the colder the air there, the harder the braking') && (await p.$$eval('#key2 p', ps => ps.map(x => x.textContent))).join(' ').includes('where the air is at ' + NUM.P_STEEP_STD_60_C + ' °C'), tag + 'the live part opens on the steep fall, where the temperature is named');
    // ---- every path and air, six pairs each: all thirty falls
    let seen = new Set(), okWords = 0, okGeom = 0, tried = 0;
    for (const pk of PATHS) for (const ak of AIRS) for (const [B1, B2] of PAIRS) {
      await p.click('#paths button[data-p="' + pk + '"]'); await p.click('#airs button[data-a="' + ak + '"]'); await p.click('#body1 button[data-b="' + B1 + '"]'); await p.click('#body2 button[data-b="' + B2 + '"]');
      const a = FALL[pk + ' ' + ak + ' ' + B1], b = FALL[pk + ' ' + ak + ' ' + B2]; seen.add(pk + ' ' + ak + ' ' + B1); seen.add(pk + ' ' + ak + ' ' + B2); tried++;
      const k2 = await p.$$eval('#key2 p', ps => ps.map(x => x.textContent)), say = await $t('say2'), want = [diff(B1, B2, a, b), sayTie(pk, ak), A.sayHeading(pk, B1, B2, A.pair(pk, B1, B2, ak)), end(B1, a), B1 === B2 ? '' : end(B2, b)].filter(x => x).join(' ');
      const state = await p.evaluate(() => document.body.getAttribute('data-try')), pressed = await p.$$eval('#paths button[aria-pressed=true], #body1 button[aria-pressed=true], #body2 button[aria-pressed=true], #airs button[aria-pressed=true]', bs => bs.map(x => x.getAttribute('data-p') || x.getAttribute('data-b') || x.getAttribute('data-a')).join(' '));
      if (k2.length === 2 && k2[0] === bodyLine('the body of ' + nm(B1), a, ak, pk === 'steep') && k2[1] === bodyLine('the body of ' + nm(B2), b, ak, pk === 'steep') && say === want && state === pk + ' ' + B1 + ' ' + B2 + ' ' + ak && pressed === pk + ' ' + B1 + ' ' + B2 + ' ' + ak) okWords++; else console.log('  words differ at ' + [pk, ak, B1, B2].join(' ') + ': ' + k2.join(' | ') + ' | ' + say + ' | wanted: ' + want + ' | state ' + state + ' | pressed ' + pressed);
      const c2 = await geom('chart2', a, b, ak, pk === 'steep'); if (c2[0]) okGeom++; else console.log('  drawing differs at ' + [pk, ak, B1, B2].join(' ') + ':' + c2[1]);
      if (!(await wide())) { okWords = -99; console.log('  sideways scroll at ' + [pk, ak, B1, B2].join(' ')); } }
    must(seen.size === 30 && tried === 36, tag + 'all thirty falls were shown, in 36 pairs');
    must(okWords === 36, tag + 'the words under the second chart are the Python program\'s figures in all 36 pairs: ' + okWords);
    must(okGeom === 36, tag + 'the second chart is drawn from the falls in all 36 pairs: ' + okGeom);
    const aria = await p.evaluate(() => document.getElementById('chart2').getAttribute('aria-label')); must((aria || '').startsWith('Falling from the Moon (11 km a second, 6.5 degrees below the horizontal), in air that thins evenly, the body of 200: '), tag + 'the chart carries its sentence for a reader that cannot see it: ' + String(aria).slice(0, 60));
    // ---- the three noted falls
    for (let i = 0; i < 3; i++) { await p.click('#see button[data-see="' + i + '"]'); const s = A.SEE[i]; must((await p.evaluate(() => document.body.getAttribute('data-try'))) === s[0] + ' ' + s[1] + ' ' + s[2] + ' ' + s[3], tag + 'noted fall ' + (i + 1) + ' sets the path, the bodies and the air');
      const box = await p.evaluate(() => { const q = document.getElementById('room2').getBoundingClientRect(); return [q.top, q.bottom, window.innerHeight]; }); must(box[0] >= 0 && box[1] <= box[2] && Math.abs((box[0] + box[1]) / 2 - box[2] / 2) < 40, tag + 'after noted fall ' + (i + 1) + ' the chart stands in the middle of the screen: ' + box.map(x => x.toFixed(0)).join(' ')); }
    const moon = await $t('say2'); await p.click('#see button[data-see="0"]'); must((await $t('say2')) === 'The lighter one is braked ' + NUM.P_MOON_HARDER + ' in 100 harder. At its worst moment the first is heading ' + NUM.MA_MOON_60 + ' degrees below the horizontal and the second ' + NUM.MA_MOON_600 + '; both began at 6.5. Each path is at its flattest a few seconds before that moment; the height changes least about then, which I take to be why the humps are pointed.', tag + 'from the Moon the lighter one, and where each is heading, by the write-up\'s figures: ' + (await $t('say2')));
    must((await $t('airsay')).startsWith('The standard atmosphere of 1976'), tag + 'the real air is named');
    await p.click('#see button[data-see="1"]'); must((await $t('say2')) === 'They are braked equally hard, to within 1 in 200.' && (await $t('airsay')).includes('here ' + NUM.T_EVEN_C + ' °C.'), tag + 'from orbit in even air: equally hard, and the even air\'s temperature is said');
    // ---- a finger on a chart
    for (const [id, out, names, falls, air] of [['chart1', 'read1', ['the light capsule', 'the heavy capsule'], ['orbit', 60, 600], 'standard'], ['chart2', 'read2', ['the body of 60', 'the body of 600'], ['orbit', 60, 600], 'even']]) {
      must((await $t(out)) === 'Touch the chart to read both off at one height.', tag + id + ' asks for a finger');
      const r = A.pair(falls[0], falls[1], falls[2], air);
      for (const frac of [0.25, 0.62, 0.93]) { const q = await p.evaluate(i => { const e = document.getElementById(i); e.scrollIntoView({ block: 'center' }); const b = e.getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; }, id);
        const y = q[1] + q[3] * frac; if (phone) await p.touchscreen.tap(q[0] + q[2] * 0.5, y); else await p.mouse.move(q[0] + q[2] * 0.5, y);
        const g = await p.evaluate(() => window.ENTRYPAGE.geom), yv = q[3] * frac * 236 / q[3], h = Math.round(Math.min(g.TOP, Math.max(0, (g.Bm - yv) * g.TOP / (g.Bm - g.T))));
        const got = await $t(out), hair = await p.evaluate(i => +document.getElementById(i + '-hair').getAttribute('y1'), id);
        must(got === A.sayAt(h, names, r, air) && Math.abs(hair - (g.Bm - (g.Bm - g.T) * h / g.TOP)) < 0.01, tag + id + ' read at ' + h + ' km: ' + got); } }
    await p.click('#airs button[data-a="standard"]'); must((await $t('read2')) === 'Touch the chart to read both off at one height.', tag + 'a new fall clears the old reading');
    // ---- the folds
    const folds = await p.$$eval('details', ds => ds.map(d => d.id)); must(JSON.stringify(folds) === JSON.stringify(WORDS.folds), tag + 'the folds, in order: ' + folds.join(' '));
    for (const fid of WORDS.folds) { await p.click('#' + fid + ' summary'); const t = await $t(fid); must(t.includes(WORDS.first[fid]), tag + fid + ' opens with its words');
      must(await p.evaluate(i => Array.from(document.querySelectorAll('#' + i + ' .tw')).every(w => w.scrollWidth <= w.clientWidth + 1), fid), tag + fid + ': its tables fit'); must(await wide(), tag + fid + ': no sideways scroll'); }
    const all = await p.evaluate(() => document.body.innerText); must(!/@@|TO-COME|TO BE WRITTEN|undefined|NaN/.test(all), tag + 'no mark of an unwritten part, no "undefined", no "NaN" in the page\'s words');
    const rule = await $t('f-rule'); must(rule.includes('all ' + NUM.S1_BODIES + ' within ' + NUM.S1_FAR + ' in 100 of the rule') && rule.includes(NUM.S1_SOFT_G + ' g') && rule.includes(NUM.S1_HARD_G + ' g') && rule.includes(NUM.S1_TIMES + ' times'), tag + 'the rule\'s fold holds sheet 1\'s figures');
    const fl = await p.$$eval('#f-flights tr', rs => rs.filter(r => r.offsetParent).map(r => Array.from(r.children).map(c => c.textContent).join(' | '))), want6 = NJ.T.FLIGHTS_PAGE.split('\n').map(r => r.replace(/^\| | \|$/g, ''));
    must(fl.length === 7 && want6.length === 6 && want6.every((r, i) => fl[i + 1] === r), tag + 'the flights\' table is the write-up\'s, six rows in sight: ' + fl.slice(1).join(' ; '));
    const t9 = await p.$$eval('#f-print tr', rs => rs.filter(r => r.offsetParent).map(r => Array.from(r.children).map(c => c.textContent).join(' | '))), want9 = NJ.T.FIG9.split('\n').map(r => r.replace(/^\| | \|$/g, '')); must(t9.length === 6 && want9.every((r, i) => t9[i + 1] === r), tag + 'the table of his machine\'s points and the program\'s is the write-up\'s: ' + t9.slice(1).join(' ; '));
    must((await p.evaluate(() => document.querySelector('#whole a').getAttribute('href'))) === 'README.md' && (await $t('foot')).includes('An AI wrote this and no person has reviewed it.'), tag + 'the foot says who wrote this and links the write-up');
    if (scheme === 'dark') must((await p.evaluate(() => getComputedStyle(document.body).backgroundColor)) === 'rgb(26, 26, 25)', tag + 'a dark ground in the dark');
    if (!phone) must((await p.evaluate(() => document.body.getBoundingClientRect().width)) <= 700, tag + 'the column stays narrow at a desk');
    must(errs.length === 0 && lost.length === 0, tag + 'no error, no lost file: ' + errs.concat(lost).join(' | '));
    await ctx.close(); }
  await br.close(); console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})();
