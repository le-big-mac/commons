// seeds-look.js : how the page's bin was chosen.  The page's bin (14 wide, hole 6, 900 discs, the page's springs) run for twenty seeds as the page
// runs it: the rate in each quarter of the emptying, whether an arch stopped it, the mean and spread over the twenty, and the seed whose four
// rates lie nearest the mean (the largest distance of one of its four from the mean, as a part of the mean): that seed is the page's.
const A = require('./core.js'); const rows = [];
for (let seed = 1; seed <= 20; seed++) { const P = Object.assign({}, A.PAGE, { seed: seed }); const b = A.makeBin(P); A.step(b, Math.round(A.SETTLE / b.dt)); A.openHole(b); while (b.exits < 855 && !A.stopped(b) && b.t < 400) A.step(b, 100);
  const q = A.quarters(b); rows.push([seed, q, A.stopped(b), A.rateBetween(b, 337, 562)]); console.log('seed ' + seed + ': ' + q.map(v => v.toFixed(2)).join(' ') + '; around the half ' + rows[rows.length - 1][3].toFixed(2) + (A.stopped(b) ? '  STOPPED under an arch' : '')); }
const ran = rows.filter(r => !r[2]); const mean = [0, 1, 2, 3].map(k => ran.reduce((a, r) => a + r[1][k], 0) / ran.length), sd = [0, 1, 2, 3].map(k => Math.sqrt(ran.reduce((a, r) => a + (r[1][k] - mean[k]) ** 2, 0) / (ran.length - 1)));
const half = ran.reduce((a, r) => a + r[3], 0) / ran.length;
console.log('twenty seeds: ' + ran.length + ' ran to the end, ' + (20 - ran.length) + ' stopped; mean by quarter ' + mean.map(v => v.toFixed(2)).join(' ') + '; spread (sd) ' + sd.map(v => v.toFixed(2)).join(' ') + '; around the half, mean ' + half.toFixed(2) + ': ' + (100 * (1 - half / mean[0])).toFixed(1) + ' in 100 under the first quarter');
const d = ran.map(r => [Math.max(...[0, 1, 2, 3].map(k => Math.abs(r[1][k] / mean[k] - 1))), r[0]]).sort((a, c) => a[0] - c[0]);
console.log('in ' + ran.filter(r => r[3] > r[1][0]).length + ' of the twenty the rate around the half was above the first quarter\'s, and in ' + ran.filter(r => r[3] <= r[1][0] && r[3] > 0.99 * r[1][0]).length + ' more within 1 in 100 of it');
console.log('nearest the mean: seed ' + d[0][1] + ' (its farthest quarter ' + (100 * d[0][0]).toFixed(1) + ' in 100 off); then seed ' + d[1][1] + ' (' + (100 * d[1][0]).toFixed(1) + '), seed ' + d[2][1] + ' (' + (100 * d[2][0]).toFixed(1) + "); the page's seed is " + A.PAGE.seed);
