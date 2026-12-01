/* node dump.js PATTERNS.json : for each pattern (n and a string of n*n characters 0/1, row by row) what core.js says:
   hangs, Clapham's verdict and least E, and the pieces as a string: for each thread its piece's number, then the levels. */
const fs = require('fs'), path = require('path');
const W = require(path.join(__dirname, 'core.js'));
const pats = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = [];
for (const [n, s] of pats) {
  const P = W.make(n, (r, c) => s[r * n + c] === '1');
  const q = W.pieces(P), cl = W.clapham(P);
  out.push([W.hangs(P) ? 1 : 0, cl.falls ? 1 : 0, cl.least, Array.from(q.piece).join(','), q.level.join(','), q.cloths, q.loose, W.verdict(P)].join('|'));
}
process.stdout.write(out.join('\n') + '\n');
