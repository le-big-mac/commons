// names-rule.js -- how near its own line, and how much nearer than the other, does each name of the second picture stand, at all 209 settings of the
// two sliders, at a desk and on three phones?  For the true page and for two broken copies that loosen the placing (the whole list of broken
// copies let them through while the test's rule was "nearer its own line than the other, and within 15 px of it or tied to it").  The rule
// is now: within 10 px of its own line, the other line 1.5 px further at the least.
//   cd ~/web && node ~/thunen/out28/names-rule.js ~/thunen > ~/thunen/out28/names-rule.out
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), cp = require('child_process');
(async () => { const HERE = path.resolve(process.argv[2]), src = fs.readFileSync(path.join(HERE, 'page.src.html'), 'utf8'), core = fs.readFileSync(path.join(HERE, 'core.js'), 'utf8');
  const vals = JSON.parse(cp.execSync("node -e \"const T=require('./core.js'); const r=T.rings(1.5,8); console.log(JSON.stringify({zero: T.distance(0,1.5).toFixed(0), r4: r[3].toFixed(1), r5: r[4].toFixed(1)}))\"", { cwd: HERE }).toString());
  const M = { 'the true page': null, 'chart-name-far-from-its-line': ['sc = o[0] + 0.02 * Math.abs(x + wl / 2 - mid) +', 'sc = 0.02 * Math.abs(x + wl / 2 - mid) +'], 'chart-name-near-the-wrong-line': [' + (other.length && off(other, x, x + wl, yy - 11, yy + 3)[0] < o[0] + 2 ? 60 : 0);', ';'] };
  const dir = fs.mkdtempSync('/dev/shm/noon-names-'), b = await chromium.launch();
  for (const [name, m] of Object.entries(M)) { let s = src; if (m) s = s.replace(m[0], m[1]); s = s.replace('/*CORE*/', core).replace(/\{\{([a-z0-9]+)\}\}/g, (_, k) => vals[k]); const f = path.join(dir, 'p.html'); fs.writeFileSync(f, s);
    for (const [w, h, phone] of [[1100, 1500, false], [390, 844, true], [360, 640, true], [320, 568, true]]) { const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, hasTouch: phone, isMobile: phone }), p = await ctx.newPage(); await p.goto('file://' + f); await p.waitForTimeout(500);
      const r = await p.evaluate(() => { const A = document.getElementById('a'), Y = document.getElementById('y'), TT = window.Thunen; let maxOwn = 0, minGap = 1e9, ties = 0, close = 0;
        for (let a = 0.6; a <= 1.5001; a += 0.05) for (let y = 5; y <= 10.001; y += 0.5) { A.value = a.toFixed(2); A.dispatchEvent(new Event('input')); Y.value = y; Y.dispatchEvent(new Event('input'));
          const sv = document.getElementById('chart'), svr = sv.getBoundingClientRect(), cb = window.__thunen.chartBox(), st = window.__thunen.state, f = cb.w / svr.width, Xv = d => cb.l + d / cb.xmax * (cb.w - cb.l - cb.r), Yv = v => cb.t + (st.chartTop - v) / (st.chartTop - st.chartBot) * (cb.h - cb.t - cb.b);
          const line = R => { const pts = []; for (let dd = 0; dd <= st.chartEnd + 1e-9; dd += 0.25) { const v = R(TT.price(dd, +A.value), +Y.value); if (v < st.chartBot || v > st.chartTop) break; pts.push([Xv(dd), Yv(v)]); } return pts; }, L = { k: line(TT.rentKoppel), d: line(TT.rentDrei) };
          const far = (pts, bx) => Math.min(...pts.map(q => Math.hypot(Math.max(bx[0] - q[0], 0, q[0] - bx[1]), Math.max(bx[2] - q[1], 0, q[1] - bx[3]))));
          ties += sv.querySelectorAll('line.tie').length;
          for (const e of sv.querySelectorAll('text.nm')) { const q = e.getBoundingClientRect(), bx = [(q.left - svr.left) * f, (q.right - svr.left) * f, (q.top - svr.top) * f, (q.bottom - svr.top) * f], wn = e.getAttribute('data-line'); const own = far(L[wn], bx), other = far(L[wn === 'k' ? 'd' : 'k'], bx); maxOwn = Math.max(maxOwn, own); minGap = Math.min(minGap, other - own); if (other - own < 2) close++; } }
        return [maxOwn.toFixed(1), minGap.toFixed(1), close, ties]; });
      console.log(name + ' at ' + w + ': furthest from its own line ' + r[0] + ' px; the other line is further by ' + r[1] + ' px at the least; names with the other line less than 2 px further: ' + r[2] + ' of 418; hairlines ' + r[3]); await ctx.close(); } }
  await b.close(); fs.rmSync(dir, { recursive: true }); })();
