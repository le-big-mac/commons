// stiff-trial.js : the trial made on 7 December after the plain reader's first report.  Would the PAGE's small soft bin (14 wide, 900 discs,
// springs 25 times softer than the big bins') show that discs which roll stiffly do not heed a weight?  Smooth walls, holes 8 and 9 wide,
// rolling resisted at 0.2, 0.3 and 0.5, six starts each (seeds 15 to 20), without and with a weight as heavy as all the discs.
// For each: the mean rate by quarters of the filling, and the weight's factor in the first quarter, in the last, and over the whole run.
const A = require('./core.js'); const N = 900;
function run(mur, D, lid, seed) { const b = A.makeBin({ N: N, W: 14, D: D, kn: 4000, dtfac: 20, seed: seed, mur: mur, muw: 0, mub: 0.5 }); A.step(b, Math.round(25 / b.dt)); if (lid) { A.putLid(b, A.weight(b)); A.step(b, Math.round(6 / b.dt)); } A.openHole(b);
  while (b.exits < 855 && !A.stopped(b) && b.t < 900) A.step(b, 100); return b.exits >= 855 ? A.quarters(b).concat([A.rateBetween(b, 0, 854)]) : null; }
const lo = [9, 9, 9], hi = [0, 0, 0];
for (const mur of [0.2, 0.3, 0.5]) for (const D of [8, 9]) { const m = [];
  for (const lid of [0, 1]) { const out = []; let st = 0; for (let seed = 15; seed <= 20; seed++) { const q = run(mur, D, lid, seed); if (q) out.push(q); else st++; }
    m.push([0, 1, 2, 3, 4].map(k => out.reduce((a, r) => a + r[k], 0) / out.length)); console.log('rolling resisted at ' + mur + ', hole ' + D + ', smooth walls' + (lid ? ' and the weight' : '') + ': by quarters ' + m[lid].slice(0, 4).map(v => v.toFixed(2)).join(' ') + '; the whole run ' + m[lid][4].toFixed(2) + ' (' + out.length + ' of 6 ran out' + (st ? '; ' + st + ' stopped under an arch' : '') + ')'); }
  const f = [m[1][0] / m[0][0], m[1][3] / m[0][3], m[1][4] / m[0][4]]; f.forEach((v, k) => { if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; });
  console.log('   the weight makes it run ' + f[0].toFixed(2) + ' times as fast in the first quarter, ' + f[1].toFixed(2) + ' in the last, ' + f[2].toFixed(2) + ' over the whole run'); }
console.log('over the six cases: the first quarter ' + lo[0].toFixed(2) + ' to ' + hi[0].toFixed(2) + '; the last quarter ' + lo[1].toFixed(2) + ' to ' + hi[1].toFixed(2) + '; the whole run ' + lo[2].toFixed(2) + ' to ' + hi[2].toFixed(2));
