// node all-falls.js : every fall the page can show (3 paths, 5 bodies, 2 airs): its worst moment, how it ends, whether its height only ever falls
const A = require('./core.js');
for (const P of A.PATHS) for (const air of A.AIRS) { for (const B of A.BODIES) { const r = A.fly(P.v, P.angle, B, { rho: A.air(air.key), keep: true }); let up = 0, hmin = 1e9, n = r.track.length;
  for (let i = 1; i < n; i++) { if (r.track[i][1] > r.track[i - 1][1] + 1e-6) up++; hmin = Math.min(hmin, r.track[i][1]); }
  console.log(P.key.padEnd(6), air.key.padEnd(9), String(B).padStart(5), 'peak', r.peak.toFixed(4), 'at km', (r.hPeak / 1000).toFixed(2), 'v', r.vPeak.toFixed(0), 'ends', r.why, (r.hEnd / 1000).toFixed(1), 'km', r.vEnd.toFixed(0), 'm/s after', r.tEnd.toFixed(0), 's; steps', n, 'rising steps', up, 'last g', r.track[n - 1][4].toFixed(3)); } }
