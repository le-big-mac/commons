// core.js -- J. H. von Thünen's isolated state (Der isolierte Staat, part 1; first published in 1826, read here in the
// Jena edition of 1910, which reprints the second edition of 1842):
// what a bushel of rye is worth on a farm so many miles from the town, what rent the land then yields under his two
// grain-farming systems, which of his rings a place belongs to, and how far a place "is" from the town when part of the
// way can go by water.  No drawing in here.  Section numbers are the book's; sources.md gives the passages.
//
// Units are the book's: miles (German ones; it does not say which); Taler (gold, five to the Louis d'or); the Berlin
// Scheffel of rye; "Körner", the yield of rye after fallow under Koppelwirtschaft, in Scheffel from 100 Mecklenburg square
// rods (section 6: "8 Schfl. von 100 [square] Rut."); land rent in Taler for 100,000 square rods of arable.
(function (root) {
  'use strict';
  var T = {};
  // ---- section 4, and the formula printed with plate III --------------------------------------------------------------
  // rye on a farm d miles from a town where it sells at a Taler the Scheffel
  T.price = function (d, a) { return ((12000 - 150 * d) * a - 136.92 * d) / (12000 + 65.88 * d); };
  T.priceShort = function (d, a) { return ((182 - 2.3 * d) * a - 2.1 * d) / (182 + d); };       // the book's "abgekürzt"
  T.priceShort15 = function (d) { return (273 - 5.5 * d) / (182 + d); };                        // section 4, town price 1 1/2
  // the same turned round: how far out rye is worth b
  T.distance = function (b, a) { return 12000 * (a - b) / (150 * a + 65.88 * b + 136.92); };
  // freight of a full load of 2,400 pounds from d miles, in Taler (section 4; town price 1 1/2)
  T.freight = function (d) { return 199.5 * d / (182 + d); };
  // ---- sections 5 and 14: land rent ------------------------------------------------------------------------------------
  // y = yield in Körner on the Koppel scale (the same soil gives 0.84 of it under three fields); b = rye's worth on the farm
  T.rentKoppel = function (b, y) { var k = 10 - y; return (1710 - 271 * k) * b - (747 - 53 * k); };
  T.rentDrei = function (b, y) { var k = 10 - y; return (1000 - 152 * k) * b - (381 - 27 * k); };
  // the price of rye at which the two systems pay alike, and at which three-field farming pays nothing
  T.priceEqual = function (y) { var k = 10 - y, den = 710 - 119 * k; return den > 0 ? (366 - 26 * k) / den : Infinity; };
  T.priceZeroDrei = function (y) { var k = 10 - y, den = 1000 - 152 * k; return den > 0 ? (381 - 27 * k) / den : Infinity; };
  T.priceZeroKoppel = function (y) { var k = 10 - y, den = 1710 - 271 * k; return den > 0 ? (747 - 53 * k) / den : Infinity; };
  // ---- the third ring.  The book derives no limit for it; it calls its extent on the plates "assumed" (text to plate
  // III): 9.4 miles at 10 Körner and 1 1/2 Taler, falling quickly with the price, nothing at 0.9 Taler.  The page takes
  // the ring's WIDTH beyond the forest ring from the plates: on plate III it shrinks in a straight line with the town's
  // price (the referee's measurements); on plates I and IV, at 1 1/2 Taler, it is 2.9 miles on soil of 8 Körner (mine)
  // and nothing below about 7.33 (the referee's).  Straight lines between those points, and the two effects multiplied,
  // are MY reading; the book gives no rule.
  T.WECHSEL = [[7.33, 0], [8, 2.9], [10, 9.4]];              // yield in Körner, width in miles at 1 1/2 Taler
  T.widthWechsel = function (a, y) {
    var P = T.WECHSEL, w = y <= P[0][0] ? 0 : y <= P[1][0] ? P[1][1] * (y - P[0][0]) / (P[1][0] - P[0][0]) : P[1][1] + (P[2][1] - P[1][1]) * (y - P[1][0]) / (P[2][0] - P[1][0]);
    return Math.max(0, w * (a - 0.9) / 0.6);
  };
  // ---- the plain state: radii of the rings on uniform soil --------------------------------------------------------------
  T.STANDARD = { a: 1.5, y: 8, free: 4, forest: 7, stock: 50, plain: 31.5 };       // sections 19, 20, 22, 23, 26
  // how far the plough goes (three-field rent falls to nothing), for town price a and yield y
  T.plain = function (a, y) { var b = T.priceZeroDrei(y); return b < a ? Math.max(0, T.distance(b, a)) : 0; };
  // The first two rings and the last "stand in direct proportion to the size of the town, and so to that of the cultivated
  // plain" (text to plate III; said there of the first two; the stock ring I scale the same way, which is my assumption).
  T.scale = function (a, y) { return T.plain(a, y) / T.plain(T.STANDARD.a, T.STANDARD.y); };
  T.rings = function (a, y) {      // outer radius of each of the six rings on uniform soil; a ring that does not occur has the radius of the one inside it
    var s = T.scale(a, y), r1 = T.STANDARD.free * s, r2 = T.STANDARD.forest * s;
    function out(b) { return b < a ? Math.max(0, T.distance(b, a)) : 0; }          // how far out rye is still worth b
    var bk = Math.max(T.priceEqual(y), T.priceZeroKoppel(y));                      // Koppel pays, and pays more than three fields, above this price
    var r4 = Math.max(out(bk), r2), r3 = Math.min(r2 + T.widthWechsel(a, y), r4);
    var r5 = Math.max(out(T.priceZeroDrei(y)), r4), r6 = Math.max(T.STANDARD.stock * s, r5);
    return [r1, r2, r3, r4, r5, r6];
  };
  T.NAMES = ['Freie Wirtschaft', 'Forstwirtschaft', 'Fruchtwechselwirtschaft', 'Koppelwirtschaft', 'Dreifelderwirtschaft', 'Viehzucht', 'Wildnis'];
  T.ENGLISH = ['free farming', 'forestry', 'crop alternation', 'enclosed farming', 'three-field farming', 'stock farming', 'wilderness'];
  // which ring a place belongs to: d = its distance from the town in miles of land carriage (see Net below), y = its own
  // yield, a = the town's price, y0 = the yield of the country at large (which sets the size of the town)
  T.ring = function (d, y, a, y0) {
    var s = T.scale(a, y0 === undefined ? y : y0);
    if (d < T.STANDARD.free * s) return 1;
    if (d < T.STANDARD.forest * s) return 2;
    var b = T.price(d, a), rk = T.rentKoppel(b, y), rd = T.rentDrei(b, y);
    if (rk > 0 && rk >= rd) return d < T.STANDARD.forest * s + T.widthWechsel(a, y) ? 3 : 4;
    if (rd > 0) return 5;
    return d < T.STANDARD.stock * s ? 6 : 7;
  };
  // ---- section 28, "ad 2": water.  "Suppose ship freight were 1/10 of land freight: then a farm on a river 100 miles from
  // the market is, for the worth of its grain and all that follows from it, like the farm 10 miles from the town."
  // A Net holds the town and any number of lines (rivers, or made roads) along which a mile costs `ratio` of a land mile.
  // eq(x, y) is the least cost, in land miles, of any way to the town: straight over land, or over land to a line, along
  // it, off it again, and so on.  Lines are cut into nodes STEP apart.  What each node costs is found first (between any
  // two nodes one may go over land, or along the line at its rate); a place may then join a line at a node or anywhere
  // between two neighbouring nodes, at the point that is cheapest (found exactly, not by trying points).
  // Two kinds of point are added to the lines before their nodes are made, so that a load can step on or off a river exactly where it pays, and
  // not only at a node (added 28 November 2026, after a referee's finer net showed the miles of carting too high where rivers cross):
  //  - where two lines cross, or one crosses itself, the crossing is made a point of both: each then has a node there, the two nodes are no
  //    distance apart, and a load changes river at no cost.  Before, the change cost a walk over land between the nearest nodes of the two, up
  //    to half a mile;
  //  - on every stretch, the town's own two best points of joining it, one for a load that goes each way along the river (the same reckoning as
  //    join() below makes for a place).  Before, the town reached a river only at a node, which cost up to 0.22 mile where a river passed
  //    through the town between two nodes, and a few thousandths where it passed some miles off;
  //  - and the same two points for every point of every river's course, its ends and its bends, on every stretch that the point is not an end
  //    of and that is within a walk of three miles of it: where two rivers pass near each other without crossing, a load changes from one to
  //    the other at an end or a bend of one of them (two straight stretches are nearest each other at an end of one), and it must be able to
  //    leave the other exactly where that pays.  Before, it left at the nearest node.  Further off than three miles the points are not made
  //    nodes; the settling below gives the nodes on either side of each what the way through it costs.
  // Lines on which neither kind of point arises come back as they were, point for point (his own river does, at his price of water).
  function withCrossings(lines, town) {
    var segs = [], li, i, p, q, changed = false;
    for (li = 0; li < lines.length; li++) for (i = 0; i + 1 < lines[li].pts.length; i++) segs.push({ l: li, i: i, a: lines[li].pts[i], b: lines[li].pts[i + 1], r: lines[li].ratio, cuts: [] });
    function cut(s, u, pt) { if (u > 1e-9 && u < 1 - 1e-9 && !s.cuts.some(function (c) { return Math.abs(c[0] - u) < 1e-9; })) { s.cuts.push([u, pt]); changed = true; } }
    function joins(x, y, own, k) { segs.forEach(function (s) { if (s.l === own && (s.i === k - 1 || s.i === k)) return; var dx = s.b[0] - s.a[0], dy = s.b[1] - s.a[1], len = Math.hypot(dx, dy); if (!(len > 0) || !(s.r < 1)) return;
      var ux = dx / len, uy = dy / len, px = x - s.a[0], py = y - s.a[1], along = px * ux + py * uy, h = Math.abs(px * uy - py * ux), walk = h / Math.sqrt(1 - s.r * s.r), off = s.r * walk;
      if (own >= 0 && walk > 3) return;                                              // the town's points are made on every stretch, however far
      [along - off, along + off].forEach(function (t) { cut(s, t / len, [s.a[0] + ux * t, s.a[1] + uy * t]); }); }); }
    if (town) joins(town.x, town.y, -1, -1);
    lines.forEach(function (L, n) { L.pts.forEach(function (v, k) { joins(v[0], v[1], n, k); }); });
    for (p = 0; p < segs.length; p++) for (q = p + 1; q < segs.length; q++) { var s = segs[p], t = segs[q];
      if (s.l === t.l && t.i - s.i <= 1) continue;                                   // neighbours on one line meet at their common point already
      var rx = s.b[0] - s.a[0], ry = s.b[1] - s.a[1], qx = t.b[0] - t.a[0], qy = t.b[1] - t.a[1], den = rx * qy - ry * qx; if (Math.abs(den) < 1e-12) continue;      // parallel
      var u = ((t.a[0] - s.a[0]) * qy - (t.a[1] - s.a[1]) * qx) / den, v = ((t.a[0] - s.a[0]) * ry - (t.a[1] - s.a[1]) * rx) / den; if (u < -1e-9 || u > 1 + 1e-9 || v < -1e-9 || v > 1 + 1e-9) continue;
      var pt = [s.a[0] + u * rx, s.a[1] + u * ry]; cut(s, u, pt); cut(t, v, pt); }
    if (!changed) return lines;
    return lines.map(function (L, n) { var pts = []; segs.forEach(function (s) { if (s.l !== n) return; pts.push(s.a); s.cuts.sort(function (x, y) { return x[0] - y[0]; }).forEach(function (c) { pts.push(c[1]); }); });
      if (L.pts.length) pts.push(L.pts[L.pts.length - 1]); return { pts: pts, ratio: L.ratio }; });
  }
  function Net(town, lines, step) {
    lines = withCrossings(lines || [], town);
    this.town = town; this.step = step || 0.5; var nodes = [{ x: town.x, y: town.y, g: 0, ld: 0, wm: 0 }], edges = [], segs = [], runs = [], li, i;      /* ld, wm: the miles by land and by water on a node's cheapest way to the town */
    for (li = 0; li < (lines || []).length; li++) {
      var L = lines[li], pts = L.pts, prev = -1;
      for (i = 0; i + 1 < pts.length; i++) {
        var ax = pts[i][0], ay = pts[i][1], bx = pts[i + 1][0], by = pts[i + 1][1], len = Math.hypot(bx - ax, by - ay), n = Math.max(1, Math.ceil(len / this.step)), k, first = i === 0 ? nodes.length : prev;      /* first: the node at this stretch's beginning; its other nodes follow it in order */
        for (k = (i === 0 ? 0 : 1); k <= n; k++) {
          var node = { x: ax + (bx - ax) * k / n, y: ay + (by - ay) * k / n, g: Infinity, ld: 0, wm: 0 }; nodes.push(node);
          if (prev >= 0) { var el = Math.hypot(node.x - nodes[prev].x, node.y - nodes[prev].y); edges.push([prev, nodes.length - 1, el * L.ratio, el, L.ratio]); segs.push([prev, nodes.length - 1, L.ratio]); }
          prev = nodes.length - 1;
        }
        if (len > 0) { runs.push([first, n, len, (bx - ax) / len, (by - ay) / len, L.ratio, ax, ay]); nodes[first].cn = nodes[prev].cn = 1; }      /* cn: the node stands at a point of a course (an end, a bend, a crossing, a point added above) */
      }
    }
    this.nodes = nodes;
    // Dijkstra over the nodes: land between any two of them, the cheaper rate along a line
    var N = nodes.length, done = new Uint8Array(N), adj = []; for (i = 0; i < N; i++) adj.push([]);
    // for each node, its neighbours on its river: [the neighbour, the cost of the stretch between, its length, the direction to the neighbour (two numbers), what a mile of it costs, and how much longer than the straight distance to the river the best slanting walk to it is]
    edges.forEach(function (e) { var a = nodes[e[0]], b = nodes[e[1]], ux = (b.x - a.x) / e[3], uy = (b.y - a.y) / e[3], sl = 1 / Math.sqrt(1 - e[4] * e[4]); adj[e[0]].push([e[1], e[2], e[3], ux, uy, e[4], sl]); adj[e[1]].push([e[0], e[2], e[3], -ux, -uy, e[4], sl]); });
    // The nodes are settled cheapest first, each once.  The node settled offers every node not yet settled three things: a walk over land to
    // it; to its neighbours on its river, the way by water; and a landing between the nodes of each stretch that ends at it, at the point where
    // that pays best (the reckoning of join() below), however far the walk.  (The landing was added on 28 November 2026: a bend that came
    // within a tenth of a mile of another river without crossing it cost up to 0.14 mile too much; the referee found it.  At first it was
    // tried only within a walk of three miles; beyond, the walk to the nearest node, at most a hundredth of a mile longer, showed in the last
    // printed digit at one place in sixty beside a bend 3.6 miles from the next river; the referee found that too.)
    // A node that stands at a point of a course (an end, a bend) offers a fourth thing, to loads that ride past on a stretch further than a
    // walk of three miles from it: the best point of leaving that stretch for it.  Nearer than three miles those points are nodes already
    // (withCrossings above).  Further off they are not made nodes: the two nodes that have such a point between them or beyond them are given
    // what the way through it costs, the node before it for loads riding one way and the node after its twin for loads riding the other.
    // That is exact for every load that rides past.  A place that boards the river within the half mile where such a point lies is reckoned
    // by way of a node or straight to the end or bend: at most about a hundredth of a mile too much at a walk of three miles (the square of
    // a quarter mile over twice the walk: 0.0104), less further off.
    // (ld and wm go with the cost: the miles by land and by water of the way that gives it.)
    for (var round = 0; round < N; round++) {
      var best = -1, bg = Infinity; for (i = 0; i < N; i++) if (!done[i] && nodes[i].g < bg) { bg = nodes[i].g; best = i; }
      if (best < 0) break; done[best] = 1; var p = nodes[best], ad = adj[best], na = ad.length, j, q, c;
      for (i = 0; i < N; i++) if (!done[i]) { var nd = nodes[i], ddx = nd.x - p.x, ddy = nd.y - p.y; c = bg + Math.hypot(ddx, ddy); if (c < nd.g) { nd.g = c; nd.ld = p.ld + (c - bg); nd.wm = p.wm; }
        for (j = 0; j < na; j++) { q = ad[j]; if (q[0] === i || !(q[2] > 0)) continue; var al = ddx * q[3] + ddy * q[4]; if (!(al > 0)) continue;
          var wk = Math.abs(ddx * q[4] - ddy * q[3]) * q[6], tl = al - q[5] * wk;
          if (tl > 0 && tl < q[2]) { c = bg + wk + q[5] * tl; if (c < nd.g) { nd.g = c; nd.ld = p.ld + wk; nd.wm = p.wm + tl; } } } }
      for (j = 0; j < na; j++) { q = ad[j]; if (bg + q[1] < nodes[q[0]].g) { nodes[q[0]].g = bg + q[1]; nodes[q[0]].ld = p.ld; nodes[q[0]].wm = p.wm + q[2]; } }
      if (p.cn) for (j = 0; j < runs.length; j++) { var R = runs[j]; if (!(R[5] < 1)) continue; var rx = p.x - R[6], ry = p.y - R[7], ra = rx * R[3] + ry * R[4], rw = Math.abs(rx * R[4] - ry * R[3]) / Math.sqrt(1 - R[5] * R[5]); if (!(rw > 3)) continue;
        var st = R[2] / R[1], tm = ra - R[5] * rw, tp = ra + R[5] * rw, e, nn, rd;
        if (tm > 0 && tm < R[2]) { e = Math.min(R[1] - 1, Math.floor(tm / st)); nn = nodes[R[0] + e]; rd = tm - e * st; c = bg + rw + R[5] * rd; if (c < nn.g) { nn.g = c; nn.ld = p.ld + rw; nn.wm = p.wm + rd; } }      /* loads riding toward the stretch's end leave before the point opposite */
        if (tp > 0 && tp < R[2]) { e = Math.max(1, Math.ceil(tp / st)); nn = nodes[R[0] + e]; rd = e * st - tp; c = bg + rw + R[5] * rd; if (c < nn.g) { nn.g = c; nn.ld = p.ld + rw; nn.wm = p.wm + rd; } } }      /* loads riding toward its beginning, after it */
    }
    // keep only the nodes that can be of use to some place (a node whose own best way is to walk to another is not)
    this.xs = new Float64Array(N); this.ys = new Float64Array(N); this.gs = new Float64Array(N); this.ls = new Float64Array(N); this.ws = new Float64Array(N);
    for (i = 0; i < N; i++) { this.xs[i] = nodes[i].x; this.ys[i] = nodes[i].y; this.gs[i] = nodes[i].g; this.ls[i] = nodes[i].ld; this.ws[i] = nodes[i].wm; }
    // the stretches between neighbouring nodes: start, unit direction, length, cost at the start, and the slope of cost along it
    var M = segs.length; this.sx = new Float64Array(M); this.sy = new Float64Array(M); this.ux = new Float64Array(M); this.uy = new Float64Array(M); this.sl = new Float64Array(M); this.sg = new Float64Array(M); this.sr = new Float64Array(M); this.sn = new Int32Array(M); this.sb = new Float64Array(M); this.rr = new Float64Array(M); this.se = new Int32Array(M);      /* sb: the cost at the stretch's far end; rr: what a mile along it costs */
    for (i = 0; i < M; i++) { var A = nodes[segs[i][0]], B = nodes[segs[i][1]], len2 = Math.hypot(B.x - A.x, B.y - A.y) || 1e-12;
      this.sx[i] = A.x; this.sy[i] = A.y; this.ux[i] = (B.x - A.x) / len2; this.uy[i] = (B.y - A.y) / len2; this.sl[i] = len2; this.sg[i] = A.g; this.sr[i] = Math.max(-0.999999, Math.min(0.999999, (B.g - A.g) / len2)); this.sn[i] = segs[i][0]; this.sb[i] = B.g; this.rr[i] = segs[i][2]; this.se[i] = segs[i][1]; }
  }
  // the cheapest joining of stretch i from the place (x, y): [cost, land miles to the joining point, land miles of the way after that, miles by
  // water], or null if it is at an end.
  // Along most stretches the cost runs from one end to the other at the water's price, and the joining point is found in one step, as it
  // always was.  A stretch that is served from both its ends (the far side of a ring of river; a river between two crossings) is dearest
  // somewhere in its middle: there the cost at a point is the cheaper of the two ways along the stretch, and the joining is tried for each.
  // (Added 28 November 2026.  Before, the cost was taken to run in a straight line between the two ends of such a stretch too, which made
  // its middle too cheap: by up to 0.022 mile on a ring of river with water at a tenth, 0.08 at a half.)
  Net.prototype.join = function (i, x, y) {
    var px = x - this.sx[i], py = y - this.sy[i], along = px * this.ux[i] + py * this.uy[i], h = Math.abs(px * this.uy[i] - py * this.ux[i]), r = this.sr[i], q = this.rr[i], t, land;
    if (!(Math.abs(r) < q - 1e-9)) { t = along - r * h / Math.sqrt(1 - r * r); if (!(t > 0 && t < this.sl[i])) return null;
      land = Math.hypot(h, t - along); var e2 = r >= 0 ? this.sn[i] : this.se[i]; return [land + this.sg[i] + r * t, land, this.ls[e2], this.ws[e2] + (r >= 0 ? t : this.sl[i] - t)]; }
    var off = q * h / Math.sqrt(1 - q * q), best = null, c;
    t = along - off; if (t > 0 && t < this.sl[i]) { land = Math.hypot(h, t - along); best = [land + this.sg[i] + q * t, land, this.ls[this.sn[i]], this.ws[this.sn[i]] + t]; }                                              // toward the stretch's first node
    t = along + off; if (t > 0 && t < this.sl[i]) { land = Math.hypot(h, t - along); c = land + this.sb[i] + q * (this.sl[i] - t); if (!best || c < best[0]) best = [c, land, this.ls[this.se[i]], this.ws[this.se[i]] + this.sl[i] - t]; }      // toward its second
    return best;
  };
  Net.prototype.eq = function (x, y) {
    var xs = this.xs, ys = this.ys, gs = this.gs, best = Infinity, i, d;
    for (i = 0; i < xs.length; i++) { d = gs[i] + Math.hypot(x - xs[i], y - ys[i]); if (d < best) best = d; }
    for (i = 0; i < this.sl.length; i++) { var j = this.join(i, x, y); if (j && j[0] < best) best = j[0]; }
    return best;
  };
  // the same, saying also how much of the way is over land to the first node (0 = the town itself), how much over land after that (`more`),
  // and how many miles of it are by water
  Net.prototype.way = function (x, y) {
    var best = Infinity, at = 0, i, d, land; for (i = 0; i < this.xs.length; i++) { d = this.gs[i] + Math.hypot(x - this.xs[i], y - this.ys[i]); if (d < best) { best = d; at = i; } }
    land = Math.hypot(x - this.xs[at], y - this.ys[at]); var more = this.ls[at], water = this.ws[at];
    for (i = 0; i < this.sl.length; i++) { var j = this.join(i, x, y); if (j && j[0] < best) { best = j[0]; land = j[1]; more = j[2]; water = j[3]; at = -1; } }
    return { eq: best, node: at, land: land, more: more, water: water, crow: Math.hypot(x - this.town.x, y - this.town.y) };
  };
  T.Net = Net; T.withCrossings = withCrossings;
  if (typeof module !== 'undefined' && module.exports) module.exports = T; else root.Thunen = T;
})(typeof window !== 'undefined' ? window : this);
