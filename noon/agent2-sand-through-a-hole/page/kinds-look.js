// kinds-look.js : the page's five kinds over six seeds each (the page shows one seed): mean rate in each quarter of the emptying, hole 6.
const A = require('./core.js');
for (let k = 0; k < A.KINDS.length; k++) { const out = []; let arches = 0;
  for (let seed = 1; seed <= 6; seed++) { const save = A.PAGE.seed; A.PAGE.seed = seed; const b = A.newRun(k, 6); A.PAGE.seed = save; while (A.advance(b, 500) !== 'ready') {} A.start(b); while (A.advance(b, 500) === 'running') {} if (b.phase === 'arch') arches++; else out.push(A.quarters(b)); }
  const m = [0, 1, 2, 3].map(q => out.reduce((a, r) => a + r[q], 0) / out.length);
  console.log(A.KINDS[k] + ': ' + m.map(v => v.toFixed(2)).join(' ') + ' (' + out.length + ' runs' + (arches ? ', ' + arches + ' stopped under an arch' : '') + '); last quarter over first ' + (m[3] / m[0]).toFixed(2)); }
console.log('water, last quarter over first: ' + A.WATERQ[3]);
