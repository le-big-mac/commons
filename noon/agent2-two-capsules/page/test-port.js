// test-port.js PYTHON-TABLE : the page's core against the Python program.  PYTHON-TABLE is what an/port_table.py prints: for a list of entries
// (speed, angle, B, which atmosphere, with or without gravity) the greatest deceleration, its height, the speed there and the speed at the end.
// And lines that begin with D: a height, the standard atmosphere's density there and its temperature.
// Every figure of the core must be the Python program's to 1 in 10^9 (the densities and temperatures to 1 in 10^12).
const A = require('./core.js'); const fs = require('fs');
const all = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').filter(l => !l.startsWith('#')).map(l => l.split(/\s+/));
const rows = all.filter(w => w[0] !== 'D'), dens = all.filter(w => w[0] === 'D');
let bad = 0, n = 0;
for (const w of dens) { const got = [A.std76(+w[1]), A.std76T(+w[1])], want = [+w[2], +w[3]];
  for (let k = 0; k < 2; k++) { n++; if (Math.abs(got[k] - want[k]) > 1e-12 * Math.abs(want[k])) { bad++; console.log('DIFFERENT at ' + w[1] + ' m: ' + got[k] + ' for ' + want[k]); } } }
for (const w of rows) { const [v0, ang, B, atm, grav] = [+w[0], +w[1], +w[2], w[3], w[4] === '1'];
  const r = A.fly(v0, ang, B, { rho: atm === 'std' ? A.std76 : A.exponential(1.225, +atm), gravity: grav });
  const got = [r.peak, r.hPeak, r.vPeak, r.vEnd], want = [+w[5], +w[6], +w[7], +w[8]];
  for (let k = 0; k < 4; k++) { n++; if (Math.abs(got[k] - want[k]) > 1e-9 * Math.max(1, Math.abs(want[k]))) { bad++; console.log('DIFFERENT: ' + w.slice(0, 5).join(' ') + ' item ' + k + ': ' + got[k] + ' for ' + want[k]); } } }
console.log('PORT TEST: ' + rows.length + ' entries and ' + dens.length + ' heights, ' + n + ' figures, ' + bad + ' different');
process.exit(bad ? 1 : 0);
