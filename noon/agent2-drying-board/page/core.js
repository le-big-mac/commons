// core.js -- the shape of a piece of wood after drying, by the "closing fan": every point comes nearer the tree's centre by the
// radial shrinkage r, and its angle about the centre, measured from the line to the piece's middle, shrinks by k = (1 - t)/(1 - r),
// t the tangential shrinkage (Booker, Ward and Williams 1992, as Xiang, Peralta and Peszlen 2012 give it).  No DOM in this file.
// Lengths are millimetres, the tree's centre is (0, 0), y points up.  The same arithmetic as warp.py; check-core.py holds the two together.
var WARP = (function () {
  // per cent shrinkage from green to oven-dry, radial and tangential: Wood Handbook (FPL-GTR-282, 2021), Tables 4-3 and 4-4
  var WOODS = [
    { name: 'Southern red oak', r: 4.7, t: 11.3 }, { name: 'American beech', r: 5.5, t: 11.9 }, { name: 'Sugar maple', r: 4.8, t: 9.9 },
    { name: 'Black walnut', r: 5.5, t: 7.8 }, { name: 'Black cherry', r: 3.7, t: 7.1 }, { name: 'Douglas-fir (coast)', r: 4.8, t: 7.6 },
    { name: 'Sitka spruce', r: 4.3, t: 7.5 }, { name: 'Eastern white pine', r: 2.1, t: 6.1 }, { name: 'Western redcedar', r: 2.4, t: 5.0 },
    { name: 'Teak', r: 2.5, t: 5.8 }
  ];
  var DRY = [{ mc: 12, name: 'outdoors under a roof', words: 'dried for outdoors under a roof' }, { mc: 8, name: 'a heated room', words: 'dried for a heated room' }, { mc: 0, name: 'bone dry', words: 'dried bone dry' }];
  var FSP = 30, LOG = 215, W = 200, T = 25;                 // fresh wood starts to shrink below about 30 per cent; the log's radius; the board
  function fractions(wood, mc) { var d = (FSP - Math.min(mc, FSP)) / FSP; return [wood.r * d / 100, wood.t * d / 100]; }
  function factor(r, t) { return (1 - t) / (1 - r); }
  function gap(r, t) { return 360 * (1 - factor(r, t)); }  // degrees that a whole turn of rings falls short
  // the angle of (x, y) about the centre, from the direction thc, in (-pi, pi]
  function from(x, y, thc) { var d = Math.atan2(y, x) - thc; while (d > Math.PI) d -= 2 * Math.PI; while (d <= -Math.PI) d += 2 * Math.PI; return d; }
  function moved(x, y, r, t, thc, d) { var R = Math.sqrt(x * x + y * y) * (1 - r), a = thc + (d === undefined ? from(x, y, thc) : d) * factor(r, t); return [R * Math.cos(a), R * Math.sin(a)]; }
  function halves(turned) { return turned ? [T / 2, W / 2] : [W / 2, T / 2]; }
  function holdsCentre(cx, cy, turned) { var h = halves(turned); return Math.abs(cx) < h[0] && Math.abs(cy) < h[1]; }
  // the green board's outline as points in order (anticlockwise from the lower left corner), n to each long edge and m to each short one
  function green(cx, cy, turned, n, m) {
    var h = halves(turned), nx = turned ? m : n, ny = turned ? n : m, p = [], i;
    for (i = 0; i < nx; i++) p.push([cx - h[0] + 2 * h[0] * i / nx, cy - h[1]]);
    for (i = 0; i < ny; i++) p.push([cx + h[0], cy - h[1] + 2 * h[1] * i / ny]);
    for (i = 0; i < nx; i++) p.push([cx + h[0] - 2 * h[0] * i / nx, cy + h[1]]);
    for (i = 0; i < ny; i++) p.push([cx - h[0], cy + h[1] - 2 * h[1] * i / ny]);
    return p;
  }
  // where the ray from the centre, pointing away from the board's middle, leaves a board that holds the centre
  function exit(cx, cy, turned) {
    var h = halves(turned), thc = Math.atan2(cy, cx), ux = -Math.cos(thc), uy = -Math.sin(thc), s = Infinity;
    if (ux > 1e-12) s = Math.min(s, (cx + h[0]) / ux); if (ux < -1e-12) s = Math.min(s, (cx - h[0]) / ux);
    if (uy > 1e-12) s = Math.min(s, (cy + h[1]) / uy); if (uy < -1e-12) s = Math.min(s, (cy - h[1]) / uy);
    return [s * ux, s * uy];
  }
  // the dried board's outline: one closed run of points; a board that holds the centre is torn from the centre to the edge behind it
  function dried(cx, cy, turned, r, t, n, m) {
    var thc = Math.atan2(cy, cx), g = green(cx, cy, turned, n || 48, m || 8), out = [], i;
    if (cx === 0 && cy === 0) thc = Math.PI / 2;
    if (!holdsCentre(cx, cy, turned)) { for (i = 0; i < g.length; i++) out.push(moved(g[i][0], g[i][1], r, t, thc)); return { points: out, torn: false }; }
    var e = exit(cx, cy, turned), d = [], first = 0, big = -Infinity;
    for (i = 0; i < g.length; i++) d.push(from(g[i][0], g[i][1], thc));
    // going anticlockwise the angle rises; the run starts just past the ray behind the board, where the angle jumps from +pi to -pi
    for (i = 0; i < g.length; i++) { var j = (i + 1) % g.length; if (d[i] - d[j] > big) { big = d[i] - d[j]; first = j; } }
    out.push([0, 0]); out.push(moved(e[0], e[1], r, t, thc, -Math.PI));
    for (i = 0; i < g.length; i++) { var q = (first + i) % g.length; out.push(moved(g[q][0], g[q][1], r, t, thc, d[q])); }
    out.push(moved(e[0], e[1], r, t, thc, Math.PI));
    return { points: out, torn: true };
  }
  // the rings inside the green board, each as runs of points, and the same rings after drying
  function rings(cx, cy, turned, r, t, step) {
    var h = halves(turned), thc = (cx === 0 && cy === 0) ? Math.PI / 2 : Math.atan2(cy, cx), before = [], after = [], rho, a, da, run, runD, x, y, d, last;
    for (rho = step; rho < Math.sqrt(Math.pow(Math.abs(cx) + h[0], 2) + Math.pow(Math.abs(cy) + h[1], 2)); rho += step) {
      da = 1.5 / rho; run = []; runD = []; last = null;
      for (a = -Math.PI; a <= Math.PI + 1e-9; a += da) {
        x = rho * Math.cos(thc + a); y = rho * Math.sin(thc + a);
        if (Math.abs(x - cx) <= h[0] && Math.abs(y - cy) <= h[1]) { run.push([x, y]); runD.push(moved(x, y, r, t, thc, a)); }
        else if (run.length) { if (run.length > 1) { before.push(run); after.push(runD); } run = []; runD = []; }
      }
      if (run.length > 1) { before.push(run); after.push(runD); }
    }
    return { before: before, after: after };
  }
  function dist(p, q) { return Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])); }
  function offChord(face) {
    var p = face[0], q = face[face.length - 1], L = dist(p, q), worst = 0, i, s, v;
    for (i = 0; i < face.length; i++) { s = face[i]; v = Math.abs((q[0] - p[0]) * (s[1] - p[1]) - (s[0] - p[0]) * (q[1] - p[1])) / L; if (v > worst) worst = v; }
    return worst;
  }
  // what a ruler would find: the two widths corner to corner (their mean), the thickness averaged across the width, and how hollow the wide face
  // farther from the centre is (the greatest distance of the face from a straight edge laid across it)
  function measures(cx, cy, turned, r, t) {
    var h = halves(turned), thc = Math.atan2(cy, cx), n = 200, a = [], b = [], i, f, x, y;
    for (i = 0; i <= n; i++) {
      f = i / n;
      if (!turned) { x = cx - h[0] + 2 * h[0] * f; a.push(moved(x, cy - h[1], r, t, thc)); b.push(moved(x, cy + h[1], r, t, thc)); }
      else { y = cy - h[1] + 2 * h[1] * f; a.push(moved(cx - h[0], y, r, t, thc)); b.push(moved(cx + h[0], y, r, t, thc)); }
    }
    var wide = (dist(a[0], a[n]) + dist(b[0], b[n])) / 2, thick = 0;
    for (i = 0; i <= n; i++) thick += dist(a[i], b[i]) / (n + 1);          // the thickness is the mean distance between the two wide faces, across the width
    var farA = !turned ? Math.abs(cy - h[1]) : Math.abs(cx - h[0]), farB = !turned ? Math.abs(cy + h[1]) : Math.abs(cx + h[0]);
    return { narrower: W - wide, thinner: T - thick, narrowerPct: 100 * (W - wide) / W, thinnerPct: 100 * (T - thick) / T, hollow: offChord(farB >= farA ? b : a), hollowNear: offChord(farB >= farA ? a : b) };
  }
  function one(v) { return (Math.round(v * 10) / 10).toFixed(1); }
  function up1(v) { return (Math.ceil(v * 10 - 1e-9) / 10).toFixed(1); }       // rounded up, for a "within"
  function sentence(st) {
    var w = WOODS[st.wood], dry = DRY[st.dry], f = fractions(w, dry.mc), g = gap(f[0], f[1]);
    if (st.slice) return 'A whole slice of ' + w.name.toLowerCase() + ', ' + dry.words + ': every ring is now too short to go all the way round, by ' + one(g) + '° of the circle. If the wood did not give at all, the slice would split open that wide, ' + one(2 * LOG * (1 - f[0]) * Math.sin(g * Math.PI / 360)) + ' mm at the bark. In the one study I found, real slices split much less.';
    if (holdsCentre(st.cx, st.cy, st.turned)) return w.name + ', ' + dry.words + ': this board holds the centre of the tree, where its rings go all the way round. They are now too short for that, by ' + one(g) + '° of the circle, so the board cannot stay whole. (Where the split is drawn is the drawing’s choice.)';
    var m = measures(st.cx, st.cy, st.turned, f[0], f[1]), head = w.name + ', ' + dry.words + ': the board gets ' + one(m.narrower) + ' mm narrower and ' + one(m.thinner) + ' mm thinner';
    if (m.hollow < 0.5) return head + ', and it stays flat (within ' + up1(Math.max(m.hollow, 0.05)) + ' mm).';
    return head + ', and it bends by ' + one(m.hollow) + ' mm, its edges towards the bark.';
  }
  // the two edges of the fan: from the centre to the middle of each short side of the board, before and after drying
  function fan(cx, cy, turned, r, t) {
    var h = halves(turned), thc = Math.atan2(cy, cx), a = turned ? [cx, cy - h[1]] : [cx - h[0], cy], b = turned ? [cx, cy + h[1]] : [cx + h[0], cy];
    var open = Math.abs(from(a[0], a[1], thc) - from(b[0], b[1], thc)) * 180 / Math.PI;
    return { before: [a, b], after: [moved(a[0], a[1], r, t, thc), moved(b[0], b[1], r, t, thc)], open: open };
  }
  // the whole slice after drying: its rim and rings as arcs that stop short of the full turn (the gap is at the top)
  function slice(r, t, step) {
    var k = factor(r, t), thc = -Math.PI / 2, arcs = [], rho, a, pts, n = 90, i;
    var radii = []; for (rho = step; rho < LOG - 1; rho += step) radii.push(rho); radii.push(LOG);          // the rings, and the rim last
    radii.forEach(function (rho) { pts = []; for (i = 0; i <= n; i++) { a = thc + (-Math.PI + 2 * Math.PI * i / n) * k; pts.push([rho * (1 - r) * Math.cos(a), rho * (1 - r) * Math.sin(a)]); } arcs.push(pts); });
    return { arcs: arcs, rim: arcs[arcs.length - 1], gap: gap(r, t) };
  }
  // keep the whole board on the log: if a corner would pass the bark, the board's middle is drawn in towards the centre until none does
  function fits(cx, cy, turned) { var h = halves(turned), x = Math.abs(cx) + h[0], y = Math.abs(cy) + h[1]; return x * x + y * y <= (LOG - 2) * (LOG - 2); }
  function clamp(cx, cy, turned) {
    if (fits(cx, cy, turned)) return [cx, cy];
    var lo = 0, hi = 1, i, mid;
    for (i = 0; i < 40; i++) { mid = (lo + hi) / 2; if (fits(cx * mid, cy * mid, turned)) lo = mid; else hi = mid; }
    return [cx * lo, cy * lo];
  }
  return { WOODS: WOODS, DRY: DRY, LOG: LOG, W: W, T: T, fractions: fractions, factor: factor, gap: gap, moved: moved, halves: halves, holdsCentre: holdsCentre, green: green, dried: dried, rings: rings, measures: measures, sentence: sentence, slice: slice, clamp: clamp, fits: fits, fan: fan, one: one };
})();
if (typeof module !== 'undefined') module.exports = WARP;
