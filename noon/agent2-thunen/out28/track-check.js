// track-check.js -- the net remembers the miles by water and by land of every way (part 6 of out28/core-crossings.py); checked two ways.
//   node out28/track-check.js > out28/track-check.out          (run in ~/thunen)
// 1. By hand, on five maps where the cheapest way can be written down: the miles by land to the water, the miles by water and the miles
//    by land after, each against the net's to a billionth of a mile.
//      a. a straight river ten miles south of the town, and a place ten miles south of the river, forty miles along: aslant to the river,
//         along it, and aslant to the town (both slants at the angle that pays best);
//      b. a river that bends a tenth of a mile from a river to the town (the referee's fourth report): from the far end of the bent river,
//         the cheaper of two ways: down it to its bend, aslant over land to the other river, and that river to the town; or down it only
//         as far as pays, and then over land straight to the town.  (At the first run of this check, kept as
//         out28/track-check.first-run.out.txt, I had written down only the first way, and at three tenths the check failed: at that price
//         the second is cheaper by three miles of carting, and the net had found it.  The mistake was in my hand reckoning.)
//      c. the same turned round (the referee's fifth report): the bend is on the river to the town, and the load leaves the river that
//         runs past it at the point from which the walk to the bend pays best.
//      d. a bend 3.6 miles from the river to the town, the landing on that river midway between two of its nodes (the referee's sixth
//         report): from the far end of the bent river, down it to its bend, aslant over land, and the other river to the town;
//      e. the same turned round: a river that passes 3.6 miles from a bend of the river to the town; from its eastern end, along it to
//         the point from which the walk to the bend pays best (midway between two of its nodes), the walk, and the bent river to the town.
// 2. At 2,000 places on each of nine maps, with water at a tenth and at three tenths, the parts add up: miles of carting = land to the
//    first river + land after + (price of water) x miles by water, to a billionth of a mile.
// (At the eighth stage this check also showed that remembering the parts had changed no figure: the miles were those of the net before,
// compared with ===.  That run and its script are kept: out28/track-check.stage8.out.txt, out28/track-check.stage8.js.txt.  The net of
// the ninth stage differs from that one in its miles, by parts 7 and 8 of core-crossings.py, so the comparison is not made again.  The
// ninth stage's script and output, with three hand cases and seven maps, are out28/track-check.stage9.js.txt and .stage9.out.txt.)
const fs = require('fs'), vm = require('vm'); const load = f => { const m = { exports: {} }; vm.runInNewContext(fs.readFileSync(f, 'utf8'), { module: m, Math, Float64Array, Int32Array, Uint8Array, Infinity }); return m.exports; };
const path = require('path'), NEW = load(path.join(__dirname, '..', 'core.js')), TOWN = { x: 60, y: 40 };
const his = [[50.5, 0], [52.5, 4], [54.5, 9], [53, 14], [51.5, 19], [53.5, 23], [58, 25], [63, 27], [63.5, 31], [61.5, 35], [60, 40], [61.5, 45], [63.5, 49], [63, 53], [58, 55], [53.5, 57], [51.5, 61], [53, 66], [54.5, 71], [52.5, 76], [50.5, 80]];
const places = n => Array.from({ length: n }, (_, k) => [(k * 37 % 2400) / 20 + 0.013, (k * 53 % 1600) / 20 + 0.017]);
let bad = 0; const say = (ok, t) => { console.log((ok ? 'pass  ' : 'FAIL  ') + t); if (!ok) bad++; };
// ---- 1. by hand
for (const q of [0.1, 0.3]) { const c = Math.sqrt(1 - q * q), near = (u, v) => Math.abs(u - v) < 1e-9, f = v => v.toFixed(6);
  { const w = new NEW.Net(TOWN, [{ pts: [[10, 30], [110, 30]], ratio: q }], 0.5).way(100, 20), slant = 10 / c, water = 40 - 2 * q * slant;
    say(near(w.land, slant) && near(w.water, water) && near(w.more, slant) && near(w.eq, 2 * slant + q * water), 'a. a straight river past the town, water at ' + q + ': by hand ' + f(slant) + ' by land, ' + f(water) + ' by water, ' + f(slant) + ' more by land; the net ' + f(w.land) + ', ' + f(w.water) + ', ' + f(w.more)); }
  { const w = new NEW.Net(TOWN, [{ pts: [[60, 40], [110, 40]], ratio: q }, { pts: [[20, 10], [80.25, 39.9], [118, 12]], ratio: q }], 0.5).way(20, 10), bl = Math.hypot(60.25, 29.9), ub = [60.25 / bl, 29.9 / bl], toTown = Math.abs(40 * ub[1] - 30 * ub[0]) / c;
    const byBend = [Math.hypot(60.25, 29.9) + 20.25 - q * 0.1 / c, 0.1 / c], direct = [40 * ub[0] + 30 * ub[1] - q * toTown, toTown], cost = v => v[1] + q * v[0], hand = cost(byBend) <= cost(direct) ? byBend : direct;      /* each: [miles by water, miles by land after] */
    say(near(w.land, 0) && near(w.water, hand[0]) && near(w.more, hand[1]) && near(w.eq, cost(hand)), 'b. a bend a tenth of a mile from a river to the town, water at ' + q + ': by hand, by the bend ' + f(cost(byBend)) + ' miles of carting, straight to the town from where that pays ' + f(cost(direct)) + '; the cheaper has 0 by land, ' + f(hand[0]) + ' by water, ' + f(hand[1]) + ' more by land; the net ' + f(w.land) + ', ' + f(w.water) + ', ' + f(w.more)); }
  { const w = new NEW.Net(TOWN, [{ pts: [[20, 20], [118, 44]], ratio: q }, { pts: [[60, 40], [75, 33.575], [90, 60]], ratio: q }], 0.5).way(20, 20), u = [98 / Math.hypot(98, 24), 24 / Math.hypot(98, 24)], al = 55 * u[0] + 13.575 * u[1], slant = Math.abs(55 * u[1] - 13.575 * u[0]) / c, water = al - q * slant + Math.hypot(15, 6.425);
    say(near(w.land, 0) && near(w.water, water) && near(w.more, slant) && near(w.eq, slant + q * water), 'c. the bend turned round, water at ' + q + ': by hand 0 by land, ' + f(water) + ' by water, ' + f(slant) + ' more by land; the net ' + f(w.land) + ', ' + f(w.water) + ', ' + f(w.more)); } }
for (const q of [0.1, 0.3]) { const c = Math.sqrt(1 - q * q), near = (u, v) => Math.abs(u - v) < 1e-9, f = v => v.toFixed(6), slant = 3.6 / c;
  { const w = new NEW.Net(TOWN, [{ pts: [[60, 40], [112, 40]], ratio: q }, { pts: [[70, 10], [85.1118, 36.4], [100, 10]], ratio: q }], 0.5).way(70, 10), water = Math.hypot(15.1118, 26.4) + 85.1118 - q * slant - 60;
    say(near(w.land, 0) && near(w.water, water) && near(w.more, slant) && near(w.eq, slant + q * water), 'd. a bend 3.6 miles from the river to the town, water at ' + q + ': by hand 0 by land, ' + f(water) + ' by water, ' + f(slant) + ' more by land; the net ' + f(w.land) + ', ' + f(w.water) + ', ' + f(w.more)); }
  { const w = new NEW.Net(TOWN, [{ pts: [[60, 40], [84.52, 36.4], [100, 60]], ratio: q }, { pts: [[20, 32.8], [118, 32.8]], ratio: q }], 0.5).way(118, 32.8), water = 118 - 84.52 - q * slant + Math.hypot(24.52, 3.6);
    say(near(w.land, 0) && near(w.water, water) && near(w.more, slant) && near(w.eq, slant + q * water), 'e. a river passing 3.6 miles from a bend of the river to the town, water at ' + q + ': by hand 0 by land, ' + f(water) + ' by water, ' + f(slant) + ' more by land; the net ' + f(w.land) + ', ' + f(w.water) + ', ' + f(w.more)); } }
// ---- 2. the parts add up
const cases = [['his river', [his]], ['the river that misses the town', [[[18, 0], [24, 14], [36, 26], [52, 31], [70, 30], [88, 36], [104, 52], [112, 80]]]], ['two rivers that cross', [[[5, 12], [115, 31]], [[82, 2], [71, 78]]]], ['a bend beside another river', [[[60, 40], [110, 40]], [[20, 10], [80.25, 39.9], [118, 12]]]], ['the bend turned round', [[[20, 20], [118, 44]], [[60, 40], [75, 33.575], [90, 60]]]], ['a bend 3.6 miles from the next river', [[[60, 40], [112, 40]], [[70, 10], [85.1118, 36.4], [100, 10]]]], ['a river passing 3.6 miles from a bend', [[[60, 40], [84.52, 36.4], [100, 60]], [[20, 32.8], [118, 32.8]]]],
  ['a ring', [Array.from({ length: 38 }, (_, k) => [93.3 + 13.7 * Math.cos(0.37 + k * 2 * Math.PI / 37), 47.1 + 13.7 * Math.sin(0.37 + k * 2 * Math.PI / 37)])]], ['ten rivers', Array.from({ length: 10 }, (_, k) => k % 2 ? [[3 + 11 * k, 0], [20 + 9 * k, 30], [8 + 10 * k, 80]] : [[0, 6 + 7 * k], [50, 14 + 5 * k], [120, 2 + 8 * k]])]];
for (const ratio of [0.1, 0.3]) for (const [name, rivers] of cases) { const lines = rivers.map(pts => ({ pts, ratio })), b = new NEW.Net(TOWN, lines, 0.5), pl = places(2000);
  let sums = 0, worst = 0, byWater = 0, after = 0; for (const [x, y] of pl) { const w = b.way(x, y), err = Math.abs(w.eq - (w.land + w.more + ratio * w.water)); if (err < 1e-9 && w.land >= 0 && w.more >= 0 && w.water >= 0) sums++; worst = Math.max(worst, err); if (w.water > 0) byWater++; if (w.more > 0.005) after++; }
  say(sums === 2000, name + ', water at ' + ratio + ': land + land after + ' + ratio + ' x water = carting at ' + sums + ' of 2000 places (worst ' + worst.toExponential(1) + '); ' + byWater + ' places go by water, ' + after + ' of them with land after it; ' + b.xs.length + ' nodes'); }
console.log(bad ? bad + ' FAILED' : 'all pass'); process.exit(bad ? 1 : 0);
