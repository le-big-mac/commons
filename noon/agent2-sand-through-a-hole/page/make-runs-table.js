// make-runs-table.js OUT.json : every run the page can make (five kinds, holes 3 to 9 wide), made here as the page makes it (the same steps),
// with what the page will say of it: the four rates, whether an arch stopped it and with how many discs left, the bottom's and the walls' shares.
// If an arch forms it is taken away as a tap on the page does, until the bin has run out or twenty arches have been taken away.
const A = require('./core.js'); const fs = require('fs'); const out = {};
for (let k = 0; k < A.KINDS.length; k++) for (let D = 3; D <= 9; D++) {
  const b = A.newRun(k, D); while (A.advance(b, 500) !== 'ready') {} A.start(b); const arches = []; let guard = 0;
  while (b.phase !== 'done' && guard++ < 200000) { A.advance(b, 500); if (b.phase === 'arch') { arches.push(b.N - b.exits - (b.taken || 0)); if (arches.length > 40) break; A.breakArch(b); } }
  const q = A.quarters(b), s0 = A.shares(b, 0, 5), s2 = A.shares(b, 10, 15), full = b.exits >= Math.round(0.95 * b.N);
  out[k + '-' + D] = { kind: k, D: D, phase: b.phase, exits: b.exits, t: +b.t.toFixed(2), arches: arches, quarters: full && !arches.length ? q.map(v => +v.toFixed(3)) : null, shares1: s0 && !arches.length ? s0.map(v => +v.toFixed(3)) : null, w1: s0 && !arches.length ? Math.round(100 * s0[1]) : null, w3: s2 && !arches.length ? Math.round(100 * s2[1]) : null, shares3: s2 && !arches.length ? s2.map(v => +v.toFixed(3)) : null,
    half: full && !arches.length ? +A.aroundHalf(b).toFixed(3) : null, say: b.phase === 'done' ? A.sayTry(b, null) : null };
  console.log(A.KINDS[k] + ', hole ' + D + ': ' + (arches.length ? 'arches with ' + arches.join(', ') + ' discs left; ' : '') + (out[k + '-' + D].quarters ? out[k + '-' + D].quarters.map(v => v.toFixed(1)).join(' ') : b.phase + ': ' + b.exits + ' discs passed, ' + (b.taken || 0) + ' taken away with arches, ' + (b.N - b.exits - (b.taken || 0)) + ' left; says: ' + A.sayTry(b, null)));
}
fs.writeFileSync(process.argv[2], JSON.stringify(out, null, 1)); console.log('written: ' + Object.keys(out).length + ' runs');
