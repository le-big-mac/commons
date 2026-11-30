/* node states.js SETTINGS.json : for every face and every line the page can make, what core.js says:
   one line each: m c h s crossings touches */
const fs = require('fs'), path = require('path');
const S = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const core = require(path.join(__dirname, 'core.js'));
function range(r) { const o = []; const n = Math.round((Number(r.max) - Number(r.min)) / Number(r.step)); for (let i = 0; i <= n; i++) o.push(Number(r.min) + i * Number(r.step)); return o; }
const out = [];
for (const m of S.m) for (const c of S.c) {
  const P = { F: S.F, c: Number(c), m: Number(m), a: S.a, b: S.b };
  for (const h of range(S.h)) for (const s of range(S.s)) {
    const r = core.meet(P, h, s);
    out.push([m, c, h, s, r.cross.length, r.touch.length].join(' '));
  }
}
process.stdout.write(out.join('\n') + '\n');
