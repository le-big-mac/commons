// node test-core.js CASES.json : the page's reckoning on the cases that check-core.py made, as JSON on standard output
const C = require('./core.js'); const cases = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8')); const out = [];
for (const c of cases) {
  const n = Math.round(c.seconds * c.sr), om = new Float64Array(n); for (let i = 0; i < n; i++) om[i] = c.omega0 + (c.omega1 - c.omega0) * i / n;
  const st = { phase: 0 }, s = C.slips(om, c.grip, c.sr, st);
  out.push({ n: s.length, first: s.length ? s[0][0] : null, last: s.length ? s[s.length - 1][0] : null, size: s.length ? s[0][1] : null, rate0: C.rate(c.omega0, c.grip), stop: C.stopSpeed(c.grip), d: C.slipDistance(c.grip), sentence: C.sentence(c.omega0, c.grip), shown: C.shown(C.rate(c.omega0, c.grip)) });
}
process.stdout.write(JSON.stringify(out));
