// test-core.js : hold core.js against the C solver's print-outs.
// usage: node test-core.js R B BARS-FILE      (BARS-FILE: the C solver's output for the same box, with or without the P lines)
const fs = require('fs');
const core = require('./core.js');
const R = parseInt(process.argv[2], 10), B = parseInt(process.argv[3], 10);
const t0 = Date.now();
const box = core.solveBox(R, B);
const ms = Date.now() - t0;
const lines = fs.readFileSync(process.argv[4], 'utf8').split('\n').filter(l => l.length && l[0] !== '#');
let bars = 0, barsBad = 0, lost = 0, lostBad = 0;
const lostTheirs = new Set();
for (const line of lines) {
  if (line[0] === 'P') { lostTheirs.add(line.slice(2)); continue; }
  const [head, tail] = line.split(':');
  const [a, b] = head.trim().split(' ').map(Number);
  const theirs = tail.trim().length ? tail.trim().split(' ').sort().join(' ') : '';
  const pos = [];
  for (let k = 0; k < R; k++) pos.push(k < a ? b : 0);
  const mine = core.winningBites(box, pos).map(x => (x[0] + 1) + ',' + (x[1] + 1)).sort().join(' ');
  bars++;
  if (mine !== theirs) { barsBad++; if (barsBad < 5) console.log('DIFFERENT at', a, b, '| mine:', mine, '| theirs:', theirs); }
}
// every lost position of the box, from my table
const c = new Array(R - 1).fill(0);
const lostMine = new Set();
(function rec(k, maxv) {
  if (k === R - 1) {
    let r = 0;
    for (let q = 0; q < R - 1; q++) r += box.T[q][c[q]];
    if (box.g[r] !== core.OVER) lostMine.add(box.g[r] + ' ' + c.join(' '));
    return;
  }
  for (let v = 0; v <= maxv; v++) { c[k] = v; rec(k + 1, v); }
})(0, B);
if (lostTheirs.size) {
  for (const x of lostTheirs) { lost++; if (!lostMine.has(x)) lostBad++; }
  for (const x of lostMine) if (!lostTheirs.has(x)) lostBad++;
}
console.log('box ' + R + ' x ' + B + ': solved in ' + ms + ' ms; ' + box.N + ' settings; bars compared ' + bars + ', different ' + barsBad +
  '; lost positions compared ' + lost + ' (mine ' + lostMine.size + '), different ' + lostBad);
process.exit(barsBad || lostBad ? 1 : 0);
