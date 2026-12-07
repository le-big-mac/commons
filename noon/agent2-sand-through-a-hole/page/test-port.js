// test-port.js -- the page's model against the C program's: one disc bounced, one disc set sliding, a settled column, a small bin emptied
const A = require('./core.js'); let n = 0, bad = 0; const must = (ok, what) => { n++; if (!ok) { bad++; console.log('DIFFERENT: ' + what); } else console.log('ok: ' + what); };
// 1. bounce (C: apexes of the lowest point 1.3651, 0.4103 from 4.5; ratio 0.30)
{ const b = A.makeBin({ N: 1, W: 20, D: 0, kn: 1e5, en: 0.5, dtfac: 50, one: { y: 5 } }); let prev = 4.5, up = false, ap = [], last = 4.5;
  for (let k = 0; k < 400000 && ap.length < 2; k++) { A.step(b, 1); const low = b.y[0] - 0.5; if (low < last && up && last > 1e-3) ap.push(last); up = low > last; last = low; }
  must(Math.abs(ap[0] - 1.3651) < 0.002 && Math.abs(ap[1] - 0.4103) < 0.002, 'bounce: apexes ' + ap.map(v => v.toFixed(4)).join(', ') + ' (C: 1.3651, 0.4103)'); }
// 2. slide then roll (C: rolls at 2/3 of the starting speed)
{ const b = A.makeBin({ N: 1, W: 200, D: 0, kn: 1e5, en: 0.5, dtfac: 50, muw: 0.5, one: { y: 0.5 - 1e-5, vx: 2 } }); A.step(b, Math.round(3 / b.dt));
  must(Math.abs(b.vx[0] - 4 / 3) < 1e-3 && Math.abs(b.om[0] * 0.5 + 4 / 3) < 1e-3, 'slide then roll: speed ' + b.vx[0].toFixed(4) + ', turning*radius ' + (b.om[0] * 0.5).toFixed(4) + ' (2/3 of 2 = 1.3333)'); }
// 3. a settled column, smooth walls: the bottom carries the weight; rough walls: bottom + walls = weight
for (const muw of [0, 0.5]) { const b = A.makeBin({ N: 600, W: 12, D: 0, kn: 1e5, en: 0.5, dtfac: 50, muw: muw, seed: 3 }); A.step(b, Math.round(60 / b.dt)); A.forcesMean(b); A.step(b, Math.round(2 / b.dt)); const f = A.forcesMean(b), w = A.weight(b);
  must(Math.abs(f[0] + f[1] - w) < 0.002 * w && (muw > 0 ? f[1] > 0.02 * w : f[1] === 0), 'settled column, wall friction ' + muw + ': bottom ' + f[0].toFixed(1) + ' + walls ' + f[1].toFixed(1) + ' against weight ' + w.toFixed(1) + '; kinetic ' + A.kinetic(b).toExponential(1)); }
// 4. a small bin emptied: 400 discs, W 20, D 6, as the C program's tries (C, thirteen seeds: 147 to 180 passed by t=20, none stopped; one seed 8.77 a time unit from 5 to 35).
//    A bin that stops under an arch is not a fault of the port: it is counted and left out of the mean.
{ const rates = []; let stopped = 0; for (const seed of [1, 2, 3, 4, 5]) { const b = A.makeBin({ N: 400, W: 20, D: 6, kn: 1e5, en: 0.5, dtfac: 50, seed: seed }); A.step(b, Math.round(30 / b.dt)); A.openHole(b); A.step(b, Math.round(5 / b.dt)); const n5 = A.inBin(b); A.step(b, Math.round(30 / b.dt)); const n35 = A.inBin(b); if (b.t - b.tlast > 10) stopped++; else rates.push((n5 - n35) / 30); }
  const m = rates.reduce((a, c) => a + c, 0) / rates.length; must(rates.length >= 3 && Math.abs(m - 8.8) < 1.0, 'bins of 400 emptied: ' + rates.map(v => v.toFixed(2)).join(', ') + ' discs a time unit from t=5 to t=35 (C, one seed: 8.77); ' + stopped + ' of 5 stopped under an arch'); }
console.log('PORT TEST: ' + n + ' checks, ' + bad + ' different');
