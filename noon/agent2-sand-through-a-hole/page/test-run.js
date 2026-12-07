// test-run.js : is the page's run the same run every time, however the steps are dealt out?  And what the page's switches give (fixed seed).
const A = require('./core.js'); const P = { N: 900, W: 14, D: 6, kn: 4000, dtfac: 20, seed: +(process.argv[2] || 1) };
// the hole opens after a fixed number of steps, whatever the chunks
function run(chunks) { const b = A.makeBin(P); let k = 0; const S = Math.round(25 / b.dt); while (b.steps < S) { A.step(b, Math.min(chunks[k++ % chunks.length], S - b.steps)); } const tOpen = b.steps; A.openHole(b); while (b.exits < 855 && b.t < 400) A.step(b, chunks[k++ % chunks.length]); return [tOpen, b]; }
const [s1, b1] = run([20]); const [s2, b2] = run([7, 31, 1, 64, 13]);
let same = b1.exits >= 855 && b2.exits >= 855; for (let i = 0; i < 855 && same; i++) if (b1.exitT[i] !== b2.exitT[i]) same = false;
console.log('opened after ' + s1 + ' and ' + s2 + ' steps; the first 855 exit times ' + (same ? 'ARE THE SAME to the last bit' : 'DIFFER') + ' when the steps are dealt out differently (the hole opens at slightly different steps: ' + (s1 === s2 ? 'no' : 'yes') + ')');
console.log('quarters: ' + A.quarters(b1).map(v => v.toFixed(2)).join('  ') + '; bottom share, first quarter: ' + A.shares(b1, 0, 5).map(v => v.toFixed(3)).join(' walls ') + '; third quarter: ' + A.shares(b1, 10, 15).map(v => v.toFixed(3)).join(' walls '));
