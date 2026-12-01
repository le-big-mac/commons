// dump.js -- what core.js makes of every setting, as JSON, for test-core.py
const core = require('./core.js'); const fs = require('fs');
core.init(JSON.parse(fs.readFileSync(__dirname + '/data.json', 'utf8')));
const out = [];
for (const L of core.LENGTHS) for (const a of core.starts(L)) { const s = core.state(L, a); out.push({ L: L, a: s.a, b: s.b, n: s.n, ph: s.ph, about: s.about, clear: s.clear, sea: s.sea, air: s.air, x1: s.x1, y1: s.y1, x2: s.x2, y2: s.y2, words: core.sentence(s) }); }
const counts = {}; for (const L of core.LENGTHS) counts[L] = core.count(L);
console.log(JSON.stringify({ states: out, counts: counts }));
