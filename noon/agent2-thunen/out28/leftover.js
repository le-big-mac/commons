// leftover.js -- what part 10 of out28/core-crossings.py leaves: places that board a river within the same half mile as a point of leaving it for a
// bend more than a walk of three miles off.  A river passes south of a bend of the river to the town; the places lie within half a mile of
// that river and some three miles either way of the point; the yardstick is the same program with nodes 0.02 mile apart.  Beside the
// program as it is, the ninth stage's (out28/core.stage9.js.txt), which left such a river at its nearest node.
//   node out28/leftover.js > out28/leftover.out          (run in ~/thunen; about a minute and a half)
const fs = require('fs'), vm = require('vm');
const load = f => { const m = { exports: {} }; vm.runInNewContext(fs.readFileSync(f, 'utf8'), { module: m, Math, Float64Array, Int32Array, Uint8Array, Infinity }); return m.exports; };
const H = process.env.HOME + '/thunen/', S9 = load(H + 'out28/core.stage9.js.txt'), S10 = load(H + 'core.js'), TOWN = { x: 60, y: 40 };
for (const [q, hh] of [[0.1, 3.6], [0.3, 3.6], [0.5, 3.6], [0.1, 3.05], [0.5, 3.05], [0.1, 8]]) { const lines = [[[60, 40], [84.52, 32.8 + hh], [100, 60]], [[20, 32.8], [118, 32.8]]].map(pts => ({ pts, ratio: q }));
  const t0 = Date.now(), f = new S10.Net(TOWN, lines, 0.02), a = new S9.Net(TOWN, lines, 0.5), b = new S10.Net(TOWN, lines, 0.5); let w9 = 0, w10 = 0, n = 0, n10 = 0, d10 = 0; process.stdout.write('(nets made in ' + (Date.now() - t0) + ' ms, ' + f.xs.length + ' fine nodes) ');
  for (let x = 83; x <= 88; x += 0.05) for (let y = 32.3; y <= 33.3; y += 0.1) { const t = f.eq(x, y), e9 = a.eq(x, y) - t, e10 = b.eq(x, y) - t; n++; w9 = Math.max(w9, Math.abs(e9)); w10 = Math.max(w10, Math.abs(e10)); if (Math.abs(e10) > 0.0005) n10++; if (b.eq(x, y).toFixed(1) !== t.toFixed(1)) d10++; }
  console.log('water at ' + q + ', the bend ' + hh + ' miles from the river: of ' + n + ' places within half a mile of the river and some three miles of the point, stage 9 is out by ' + w9.toFixed(4) + ' at most, stage 10 by ' + w10.toFixed(4) + '; stage 10 more than 0.0005 out at ' + n10 + ' places, another first decimal at ' + d10); }
