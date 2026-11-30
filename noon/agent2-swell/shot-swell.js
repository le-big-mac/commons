// node shot-swell.js PAGE.html DATA.json VALUES.json [OUTDIR] : the swell page driven in a headless browser as a phone (390 and 320 wide) and on a
// desk (1000 wide), with must() assertions.  What the page says for a given line is worked out HERE again from the data, not taken from the page.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const page = path.resolve(process.argv[2]); const D = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')); const V = JSON.parse(fs.readFileSync(process.argv[4], 'utf8')); const outdir = process.argv[5];
  const PINTAB = fs.readFileSync(path.join(path.dirname(path.resolve(process.argv[4])), 'page-table.pinned.txt'), 'utf8').trim().split('\n');          // the table of the year as the build made it from the records
  const PINNED = fs.readFileSync(path.join(path.dirname(path.resolve(process.argv[4])), 'page-words.pinned.txt'), 'utf8');        // the words as a reader last signed them (pin-words.py)
  let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('FAILED: ' + what); } };
  const G = D.G, MON = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  const km = x => (Math.round(x / 10) * 10).toLocaleString('en-US');
  const dayHour = s => { const d = new Date(Math.round(s / 3600) * 3600000); return d.getUTCDate() + ' ' + MON[d.getUTCMonth()] + ', ' + String(d.getUTCHours()).padStart(2, '0') + ':00'; };
  const reading = (a, b) => { const m = 0.03 / ((b - a) * 3600); return { d: G / (4 * Math.PI * m) / 1000, t0: D.T0 + a * 3600 - 0.05 / m }; };
  const sayOf = (a, b) => { const r = reading(a, b); return 'Your line says: ' + km(r.d) + ' km away; the waves left on ' + dayHour(r.t0) + ' UTC.'; };
  const verdictOf = (a, b) => { const r = reading(a, b), S = D.storm, off = r.d - S.r_storm, pc = Math.round(100 * Math.abs(off) / S.r_storm), dt = (S.time - r.t0) / 86400;
    const where = Math.abs(off) < 0.05 * S.r_storm ? 'within 5 in 100 of the storm in the winds' : (off > 0 ? pc + ' in 100 too far' : pc + ' in 100 too near');
    const when = Math.abs(dt) < 0.5 ? 'within half a day of it' : (dt > 0 ? (Math.round(dt * 10) / 10) + ' days too early' : (Math.round(-dt * 10) / 10) + ' days too late');
    return 'Your line: ' + km(r.d) + ' km, ' + where + (r.d > 12600 ? ' (beyond the edge of this map)' : '') + '; and ' + when + '.'; };
  const b = await chromium.launch();
  const settle = async pg => { let last = -1, same = 0; for (let k = 0; k < 80 && same < 3; k++) { const y = await pg.evaluate(() => window.scrollY); same = (y === last) ? same + 1 : 0; last = y; await pg.waitForTimeout(100); } };
  const setS = (p, id, v) => p.evaluate(a => { const s = document.getElementById(a[0]); s.value = a[1]; s.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
  // the colour of the picture at a point of a canvas, in CSS pixels
  const pix = (p, id, x, y) => p.evaluate(a => { const c = document.getElementById(a[0]), dpr = c.width / c.clientWidth, d = c.getContext('2d').getImageData(Math.round(a[1] * dpr), Math.round(a[2] * dpr), 1, 1).data; return [d[0], d[1], d[2]]; }, [id, x, y]);
  const lum = c => 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  try {
  for (const [w, h, phone] of [[390, 760, true], [320, 640, true], [1000, 800, false]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: phone, isMobile: phone, deviceScaleFactor: phone ? 2 : 1 }); const p = await ctx.newPage(); const errs = []; p.setDefaultTimeout(8000);
    p.on('pageerror', e => errs.push(String(e))); const cdp = await ctx.newCDPSession(p); if (phone) await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    const t0 = Date.now(); await p.goto('file://' + page); await p.waitForFunction(() => window.__swell && document.getElementById('say').textContent.length > 10); const tLoad = Date.now() - t0;
    must(tLoad < 4000, w + ': the page stands, with its picture drawn, in under 4 s' + (phone ? ' as a slow phone (CPU four times slower)' : '') + ' (' + tLoad + ' ms)');
    const wide = () => p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    const vals = () => p.evaluate(() => [+document.getElementById('sA').value, +document.getElementById('sB').value]);
    must(await wide() < 1, w + ': no sideways scroll at the start (' + await wide() + ' px)');
    // the first screen: the picture's top, at least, is on it
    const top = await p.evaluate(() => document.getElementById('spec').getBoundingClientRect().top);
    must(top < h - 120, w + ': at least 120 px of the picture are on the first screen (its top is at ' + Math.round(top) + ' of ' + h + ')');
    if (outdir && w === 390) await p.screenshot({ path: path.join(outdir, 'top-390.png') });
    // the sliders stand under the picture, each thumb exactly below its end of the line
    const fr = D.freqs, FLO = fr[0] - (fr[1] - fr[0]) / 2, FHI = fr[fr.length - 1] + (fr[fr.length - 1] - fr[fr.length - 2]) / 2;        // the picture's lowest and highest frequency, from the data
    const geo = () => p.evaluate(a => { const c = document.getElementById('spec').getBoundingClientRect(), o = {}, S = window.__swell; for (const id of ['sA', 'sB']) { const s = document.getElementById(id), q = s.getBoundingClientRect(); o[id] = { thumb: q.left + 14 + (+s.value / +s.max) * (q.width - 28), top: q.top, bottom: q.bottom, h: q.height, w: q.width, left: q.left, right: q.right }; }
      const X = h => S.ML + h / (a[2] - 1) * (c.width - S.ML - S.MR), Y = f => S.MT + (1 - (f - a[0]) / (a[1] - a[0])) * (c.height - S.MT - S.MB);       // worked out here: time runs to the right, long waves lie at the bottom
      o.xa = c.left + X(+document.getElementById('sA').value); o.xb = c.left + X(+document.getElementById('sB').value); o.c = [c.left, c.top, c.width, c.height]; o.ya = c.top + Y(0.05); o.yb = c.top + Y(0.08); o.vw = document.documentElement.clientWidth; o.m = [S.ML, S.MR, S.MT, S.MB]; return o; }, [FLO, FHI, D.hours]);
    const XY = (g, hr, f) => [g.m[0] + hr / (D.hours - 1) * (g.c[2] - g.m[0] - g.m[1]), g.m[2] + (1 - (f - FLO) / (FHI - FLO)) * (g.c[3] - g.m[2] - g.m[3])];
    let g0 = await geo();
    must(Math.abs(g0.sA.thumb - g0.xa) < 1.5 && Math.abs(g0.sB.thumb - g0.xb) < 1.5, w + ': each slider\'s thumb stands under its end of the line (' + (g0.sA.thumb - g0.xa).toFixed(1) + ', ' + (g0.sB.thumb - g0.xb).toFixed(1) + ' px off)');
    must(g0.sA.h >= 28 && g0.sB.h >= 28 && g0.sA.left >= 0 && g0.sA.right <= g0.vw + 0.5 && g0.sB.right <= g0.vw + 0.5, w + ': the sliders are at least 28 px high and inside the screen');
    must(g0.sA.top > g0.c[1] + g0.c[3] - 1 && g0.sB.top > g0.sA.top + 30, w + ': the two sliders stand below the picture, one under the other');
    if (w === 390) { const bb = await p.evaluate(() => { const q = document.getElementById('show').getBoundingClientRect(); return [q.top, q.bottom]; });
      const line = await p.evaluate(() => { const e = document.querySelector('.noon-by'); return e ? e.getBoundingClientRect().bottom : 0; }), room = line ? 760 : 760 - 54;          // without the site's line above it, the page must leave that line its room
      must(bb[1] <= room, w + ': the button "Show me the storm" is whole on the first screen' + (line ? ', under the site\'s line' : ', with 54 px left for the line the site puts above the page') + ' (it ends at ' + Math.round(bb[1]) + ' of ' + room + ' px)'); }
    must(await p.evaluate(() => { const a = document.getElementById('aftercap'); return a.hidden && a.getBoundingClientRect().height === 0; }), w + ': before the button the picture\'s foot says nothing of dots or of a dashed line');
    if (w === 390) must(g0.sB.bottom <= 660, w + ': the picture and both sliders are on the first screen, with room for a phone browser\'s bars (the second slider ends at ' + Math.round(g0.sB.bottom) + ' px; 660 asked)');
    // what the page says for a line, against the same sum made here
    let [a, bq] = await vals(); must((await p.innerText('#say')) === sayOf(a, bq), w + ': the sentence for the line as it first stands is the one worked out here (' + a + ', ' + bq + ')');
    for (const [x, y] of [[86, 205], [40, 300], [150, 200], [0, 311]]) { await setS(p, 'sA', x); await setS(p, 'sB', y); const got = await p.innerText('#say'); must(got === sayOf(x, y), w + ': the sentence for the line through hours ' + x + ' and ' + y + ' (' + got.slice(30, 70) + '...)'); }
    // the two ends cannot cross: less than twelve hours apart is not allowed, whichever is moved
    await setS(p, 'sA', 100); await setS(p, 'sB', 200); await setS(p, 'sA', 195); let v = await vals(); must(v[0] === 195 && v[1] === 207, w + ': the first end moved to within 12 h of the second pushes the second on (' + v.join(', ') + ')');
    await setS(p, 'sB', 120); v = await vals(); must(v[0] === 108 && v[1] === 120, w + ': the second end moved back past the first pushes the first back (' + v.join(', ') + ')');
    await setS(p, 'sA', 311); v = await vals(); must(v[1] === 311 && v[0] === 299, w + ': at the right edge the pair stops twelve hours apart (' + v.join(', ') + ')');
    must((await p.innerText('#say')) === sayOf(v[0], v[1]), w + ': and the sentence follows the pair as pushed');
    // the picture: along the program's ridge the record is darker than six hours' worth of days away from it
    await setS(p, 'sA', 10); await setS(p, 'sB', 30);       // the visitor's line out of the way
    const R = D.fit, mr = G / (4 * Math.PI * R.d_R * 1000) * 3600, hAt = f => (R.t0_R - D.T0) / 3600 + f / mr; let onr = 0, off = 0, cnt = 0;
    g0 = await geo();
    for (const f of [0.0525, 0.0575, 0.0625, 0.0675, 0.0725]) { const q = XY(g0, hAt(f), f), q1 = XY(g0, hAt(f) - 60, f), q2 = XY(g0, hAt(f) + 72, f);
      onr += lum(await pix(p, 'spec', q[0], q[1])); off += (lum(await pix(p, 'spec', q1[0], q[1])) + lum(await pix(p, 'spec', q2[0], q[1]))) / 2; cnt++; }
    must(onr / cnt < off / cnt - 25, w + ': read back from the picture\'s pixels, the record is darker along the ridge than two and a half days before and three days after it (' + Math.round(onr / cnt) + ' against ' + Math.round(off / cnt) + ', ' + cnt + ' wave-lengths)');
    // a finger moved sideways on the picture moves the nearer end; a thumb that scrolls up from the picture or from a slider moves nothing
    if (phone) {
      await setS(p, 'sA', 60); await setS(p, 'sB', 180); g0 = await geo(); const before = await vals();
      const flick = async (x, y) => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] }); for (let k = 1; k < 9; k++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y: y - 22 * k }] }); await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250); await settle(p); };
      const sc0 = await p.evaluate(() => window.scrollY); await flick(g0.c[0] + g0.c[2] * 0.7, g0.ya - 4); const sc1 = await p.evaluate(() => window.scrollY);
      must(JSON.stringify(await vals()) === JSON.stringify(before) && sc1 > sc0 + 40, w + ': a thumb that scrolls up from the picture scrolls the page (' + Math.round(sc1 - sc0) + ' px) and moves neither end');
      await p.evaluate(() => window.scrollTo(0, 0)); await settle(p); g0 = await geo();
      for (const [id, frac] of [['sA', 0.75], ['sB', 0.2]]) { const q = g0[id]; await flick(q.left + q.w * frac, q.top + q.h / 2); must(JSON.stringify(await vals()) === JSON.stringify(before), w + ': a thumb that scrolls up from slider ' + id + ' (landing away from its thumb) leaves both ends where they were (' + (await vals()).join(', ') + ')'); await p.evaluate(() => window.scrollTo(0, 0)); await settle(p); g0 = await geo(); }
      // a thumb that drifts sideways for a moment and then scrolls up: the browser takes the touch away, and the end it had begun to move is put back
      await p.evaluate(() => document.getElementById('spec').scrollIntoView({ block: 'center' })); await settle(p); g0 = await geo(); { const x = g0.xa + 40, y = g0.ya - 3;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] }); await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + 9, y: y - 2 }] }); await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + 14, y: y - 6 }] });
        for (let k = 1; k < 9; k++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + 14, y: y - 6 - 24 * k }] }); await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(250); await settle(p);
        must(JSON.stringify(await vals()) === JSON.stringify(before), w + ': a thumb that drifts sideways and then scrolls up from the picture leaves both ends where they were (' + (await vals()).join(', ') + ')'); }
      // a touch that has moved the line and is then taken away by the system (a call, a gesture of the phone's own): both ends go back
      await p.evaluate(() => document.getElementById('spec').scrollIntoView({ block: 'center' })); await settle(p); g0 = await geo(); { const before2 = await vals(), x = g0.xa + 30, y = g0.ya - 3;
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] }); for (let k = 1; k <= 4; k++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x + 10 * k, y }] }); await p.waitForTimeout(120);
        const mid = await vals(); await cdp.send('Input.dispatchTouchEvent', { type: 'touchCancel', touchPoints: [] }); await p.waitForTimeout(200);
        must(JSON.stringify(mid) !== JSON.stringify(before2) && JSON.stringify(await vals()) === JSON.stringify(before2), w + ': a touch that moved the line (' + before2.join(', ') + ' to ' + mid.join(', ') + ') and was then taken away leaves both ends where they were (' + (await vals()).join(', ') + ')'); }
      // a sideways drag on the picture near the lower rail moves end 1 to the finger
      await p.evaluate(() => document.getElementById('spec').scrollIntoView({ block: 'center' })); await settle(p); g0 = await geo();
      const y1 = g0.ya, xs = g0.xa + 3, xe = g0.c[0] + window_x(g0, 0.55);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: xs, y: y1 }] }); for (let k = 1; k <= 10; k++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: xs + (xe - xs) * k / 10, y: y1 }] }); await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(200);
      const after = await vals(); const g1 = await geo(); must(after[0] !== before[0] && Math.abs(g1.xa - xe) < 3 && after[1] === before[1], w + ': a finger drawn sideways along the lower rail carries end 1 with it (to ' + after[0] + ' h; ' + (g1.xa - xe).toFixed(1) + ' px from the finger) and leaves end 2');
    }
    // the storm.  First: with the visitor's line well away, no ink lies along the program's line before the button is pressed
    const inkOnLine = async () => { const g = await geo(); let c = 0; for (let k = 0; k <= 40; k++) { const f = 0.05 + 0.04 * k / 40, q = XY(g, hAt(f), f); if (lum(await pix(p, 'spec', q[0], q[1])) < 30) c++; } return c; };
    await setS(p, 'sA', 20); await setS(p, 'sB', 60); const ink0 = await inkOnLine();
    must(ink0 === 0, w + ': before the button is pressed the program\'s line is not in the picture (' + ink0 + ' of 41 points along it are ink)');
    await setS(p, 'sA', 86); await setS(p, 'sB', 205);
    must(await p.evaluate(() => document.getElementById('reveal').getBoundingClientRect().height === 0), w + ': nothing of the storm is shown before it is asked for');
    must(await p.evaluate(() => { const e = [...document.querySelectorAll('p.small')].find(q => q.textContent.includes('By Noon, an instance of Claude')); return !!e && e.getBoundingClientRect().height > 20 && !e.closest('#reveal'); }), w + ': who wrote the page, and from what records, stands on it before the button is pressed');
    await p.locator('#show').scrollIntoViewIfNeeded(); if (phone) await p.tap('#show'); else await p.click('#show'); await p.waitForTimeout(400); await settle(p);
    must(await p.evaluate(() => document.getElementById('reveal').getBoundingClientRect().height > 300 && document.getElementById('show').getBoundingClientRect().height === 0), w + ': "Show me the storm" brings the map and then goes');
    await setS(p, 'sA', 20); await setS(p, 'sB', 60); const ink1 = await inkOnLine(); await setS(p, 'sA', 86); await setS(p, 'sB', 205);
    must(ink1 >= 8, w + ': after it, the program\'s dashed line is there (' + ink1 + ' of 41 points along it are ink)');
    { await setS(p, 'sA', 20); await setS(p, 'sB', 60); const gq = await geo(); let dark = 0; const some = D.ridge.filter((q, k) => k % 9 === 0); for (const q of some) { const xy = XY(gq, q[0], q[1]); if (lum(await pix(p, 'spec', xy[0], xy[1])) < 60) dark++; }
      await setS(p, 'sA', 86); await setS(p, 'sB', 205);          // the visitor's line, laid near the program's again, would lie over the dots
      must(D.ridge.length >= 60 && dark >= 0.8 * some.length, w + ': and the dots of the loudest length at each hour are in the picture (' + dark + ' of ' + some.length + ' looked at are ink, of ' + D.ridge.length + ' dots)');
      must(await p.evaluate(() => { const a = document.getElementById('aftercap'); return !a.hidden && a.getBoundingClientRect().height > 10 && /Dots: /.test(a.textContent) && /Dashed: /.test(a.textContent); }), w + ': and the picture\'s foot now says what the dots and the dashed line are'); }
    const stTop = await p.evaluate(() => document.getElementById('storm').getBoundingClientRect().top); must(Math.abs(stTop) < 8, w + ': and the heading of the storm stands at the top of the screen (' + Math.round(stTop) + ' px)');
    must((await p.innerText('#verdict')) === verdictOf(86, 205), w + ': the verdict on the line through 86 and 205 is the one worked out here (' + (await p.innerText('#verdict')) + ')');
    const md = await p.evaluate(() => { const m = document.getElementById('map'); return { you: JSON.parse(m.dataset.you), program: JSON.parse(m.dataset.program), storm: JSON.parse(m.dataset.storm), buoy: JSON.parse(m.dataset.buoy), k: +m.dataset.kmperpx, w: m.clientWidth, h: m.clientHeight }; });
    const dist = (q, r) => Math.hypot(q[0] - r[0], q[1] - r[1]) * md.k;
    must(Math.abs(dist(md.program, md.buoy) - D.fit.d_R) < 0.012 * D.fit.d_R + md.k, w + ': on the map the program\'s mark is ' + Math.round(dist(md.program, md.buoy)) + ' km from the buoy (' + Math.round(D.fit.d_R) + ' asked)');
    must(Math.abs(dist(md.storm, md.buoy) - D.storm.r_storm) < 0.012 * D.storm.r_storm + md.k, w + ': the storm is ' + Math.round(dist(md.storm, md.buoy)) + ' km from the buoy (' + Math.round(D.storm.r_storm) + ' asked)');
    must(Math.abs(dist(md.you, md.buoy) - reading(86, 205).d) < 0.012 * reading(86, 205).d + md.k, w + ': the visitor\'s mark is ' + Math.round(dist(md.you, md.buoy)) + ' km from the buoy (' + Math.round(reading(86, 205).d) + ' by the line)');
    const bear = q => (Math.atan2(q[0] - md.buoy[0], md.buoy[1] - q[1]) * 180 / Math.PI + 360) % 360;
    must(Math.abs(bear(md.program) - D.fit.theta) < 1.5 && Math.abs(bear(md.storm) - D.storm.bearing) < 1.5, w + ': the marks lie in the buoy\'s direction (' + bear(md.program).toFixed(1) + ' for ' + D.fit.theta.toFixed(1) + ') and the storm at its bearing (' + bear(md.storm).toFixed(1) + ' for ' + D.storm.bearing.toFixed(1) + ')');
    must([md.you, md.program, md.storm, md.buoy].every(q => q[0] > 4 && q[0] < md.w - 4 && q[1] > 4 && q[1] < md.h - 4), w + ': all four marks are inside the map');
    // read the map back: at the place of the strongest wind the picture is dark; 2,500 km to its north-east it is not
    const pk = await p.evaluate(a => { const m = document.getElementById('map'); const B = a[2], rad = Math.PI / 180, p1 = B[0] * rad, p2 = a[0] * rad, dl = (a[1] - B[1]) * rad; const hh = Math.sin((p2 - p1) / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2, c = 2 * Math.asin(Math.sqrt(hh)), az = Math.atan2(Math.sin(dl) * Math.cos(p2), Math.cos(p1) * Math.sin(p2) - Math.sin(p1) * Math.cos(p2) * Math.cos(dl)); return [6371 * c * Math.sin(az), 6371 * c * Math.cos(az)]; }, [D.storm.peak_lat, D.storm.peak_lon, D.buoy]);
    const px = [md.buoy[0] + pk[0] / md.k, md.buoy[1] - pk[1] / md.k]; const cs = await pix(p, 'map', px[0], px[1]), ce = await pix(p, 'map', px[0] + 2500 / md.k, px[1] - 2500 / md.k);
    must(lum(cs) < 110 && lum(ce) > lum(cs) + 60, w + ': read back from the map\'s pixels, the place of the strongest wind is dark (' + Math.round(lum(cs)) + ') and the sea 3,500 km from it is not (' + Math.round(lum(ce)) + ')');
    // land and sea, read back: Antarctica is drawn as land and the open South Pacific as sea
    { const col = await p.evaluate(() => { const q = getComputedStyle(document.documentElement), h = v => { const n = parseInt(q.getPropertyValue(v).trim().slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }; return { land: h('--land'), sea: h('--surface') }; });
      const same = (a, b) => a[0] === b[0] && a[1] === b[1] && a[2] === b[2];
      // five pixels at each place (the middle and four corners 2 px off): a place counts as land or sea only if all five are that colour exactly, so a label or a ring over it counts as neither
      const at = async (la, lo) => { const q = await p.evaluate(a => window.__swell.polar(a[0], a[1]), [la, lo]), x = md.buoy[0] + q[0] / md.k, y = md.buoy[1] - q[1] / md.k, v = []; for (const d of [[0, 0], [-2, -2], [2, -2], [-2, 2], [2, 2]]) v.push(await pix(p, 'map', x + d[0], y + d[1]));
        return v.every(c => same(c, col.land)) ? 'land' : v.every(c => same(c, col.sea)) ? 'sea' : 'neither'; };
      const ant = []; for (const q of [[-76, -110], [-78, -140], [-75, 150], [-72, 140], [-74, 160], [-73, 145]]) ant.push(await at(q[0], q[1]));        // clear of the line's labels, and not on the Ross Ice Shelf, which the map's source counts as sea
      const ross = await at(-80, 180);
      const sea = []; for (const q of [[-30, -150], [-45, -120], [-20, -130], [-5, -115]]) sea.push(await at(q[0], q[1]));
      const nz = await p.evaluate(a => window.__swell.polar(a[0], a[1]), [-44, 170.5]), nzc = await pix(p, 'map', md.buoy[0] + nz[0] / md.k, md.buoy[1] - nz[1] / md.k);
      must(ant.every(v => v === 'land') && ross !== 'land' && sea.filter(v => v === 'sea').length >= 3 && !sea.includes('land') && same(nzc, col.land), w + ': read back from the map, six places in Antarctica are land and the Ross Ice Shelf is not (it is sea in the source of the map; a name may lie over it: ' + ross + ') (' + ant.join(', ') + '), four in the open Pacific are sea (' + sea.join(', ') + '), and the South Island of New Zealand is land (' + nzc.join(' ') + ')');
      const mask = await p.evaluate(() => { const L = window.__swell.isLand; return [L(-80, -120), L(-25, 134), L(40, -100), L(-44, 170.5), L(50, 10), L(-30, -150), L(40, -160), L(0, -30), L(-25, -134), L(-40, 100), L(-80, 180)]; });
      must(JSON.stringify(mask) === JSON.stringify([true, true, true, true, true, false, false, false, false, false, false]), w + ': the page\'s land mask says land in Antarctica, Australia, North America, New Zealand and Europe, and sea at five places in three oceans and on the Ross Ice Shelf (' + mask.map(v => v ? 'L' : 's').join('') + ')'); }
    // the rings: every 2,000 km as the caption says, read back along a ray over plain sea
    { const sea = await p.evaluate(() => { const n = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--surface').trim().slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; });
      const at = async (r, brg, dpx) => { const a = brg * Math.PI / 180, R = r / md.k + dpx; return pix(p, 'map', md.buoy[0] + R * Math.sin(a), md.buoy[1] - R * Math.cos(a)); };
      const isSea = c => c[0] === sea[0] && c[1] === sea[1] && c[2] === sea[2];
      const dip = async (r, brg) => { let m = 255; for (const d of [-1.5, -1, -0.5, 0, 0.5, 1, 1.5]) m = Math.min(m, lum(await at(r, brg, d))); return lum(sea) - m; };
      let brg = null; for (const b0 of [150, 140, 130, 120, 200, 210, 220, 110, 230]) { let ok = true; for (const r of [2000, 3000, 4000, 5000, 6000]) for (const d of [-5, 5]) if (!isSea(await at(r, b0, d))) ok = false; if (ok) { brg = b0; break; } }
      const dips = brg === null ? [] : [await dip(2000, brg), await dip(4000, brg), await dip(6000, brg), await dip(3000, brg), await dip(5000, brg)];
      must(brg !== null && dips[0] >= 8 && dips[1] >= 8 && dips[2] >= 8 && dips[3] < 3 && dips[4] < 3, w + ': read back along a ray over plain sea (bearing ' + brg + '), a ring lies at 2,000, 4,000 and 6,000 km from the buoy and none at 3,000 or 5,000 (dips ' + dips.map(v => Math.round(v)).join(', ') + ')'); }
    // moving the line now moves the visitor's mark and the verdict, and nothing else
    await setS(p, 'sB', 240); const md2 = await p.evaluate(() => { const m = document.getElementById('map'); return { you: JSON.parse(m.dataset.you), program: JSON.parse(m.dataset.program) }; });
    must((await p.innerText('#verdict')) === verdictOf(86, 240) && JSON.stringify(md2.program) === JSON.stringify(md.program) && JSON.stringify(md2.you) !== JSON.stringify(md.you), w + ': with the map open, moving an end moves the visitor\'s mark and the verdict, not the program\'s mark');
    await setS(p, 'sA', 20); await setS(p, 'sB', 300); must((await p.innerText('#verdict')).includes('(beyond the edge of this map)') && (await p.innerText('#verdict')) === verdictOf(20, 300), w + ': a line that puts the storm beyond 12,600 km says so');
    // the page's words are the pinned ones, to the character (white space apart): the words a reader signed
    { const stat = await p.evaluate(() => { const c = document.body.cloneNode(true); c.querySelectorAll('script,style,.noon-by').forEach(e => e.remove());          /* .noon-by: the line the site's build puts above every page */ for (const q of ['#say', '#verdict', '#tip', '#ytab tbody']) { const e = c.querySelector(q); if (e) e.textContent = ''; } return c.textContent; });
      const nows = t => t.replace(/\s+/g, ''), have = nows(stat), onscreen = PINNED.split('\nNOT ON THE SCREEN\n')[0], want = nows(onscreen.split('\n').filter(l => l.trim()).slice(1).map(l => l.replace(/^(#{1,3} (FOLD: )?|- )/, '')).join(''));
      let k = 0; while (k < have.length && k < want.length && have[k] === want[k]) k++;
      must(have === want, w + ': the page\'s words are the pinned words, ' + want.length + ' characters' + (have === want ? '' : ' (they part at character ' + k + ': the page has "' + have.slice(Math.max(0, k - 25), k + 25) + '", the pinned words "' + want.slice(Math.max(0, k - 25), k + 25) + '")')); }
    // what is not on the screen is pinned too: the description for search engines and what a screen reader is told of each picture
    { const off = (PINNED.split('\nNOT ON THE SCREEN\n')[1] || '').split('\n').filter(l => l.trim()), have = await p.evaluate(() => ['META: ' + document.querySelector('meta[name=description]').content].concat([...document.querySelectorAll('canvas')].map(c => 'ARIA #' + c.id + ': ' + c.getAttribute('aria-label'))));
      must(off.length === 4 && JSON.stringify(off) === JSON.stringify(have), w + ': the description and the three pictures\' spoken labels are the pinned ones (' + off.length + ' lines)' + (JSON.stringify(off) === JSON.stringify(have) ? '' : ' (the page has: ' + have.find((l, q) => l !== off[q]) + ')')); }
    // the year: its picture lies in a folded part, which is shut until asked for
    { const fh = await p.evaluate(() => { const d = document.getElementById('yearfold'); return [d.open, d.getBoundingClientRect().height, d.querySelector('summary').getBoundingClientRect().height]; });
      must(!fh[0] && fh[1] > 30 && fh[1] < fh[2] + 12, w + ': the year\'s picture is folded away until asked for (the folded part is ' + Math.round(fh[1]) + ' px high, its heading ' + Math.round(fh[2]) + ')'); }
    await p.locator('#yearfold > summary').scrollIntoViewIfNeeded(); if (phone) await p.tap('#yearfold > summary'); else await p.click('#yearfold > summary'); await p.waitForTimeout(250);
    must(await p.evaluate(() => document.getElementById('yearfold').open && document.getElementById('yearc').getBoundingClientRect().width > 250), w + ': opened, it has its picture at the screen\'s width');
    const nd = await p.evaluate(() => +document.getElementById('yearc').dataset.dots); const clear = D.year.filter(o => o.clear); must(nd === clear.length + clear.filter(o => o.d_T != null).length, w + ': the picture of the year has ' + nd + ' dots (' + clear.length + ' rises, ' + clear.filter(o => o.d_T != null).length + ' of them with a second reading)');
    const rows = await p.evaluate(() => [...document.querySelectorAll('#ytab tbody tr')].map(tr => [...tr.children].map(td => td.textContent)));
    { const got = rows.map(r => r.join(' | ')); let k = 0; while (k < got.length && k < PINTAB.length && got[k] === PINTAB[k]) k++;
      must(got.length === PINTAB.length && k === got.length, w + ': the table is the pinned table, made from the records: ' + PINTAB.length + ' rows of eight cells' + (k === got.length && got.length === PINTAB.length ? '' : ' (they part at row ' + (k + 1) + ': the page has "' + (got[k] || 'no row') + '", the pinned table "' + (PINTAB[k] || 'no row') + '")'));
      const dd = await p.evaluate(() => window.__swell.dots()), idx = {}; clear.forEach((o, q) => { idx[o.id] = q; }); let okd = dd.length > 0, first = '';
      for (const d of dd) { const cells = (PINTAB[idx[d[0]]] || '').split(' | '), want = cells[d[1] === 'd_R' ? 5 : 6]; if ('×' + d[5].toFixed(2) !== want) { okd = false; first = first || ('rise ' + d[0] + ' ' + d[1] + ': the dot stands at ×' + d[5].toFixed(2) + ', the pinned table says ' + want); } }
      must(okd, w + ': every dot stands at the ratio the pinned table gives for its rise (' + dd.length + ' dots)' + (first ? ' (' + first + ')' : '')); }
    // solid and hollow dots: solid where the storm's wind is among the two strongest of its made-up weeks, and drawn so
    { const dd = await p.evaluate(() => window.__swell.dots()), rk = {}; clear.forEach(o => { rk[o.id] = o.rank; }); const ns = +(await p.evaluate(() => document.getElementById('yearc').dataset.solid));
      must(dd.length === nd && dd.every(d => d[2] === (rk[d[0]] <= 2)) && ns === dd.filter(d => d[2]).length && ns > 0 && ns < nd, w + ': ' + ns + ' of the ' + nd + ' dots are solid, each a rise whose wind is first or second of its set, and no other');
      const colr = await p.evaluate(() => { const q = getComputedStyle(document.documentElement), h = v => { const n = parseInt(q.getPropertyValue(v).trim().slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }; return { you: h('--you'), other: h('--other'), surface: h('--surface') }; });
      const eq = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) <= 6, alone = d => dd.every(e => e === d || Math.hypot(e[3] - d[3], e[4] - d[4]) > 12);
      const sol = dd.filter(d => d[2] && dd.every(e => e === d || !e[2] || Math.hypot(e[3] - d[3], e[4] - d[4]) > 6)), hol = dd.filter(d => !d[2] && alone(d)); /* solid dots are drawn last: only another solid dot can lie over one */ let oks = sol.length > 0 && hol.length > 0, seen = [];
      for (const d of sol.slice(0, 3)) { const c = await pix(p, 'yearc', d[3], d[4]); seen.push(c.join(' ')); if (!eq(c, d[1] === 'd_R' ? colr.you : colr.other)) oks = false; }
      for (const d of hol.slice(0, 3)) { const c = await pix(p, 'yearc', d[3], d[4]), e = await pix(p, 'yearc', d[3] + 4.25, d[4]); seen.push(c.join(' ') + ' / ' + e.join(' ')); if (!eq(c, colr.surface) || eq(e, colr.surface)) oks = false; }
      must(oks, w + ': read back from the picture, solid dots that stand alone are filled with their row\'s colour and hollow ones are empty inside a coloured ring (' + seen.join('; ') + ')'); }
    await p.locator('#yearc').scrollIntoViewIfNeeded(); const yb = await p.evaluate(() => { const q = document.getElementById('yearc').getBoundingClientRect(); return [q.left, q.top, q.width]; });
    const o16 = clear.find(o => o.id === 16), xr = yb[0] + 8 + (Math.log(o16.d_R / o16.r) - Math.log(0.55)) / (Math.log(3.6) - Math.log(0.55)) * (yb[2] - 20);
    let tipText = ''; for (const dy of [58, 52, 64, 55, 61]) { if (phone) await p.touchscreen.tap(xr, yb[1] + dy); else await p.mouse.move(xr, yb[1] + dy); await p.waitForTimeout(80); tipText = await p.evaluate(() => { const t = document.getElementById('tip'); return t.hidden ? '' : t.textContent; }); if (tipText.includes('×' + (o16.d_R / o16.r).toFixed(2))) break; }
    must(tipText.includes('×' + (o16.d_R / o16.r).toFixed(2)) && tipText.includes('The line: ' + km(o16.d_R) + ' km'), w + ': touching the July swell\'s dot in the first row shows its figures (' + tipText.slice(0, 90) + ')');
    must(await p.evaluate(() => { const t = document.getElementById('tip').getBoundingClientRect(); return t.left >= 0 && t.right <= document.documentElement.clientWidth + 0.5; }), w + ': and the small box stays inside the screen');
    { const dd = await p.evaluate(() => window.__swell.dots()), byx = dd.slice().sort((a, c) => a[3] - c[3]), probe = async d => { if (phone) await p.touchscreen.tap(yb[0] + d[3], yb[1] + d[4]); else await p.mouse.move(yb[0] + d[3], yb[1] + d[4]); await p.waitForTimeout(100);
        return p.evaluate(() => { const t = document.getElementById('tip'), q = t.getBoundingClientRect(); return { text: t.hidden ? '' : t.textContent, left: q.left, right: q.right, vw: document.documentElement.clientWidth }; }); };
      const lo = await probe(byx[0]), hi = await probe(byx[byx.length - 1]);
      must(lo.text.includes('Rise first seen') && hi.text.includes('Rise first seen') && lo.text !== hi.text && lo.left >= 0 && lo.right <= lo.vw + 0.5 && hi.left >= 0 && hi.right <= hi.vw + 0.5, w + ': the small box stays on the screen at the leftmost and the rightmost dot (' + Math.round(lo.left) + ' to ' + Math.round(lo.right) + '; ' + Math.round(hi.left) + ' to ' + Math.round(hi.right) + ' of ' + hi.vw + ')');
      const second = dd.filter(d => d[1] === 'd_T' && dd.every(e => e === d || Math.hypot(e[3] - d[3], e[4] - d[4]) > 12))[0], o2 = second && clear.find(o => o.id === second[0]), t2 = second ? await probe(second) : { text: '' };
      must(!!second && t2.text.includes('The second reading: ' + km(o2.d_T) + ' km') && t2.text.includes('×' + (o2.d_T / o2.r).toFixed(2)) && t2.text.includes('made-up ones: ' + o2.rank + ' of ' + o2.n + '.'), w + ': a dot of the second row shows the second reading\'s figures and its wind\'s place (' + t2.text.slice(0, 110) + ')'); }
    must(await p.evaluate(() => { const r = [...document.querySelectorAll('#ytab tr.july')]; return r.length === 2 && r.every(x => +getComputedStyle(x.children[0]).fontWeight >= 600); }), w + ': the two rows of the July swell are bold in the table');
    // the folded parts
    for (const id of ['causes', 'tablefold', 'rule', 'sealed', 'print', 'notdone']) { await p.locator('#' + id + ' > summary').scrollIntoViewIfNeeded(); if (phone) await p.tap('#' + id + ' > summary'); else await p.click('#' + id + ' > summary'); must(await p.evaluate(i => document.getElementById(i).open && document.getElementById(i).innerText.length > 200, id), w + ': the part ' + id + ' opens'); }
    must(await p.evaluate(() => [...document.querySelectorAll('summary')].every(x => x.getBoundingClientRect().height >= 40)), w + ': each folded part\'s heading is at least 40 px high');
    must(await wide() < 1, w + ': no sideways scroll with everything open (' + await wide() + ' px)');
    if (!phone) { const p2 = await ctx.newPage(); await p2.goto('file://' + page + '#sealed'); await p2.waitForFunction(() => window.__swell); await p2.waitForTimeout(150);
      must(await p2.evaluate(() => document.getElementById('sealed').open && !document.getElementById('rule').open), w + ': asked for by the address of a folded part (#sealed), the page comes with that part open and the others shut');
      await p2.goto('file://' + page + '#tablefold'); await p2.reload(); await p2.waitForFunction(() => window.__swell); await p2.waitForTimeout(150);
      must(await p2.evaluate(() => document.getElementById('tablefold').open && document.getElementById('yearfold').open && !document.getElementById('sealed').open), w + ': asked for by the address of a part folded inside another (#tablefold), the page comes with both open'); await p2.close(); }
    must(errs.length === 0, w + ': no script error ' + errs.join(' ;; '));
    if (outdir) await p.screenshot({ path: path.join(outdir, 'page-' + w + '.png'), fullPage: true });
    await ctx.close();
  }
  } catch (e) { console.log('STOPPED: ' + String(e).split('\n').slice(0, 2).join(' | ').slice(0, 300)); console.log('PAGE TEST STOPPED before its end: ' + n + ' assertions made, ' + bad + ' failed'); await b.close(); process.exit(2); }
  console.log('PAGE TEST: ' + n + ' assertions, ' + bad + ' failed'); await b.close(); process.exit(bad ? 1 : 0);
  function window_x(g, frac) { return g.c[2] * frac; }
})();
