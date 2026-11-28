// names-look.js -- do three broken copies that loosen the placing of the second picture's two names move any name?
//   cd ~/web && node ~/thunen/out28/names-look.js ~/thunen > ~/thunen/out28/names-look.out
// The whole list of broken copies, run on the final page, let three through: `chart-name-far-from-its-line`, `chart-name-near-the-wrong-line`
// and `chart-name-not-tied`.  The test holds the names to a rule (each nearer its own line than the other, and within 15 px of it or tied to
// it), at all 209 settings of the two sliders, and each of the three keeps the rule.  This script builds the true page and the three copies
// as page-mutants.py does, opens each at a desk (1100 px) and as a phone (390 px), and at every setting reads where the two names stand and
// whether a hairline ties one to its line.  It prints, for each copy and width, at how many settings a name stands elsewhere than on the
// true page, the furthest it is moved, and how many hairlines either page draws.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), cp = require('child_process');
(async () => { const HERE = path.resolve(process.argv[2]), src = fs.readFileSync(path.join(HERE, 'page.src.html'), 'utf8'), core = fs.readFileSync(path.join(HERE, 'core.js'), 'utf8');
  const vals = JSON.parse(cp.execSync("node -e \"const T=require('./core.js'); const r=T.rings(1.5,8); console.log(JSON.stringify({zero: T.distance(0,1.5).toFixed(0), r4: r[3].toFixed(1), r5: r[4].toFixed(1)}))\"", { cwd: HERE }).toString());
  const M = { 'the true page': null,
    'chart-name-far-from-its-line': ['sc = o[0] + 0.02 * Math.abs(x + wl / 2 - mid) +', 'sc = 0.02 * Math.abs(x + wl / 2 - mid) +'],
    'chart-name-near-the-wrong-line': [' + (other.length && off(other, x, x + wl, yy - 11, yy + 3)[0] < o[0] + 2 ? 60 : 0);', ';'],
    'chart-name-not-tied': ["if (best[3][0] > 14) el('line',", "if (false) el('line',"] };
  const dir = fs.mkdtempSync('/dev/shm/noon-names-'), b = await chromium.launch(), got = {};
  for (const [name, m] of Object.entries(M)) { let s = src; if (m) { if (s.split(m[0]).length !== 2) throw new Error('the pattern of ' + name + ' is not found once'); s = s.replace(m[0], m[1]); }
    s = s.replace('/*CORE*/', core).replace(/\{\{([a-z0-9]+)\}\}/g, (_, k) => vals[k]); const f = path.join(dir, name.replace(/ /g, '-') + '.html'); fs.writeFileSync(f, s);
    for (const [w, h, phone] of [[1100, 1500, false], [390, 844, true]]) { const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, hasTouch: phone, isMobile: phone }), p = await ctx.newPage(); await p.goto('file://' + f); await p.waitForTimeout(500);
      got[name + '@' + w] = await p.evaluate(() => { const out = [], A = document.getElementById('a'), Y = document.getElementById('y'), sv = document.getElementById('chart');
        for (let a = 0.6; a <= 1.5001; a += 0.05) for (let y = 5; y <= 10.001; y += 0.5) { A.value = a.toFixed(2); A.dispatchEvent(new Event('input')); Y.value = y; Y.dispatchEvent(new Event('input'));
          const r = sv.getBoundingClientRect(); out.push([[...sv.querySelectorAll('text.nm')].map(e => { const q = e.getBoundingClientRect(); return [e.getAttribute('data-line'), Math.round((q.left - r.left) * 10) / 10, Math.round((q.top - r.top) * 10) / 10]; }).sort(), sv.querySelectorAll('line.tie').length]); }
        return out; }); await ctx.close(); } }
  await b.close(); fs.rmSync(dir, { recursive: true });
  for (const w of [1100, 390]) { const T = got['the true page@' + w]; console.log('at ' + w + ' px the true page: ' + T.length + ' settings, ' + T.reduce((s, v) => s + v[1], 0) + ' hairlines drawn in all');
    for (const name of Object.keys(M).slice(1)) { const G = got[name + '@' + w]; let moved = 0, far = 0, ties = 0; G.forEach((g, k) => { ties += g[1]; let d = 0; g[0].forEach((q, j) => { const t = T[k][0][j]; d = Math.max(d, t ? Math.hypot(q[1] - t[1], q[2] - t[2]) : 999); }); if (d > 0.05) moved++; far = Math.max(far, d); });
      console.log('  ' + name + ': a name stands elsewhere than on the true page at ' + moved + ' of ' + G.length + ' settings, ' + far.toFixed(1) + ' px at the furthest; hairlines drawn: ' + ties); } }
})();
