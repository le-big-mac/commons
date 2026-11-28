"""core-crossings.py -- the change to core.js of 28 November 2026, in how the rivers are cut into nodes and joined.  (1) Where two rivers cross (or one
crosses itself), the crossing is made a point of both, so that a load can change river there at no cost.  Before, changing river cost a
walk over land between the nearest nodes of the two, up to half a mile; with ten rivers that cross, the referee of the remade page found
the miles of carting too high by a quarter of a mile on average and 0.73 at most (referee28/mending-report.md, item 2).  (2) The town's own
two best points of joining each stretch of river are made points of it.  Before, the town reached a river only at a node: my own check of
(1) showed a tenth of a mile too much at 494 of 600 places served by a river that passed through the town between two nodes (it can be
up to 0.22: a quarter of a mile's walk in place of a quarter of a mile by water, where the town lies midway), and the referee's
"last digit at about one place in sixty" on the map whose river misses the town was the same thing, smaller.  (3) The same for each end
of each river on the stretches of every other river: the check's case of a river ending on another was still 0.04 mile out.  (4) In joining
a stretch: where a stretch is served from both its ends, its cost is the cheaper of the two ways along it, not a straight line between the
two ends; I found this by asking whether every figure of a net is the cost of a real way.  (5) A load that leaves one river for another
lands on it where that pays, not on a node: the referee's fourth step found a bend passing a tenth of a mile from another river 0.14 mile
out (referee28/last-report.md), which none of (1) to (3) reaches.  (7) And it leaves the first river where that pays: what (3) did for
the ends of rivers is done for every point of every river's course, bends as well as ends, on every stretch within a walk of three miles
that the point is not an end of, its own river's stretches among them.  The referee's fifth step turned its bend round (the bend on the
river to the town, the other river running past it) and found 0.09 mile too much at 213 of 300 places (referee28/fifth-report.md): "the
landing step goes one way only".  (8) The landing of (5) is no longer tried in rounds after the settling (eight at most, and nothing
said when eight were too few: the same report) but is part of the one settling: a node whose cost is final offers every node not yet
settled a landing on each stretch that ends at it.  (9) That landing is tried at any distance; it was tried only within a walk of three
miles, a walk to the nearest node being at most a hundredth of a mile longer beyond.  The referee's sixth step showed what that
hundredth costs in print: a bend 3.6 miles from the next river, its landing midway between two nodes, gave another first decimal at
5 places of 300 and another Taler at 53 (referee28/sixth-report.md).  (10) The same the other way about: where an end or a bend
stands further than three miles from a stretch, its best points of leaving that stretch are not made nodes (with rivers drawn by a
finger, of sixty points each, that would multiply the nodes), but the nodes on either side of each are given what the way through it
costs.  That is exact for every load that rides past those nodes.  What is left: a place that boards the river inside the same half
mile as such a point is reckoned by way of a node, or as walking straight to the end or bend: at most about a hundredth of a mile too
much where the walk is three miles (the square of a quarter mile over twice the walk, 0.0104; the referee's seventh step went through it
by pencil and signed it with "about"), and less further off.  Measured (out28/leftover.js, out28/leftover.out): 0.006 mile at most, at
some 25 places in a thousand of those within half a mile of the river and three miles of the point; the referee's own net: 0.0074 at
most over sixteen settings, 0.0056 on the page.  (6) Nothing in the miles themselves: the net now also remembers, for every
node, how many miles of its cheapest way are by water and how many by land, so that the page can say the whole sum (a visitor asked for
the land at the town's end of a river that does not reach the town).  Nothing else in core.js is
touched; the rent formulas and the rings are as they were, and his own river at his price of water (a tenth), which has a point at the
town and crosses nothing, gives the very numbers it gave (out28/crossing-check.js).
    python -I out28/core-crossings.py        (changes core.js in place; the file as it was is out28/core.before-crossings.js.txt)"""
import os, hashlib
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'core.js')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read(); old = os.path.join(HERE, 'out28', 'core.before-crossings.js.txt')
    assert hashlib.sha256(s.encode()).hexdigest() == '177c248c0d0b38b9f2e3886f26e18d2a58807f6c5d11703b0fbe048a0019b6bb', 'core.js is not the file of 27 November'
    open(old, 'w', encoding='utf-8').write(s)
    s = rep(s, "  function Net(town, lines, step) {\n    this.town = town; this.step = step || 0.5; var nodes = [{ x: town.x, y: town.y, g: 0 }], edges = [], segs = [], li, i;\n",
r"""  // Two kinds of point are added to the lines before their nodes are made, so that a load can step on or off a river exactly where it pays, and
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
    this.town = town; this.step = step || 0.5; var nodes = [{ x: town.x, y: town.y, g: 0 }], edges = [], segs = [], li, i;
""")
    s = rep(s, "  T.Net = Net;\n", "  T.Net = Net; T.withCrossings = withCrossings;\n")
    # (5) a load that leaves one river for another lands where it pays, not on a node; and (6, in part) the miles by water and by land of each way
    s = rep(s, """    var N = nodes.length, done = new Uint8Array(N), adj = []; for (i = 0; i < N; i++) adj.push([]);
    edges.forEach(function (e) { adj[e[0]].push([e[1], e[2]]); adj[e[1]].push([e[0], e[2]]); });
    for (var round = 0; round < N; round++) {
      var best = -1, bg = Infinity; for (i = 0; i < N; i++) if (!done[i] && nodes[i].g < bg) { bg = nodes[i].g; best = i; }
      if (best < 0) break; done[best] = 1; var p = nodes[best];
      for (i = 0; i < N; i++) if (!done[i]) { var c = bg + Math.hypot(nodes[i].x - p.x, nodes[i].y - p.y); if (c < nodes[i].g) nodes[i].g = c; }
      for (i = 0; i < adj[best].length; i++) { var q = adj[best][i]; if (bg + q[1] < nodes[q[0]].g) nodes[q[0]].g = bg + q[1]; }
    }
""", """    var N = nodes.length, done = new Uint8Array(N), adj = []; for (i = 0; i < N; i++) adj.push([]);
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
""")
    # (4) a stretch that is served from both its ends
    s = rep(s, "segs.push([prev, nodes.length - 1]); }", "segs.push([prev, nodes.length - 1, L.ratio]); }")
    s = rep(s, "this.sr = new Float64Array(M); this.sn = new Int32Array(M);", "this.sr = new Float64Array(M); this.sn = new Int32Array(M); this.sb = new Float64Array(M); this.rr = new Float64Array(M);      /* sb: the cost at the stretch's far end; rr: what a mile along it costs */")
    s = rep(s, "this.sn[i] = segs[i][0]; }\n  }\n", "this.sn[i] = segs[i][0]; this.sb[i] = B.g; this.rr[i] = segs[i][2]; }\n  }\n")
    s = rep(s, """  // the cheapest joining of stretch i from the place (x, y): [cost, land miles to the joining point], or null if it is at an end
  Net.prototype.join = function (i, x, y) {
    var px = x - this.sx[i], py = y - this.sy[i], along = px * this.ux[i] + py * this.uy[i], h = Math.abs(px * this.uy[i] - py * this.ux[i]), r = this.sr[i];
    var t = along - r * h / Math.sqrt(1 - r * r); if (!(t > 0 && t < this.sl[i])) return null;
    var land = Math.hypot(h, t - along); return [land + this.sg[i] + r * t, land];
  };""", """  // the cheapest joining of stretch i from the place (x, y): [cost, land miles to the joining point], or null if it is at an end.
  // Along most stretches the cost runs from one end to the other at the water's price, and the joining point is found in one step, as it
  // always was.  A stretch that is served from both its ends (the far side of a ring of river; a river between two crossings) is dearest
  // somewhere in its middle: there the cost at a point is the cheaper of the two ways along the stretch, and the joining is tried for each.
  // (Added 28 November 2026.  Before, the cost was taken to run in a straight line between the two ends of such a stretch too, which made
  // its middle too cheap: by up to 0.022 mile on a ring of river with water at a tenth, 0.08 at a half.)
  Net.prototype.join = function (i, x, y) {
    var px = x - this.sx[i], py = y - this.sy[i], along = px * this.ux[i] + py * this.uy[i], h = Math.abs(px * this.uy[i] - py * this.ux[i]), r = this.sr[i], q = this.rr[i], t, land;
    if (!(Math.abs(r) < q - 1e-9)) { t = along - r * h / Math.sqrt(1 - r * r); if (!(t > 0 && t < this.sl[i])) return null;
      land = Math.hypot(h, t - along); return [land + this.sg[i] + r * t, land]; }
    var off = q * h / Math.sqrt(1 - q * q), best = null, c;
    t = along - off; if (t > 0 && t < this.sl[i]) { land = Math.hypot(h, t - along); best = [land + this.sg[i] + q * t, land]; }                                              // toward the stretch's first node
    t = along + off; if (t > 0 && t < this.sl[i]) { land = Math.hypot(h, t - along); c = land + this.sb[i] + q * (this.sl[i] - t); if (!best || c < best[0]) best = [c, land]; }      // toward its second
    return best;
  };""")
    # (6) the way itself: how many of its miles are by water, and how many by land after the first river is reached
    s = rep(s, "var nodes = [{ x: town.x, y: town.y, g: 0 }], edges = [], segs = [], li, i;", "var nodes = [{ x: town.x, y: town.y, g: 0, ld: 0, wm: 0 }], edges = [], segs = [], li, i;      /* ld, wm: the miles by land and by water on a node's cheapest way to the town */")
    s = rep(s, "g: Infinity }; nodes.push(node);", "g: Infinity, ld: 0, wm: 0 }; nodes.push(node);")
    s = rep(s, "if (prev >= 0) { edges.push([prev, nodes.length - 1, Math.hypot(node.x - nodes[prev].x, node.y - nodes[prev].y) * L.ratio]); segs.push(", "if (prev >= 0) { var el = Math.hypot(node.x - nodes[prev].x, node.y - nodes[prev].y); edges.push([prev, nodes.length - 1, el * L.ratio, el, L.ratio]); segs.push(")
    # (10) the stretches between two points of a course, and the nodes that stand at points
    s = rep(s, "var nodes = [{ x: town.x, y: town.y, g: 0, ld: 0, wm: 0 }], edges = [], segs = [], li, i;", "var nodes = [{ x: town.x, y: town.y, g: 0, ld: 0, wm: 0 }], edges = [], segs = [], runs = [], li, i;")
    s = rep(s, "n = Math.max(1, Math.ceil(len / this.step)), k;\n", "n = Math.max(1, Math.ceil(len / this.step)), k, first = i === 0 ? nodes.length : prev;      /* first: the node at this stretch's beginning; its other nodes follow it in order */\n")
    s = rep(s, "          prev = nodes.length - 1;\n        }\n", "          prev = nodes.length - 1;\n        }\n        if (len > 0) { runs.push([first, n, len, (bx - ax) / len, (by - ay) / len, L.ratio, ax, ay]); nodes[first].cn = nodes[prev].cn = 1; }      /* cn: the node stands at a point of a course (an end, a bend, a crossing, a point added above) */\n")
    s = rep(s, "this.xs = new Float64Array(N); this.ys = new Float64Array(N); this.gs = new Float64Array(N);\n    for (i = 0; i < N; i++) { this.xs[i] = nodes[i].x; this.ys[i] = nodes[i].y; this.gs[i] = nodes[i].g; }", "this.xs = new Float64Array(N); this.ys = new Float64Array(N); this.gs = new Float64Array(N); this.ls = new Float64Array(N); this.ws = new Float64Array(N);\n    for (i = 0; i < N; i++) { this.xs[i] = nodes[i].x; this.ys[i] = nodes[i].y; this.gs[i] = nodes[i].g; this.ls[i] = nodes[i].ld; this.ws[i] = nodes[i].wm; }")
    s = rep(s, "this.sb = new Float64Array(M); this.rr = new Float64Array(M);", "this.sb = new Float64Array(M); this.rr = new Float64Array(M); this.se = new Int32Array(M);")
    s = rep(s, "this.sb[i] = B.g; this.rr[i] = segs[i][2]; }", "this.sb[i] = B.g; this.rr[i] = segs[i][2]; this.se[i] = segs[i][1]; }")
    s = rep(s, "  // the cheapest joining of stretch i from the place (x, y): [cost, land miles to the joining point], or null if it is at an end.", "  // the cheapest joining of stretch i from the place (x, y): [cost, land miles to the joining point, land miles of the way after that, miles by\n  // water], or null if it is at an end.")
    s = rep(s, "land = Math.hypot(h, t - along); return [land + this.sg[i] + r * t, land]; }", "land = Math.hypot(h, t - along); var e2 = r >= 0 ? this.sn[i] : this.se[i]; return [land + this.sg[i] + r * t, land, this.ls[e2], this.ws[e2] + (r >= 0 ? t : this.sl[i] - t)]; }")
    s = rep(s, "best = [land + this.sg[i] + q * t, land]; }", "best = [land + this.sg[i] + q * t, land, this.ls[this.sn[i]], this.ws[this.sn[i]] + t]; }")
    s = rep(s, "if (!best || c < best[0]) best = [c, land]; }", "if (!best || c < best[0]) best = [c, land, this.ls[this.se[i]], this.ws[this.se[i]] + this.sl[i] - t]; }")
    s = rep(s, "  // the same, saying also how much of the way is over land to the first node (0 = the town itself)", "  // the same, saying also how much of the way is over land to the first node (0 = the town itself), how much over land after that (`more`),\n  // and how many miles of it are by water")
    s = rep(s, "    land = Math.hypot(x - this.xs[at], y - this.ys[at]);\n    for (i = 0; i < this.sl.length; i++) { var j = this.join(i, x, y); if (j && j[0] < best) { best = j[0]; land = j[1]; at = -1; } }\n    return { eq: best, node: at, land: land, crow: Math.hypot(x - this.town.x, y - this.town.y) };",
               "    land = Math.hypot(x - this.xs[at], y - this.ys[at]); var more = this.ls[at], water = this.ws[at];\n    for (i = 0; i < this.sl.length; i++) { var j = this.join(i, x, y); if (j && j[0] < best) { best = j[0]; land = j[1]; more = j[2]; water = j[3]; at = -1; } }\n    return { eq: best, node: at, land: land, more: more, water: water, crow: Math.hypot(x - this.town.x, y - this.town.y) };")
    open(P, 'w', encoding='utf-8').write(s); print('core.js: crossings made junctions;', len(s), 'characters; sha256', hashlib.sha256(s.encode()).hexdigest())
if __name__ == '__main__':
    main()
