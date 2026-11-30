/* node loops-test.js SETTINGS.json : for every face the page can make, the curve as the page draws it:
   how many loops, all closed, where each lies, and how far its points are from true solutions. */
const fs = require('fs'), path = require('path');
const S = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const core = require(path.join(__dirname, 'core.js'));
let bad = 0, n = 0, worst = 0;
for (const m of S.m) for (const c of S.c) {
  const P = { F: S.F, c: Number(c), m: Number(m), a: S.a, b: S.b };
  const ls = core.loops(P, S.L, S.n);
  n++;
  const boxes = ls.map(lp => { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const p of lp) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); } return { x0, x1, y0, y1, n: lp.length }; });
  boxes.sort((a, b) => (b.x1 - b.x0) - (a.x1 - a.x0));
  /* a smiley as drawn: four closed loops; the widest is the outline, radius 8; the next the mouth, below y = m;
     the two smallest the eyes, between y = 2 and y = 4, one each side */
  const [face, mouth, e1, e2] = boxes;
  const tol = 2 * S.L / S.n;
  const ok = ls.length === 4 && ls.open === 0 &&
    Math.abs(face.x1 - 8) < tol && Math.abs(face.x0 + 8) < tol && Math.abs(face.y1 - 8) < tol && Math.abs(face.y0 + 8) < tol &&
    mouth.y1 <= Number(m) + tol && mouth.x0 < 0 && mouth.x1 > 0 && mouth.y0 > -8 &&
    e1.y0 >= 2 - tol && e1.y1 <= 4 + tol && e2.y0 >= 2 - tol && e2.y1 <= 4 + tol && (e1.x0 > 0) !== (e2.x0 > 0) && (e1.x1 < 0) !== (e2.x1 < 0);
  /* how far a drawn point is from the curve: |f| over the size of its slope, a first-order distance */
  for (const lp of ls) for (const p of lp) {
    const h = 1e-5, fx = (core.f(P, p[0] + h, p[1]) - core.f(P, p[0] - h, p[1])) / (2 * h), fy = (core.f(P, p[0], p[1] + h) - core.f(P, p[0], p[1] - h)) / (2 * h);
    const d = Math.abs(core.f(P, p[0], p[1])) / Math.hypot(fx, fy);
    if (d > worst) worst = d;
  }
  if (!ok) { bad++; console.log('NOT AS IT SHOULD BE: m ' + m + ' c ' + c + ': ' + ls.length + ' loops, ' + ls.open + ' open; ' + JSON.stringify(boxes)); }
  if (m === S.m0 && c === S.c0) console.log('the first face: ' + boxes.map(b => b.n + ' points in x ' + b.x0.toFixed(2) + '..' + b.x1.toFixed(2) + ', y ' + b.y0.toFixed(2) + '..' + b.y1.toFixed(2)).join(' | ') + '; path of ' + core.path(ls).length + ' characters');
}
console.log(n + ' faces drawn; ' + bad + ' not four closed loops in their places');
console.log('the farthest any drawn point lies from the curve (first-order estimate): ' + worst.toFixed(5) + ' of a unit (a grid square is ' + (2 * S.L / S.n) + ')');
process.exit(bad ? 1 : 0);
