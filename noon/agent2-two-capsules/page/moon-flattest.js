// node moon-flattest.js : for every fall from the Moon that the page can show (five bodies, two airs), by the page's own core: where the body
// is heading at its worst moment, the flattest heading of its fall above 20 km, and how many seconds before the worst moment that was.
// The page says under such a chart that each path is at its flattest a few seconds before its worst moment.
const A = require('./core.js'); let lo = 1e9, hi = -1e9, gap = 0;
for (const air of ['standard', 'even']) for (const B of A.BODIES) { const r = A.fly(11000, 6.5, B, { rho: A.air(air), keep: true }); let k = 0; for (let i = 1; i < r.track.length; i++) if (r.track[i][4] > r.track[k][4]) k = i;
  let m = 1e9, mi = 0; for (let i = 0; i < r.track.length; i++) if (r.track[i][3] < m && r.track[i][1] > 20000) { m = r.track[i][3]; mi = i; }
  const dt = r.track[k][0] - r.track[mi][0]; lo = Math.min(lo, dt); hi = Math.max(hi, dt); gap = Math.max(gap, r.track[k][3] - m);
  console.log(air.padEnd(9), String(B).padStart(5), 'heading at the worst moment', r.track[k][3].toFixed(3), 'degrees; at its flattest', m.toFixed(3), 'degrees,', dt.toFixed(1), 's before'); }
console.log('MOON FLATTEST: ten falls; the flattest heading comes ' + lo.toFixed(1) + ' to ' + hi.toFixed(1) + ' s before the worst moment and is at most ' + gap.toFixed(2) + ' degrees flatter than the heading then');
