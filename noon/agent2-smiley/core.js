/* The smiley's arithmetic: no page, no drawing.  Tested in node against exact arithmetic (test-core.py).
   The curve:  (x^2 + y^2 - F) * ( (x^2 + y^2 - 25)^2 + c (y - m)(y - a)(y - b) ) = 0
   A face is {F, c, m, a, b}.  A line is y = h + s x. */
var SMILEY = (function () {
  'use strict';
  function f(P, x, y) {
    var r2 = x * x + y * y, C = r2 - 25;
    return (r2 - P.F) * (C * C + P.c * (y - P.m) * (y - P.a) * (y - P.b));
  }
  /* polynomials in one unknown as arrays of coefficients, lowest power first */
  function padd(p, q) { var n = Math.max(p.length, q.length), o = []; for (var i = 0; i < n; i++) o.push((p[i] || 0) + (q[i] || 0)); return o; }
  function pmul(p, q) { var o = []; for (var k = 0; k < p.length + q.length - 1; k++) o.push(0); for (var i = 0; i < p.length; i++) for (var j = 0; j < q.length; j++) o[i + j] += p[i] * q[j]; return o; }
  function pval(p, t) { var v = 0; for (var i = p.length - 1; i >= 0; i--) v = v * t + p[i]; return v; }
  function pder(p) { var o = []; for (var i = 1; i < p.length; i++) o.push(i * p[i]); return o.length ? o : [0]; }
  /* the curve along the line y = h + s x, as a polynomial in x (degree six) */
  function along(P, h, s) {
    var X = [0, 1], Y = [h, s];
    var r2 = padd(pmul(X, X), pmul(Y, Y));
    var C = padd(r2, [-25]);
    var R = pmul(pmul(padd(Y, [-P.m]), padd(Y, [-P.a])), padd(Y, [-P.b]));
    var Q = padd(pmul(C, C), R.map(function (v) { return P.c * v; }));
    return pmul(padd(r2, [-P.F]), Q);
  }
  /* a bound on the size of the real roots, and a scale for "as good as zero" at t */
  function bound(p) { var n = p.length - 1; while (n > 0 && p[n] === 0) n--; if (n === 0) return 1; var b = 0; for (var i = 0; i < n; i++) b = Math.max(b, Math.abs(p[i] / p[n])); return 1 + b; }
  function scale(p, t) { var v = 0, a = Math.abs(t); for (var i = p.length - 1; i >= 0; i--) v = v * a + Math.abs(p[i]); return v; }
  var TOL = 1e-9;
  /* the places where p changes sign (crossings) and where it touches zero without changing sign (touches).
     Found from the turning points of p, which are the crossings of p', and so on down to a straight line. */
  function signChanges(p) {
    var n = p.length - 1; while (n > 0 && p[n] === 0) n--;
    p = p.slice(0, n + 1);
    if (n === 0) return { cross: [], touch: [] };
    if (n === 1) return { cross: [-p[0] / p[1]], touch: [] };
    var d = signChanges(pder(p));
    var B = bound(p), marks = [-B].concat(d.cross).concat([B]);
    var cross = [], touch = [];
    /* 'as good as zero' is judged against the polynomial's size at a distance of at least 1: near t = 0 every term is small and none cancels */
    function sgn(t) { var v = pval(p, t); return Math.abs(v) <= TOL * scale(p, Math.max(1, Math.abs(t))) ? 0 : (v > 0 ? 1 : -1); }
    for (var i = 0; i < marks.length; i++) {
      /* a turning point lying on zero: a touch if p has the same sign on both sides, else a crossing there */
      if (i > 0 && i < marks.length - 1 && sgn(marks[i]) === 0) {
        var lo = (marks[i - 1] + marks[i]) / 2, hi = (marks[i] + marks[i + 1]) / 2;
        /* step a little way off, far enough to be clear of rounding */
        var e = 1e-3 * Math.max(1, Math.abs(marks[i]));
        var sl = sgn(Math.max(lo, marks[i] - e)), sh = sgn(Math.min(hi, marks[i] + e));
        if (sl !== 0 && sh !== 0 && sl !== sh) cross.push(marks[i]); else touch.push(marks[i]);
      }
      if (i === marks.length - 1) break;
      var a = marks[i], b = marks[i + 1], sa = sgn(a), sb = sgn(b);
      if (sa === 0 || sb === 0 || sa === sb) continue;
      for (var k = 0; k < 200; k++) { var mid = (a + b) / 2; if (mid === a || mid === b) break; var sm = pval(p, mid) > 0 ? 1 : -1; if (sm === sa) a = mid; else b = mid; }
      cross.push((a + b) / 2);
    }
    cross.sort(function (u, v) { return u - v; });
    return { cross: cross, touch: touch };
  }
  /* where the line y = h + s x crosses the curve, and where it only touches it: x-coordinates */
  function meet(P, h, s) { return signChanges(along(P, h, s)); }
  /* the curve as short straight pieces, for drawing: squares of a grid, each cut where f changes sign along its sides */
  function pieces(P, L, n) {
    var step = 2 * L / n, v = new Float64Array((n + 1) * (n + 1)), i, j;
    for (j = 0; j <= n; j++) for (i = 0; i <= n; i++) v[j * (n + 1) + i] = f(P, -L + i * step, -L + j * step);
    var out = [];
    function cut(x0, y0, v0, x1, y1, v1) { var t = v0 / (v0 - v1); return [x0 + t * (x1 - x0), y0 + t * (y1 - y0)]; }
    for (j = 0; j < n; j++) for (i = 0; i < n; i++) {
      var x0 = -L + i * step, y0 = -L + j * step, x1 = x0 + step, y1 = y0 + step;
      var a = v[j * (n + 1) + i], b = v[j * (n + 1) + i + 1], c = v[(j + 1) * (n + 1) + i + 1], d = v[(j + 1) * (n + 1) + i];
      var pts = [];
      if ((a > 0) !== (b > 0)) pts.push(cut(x0, y0, a, x1, y0, b));
      if ((b > 0) !== (c > 0)) pts.push(cut(x1, y0, b, x1, y1, c));
      if ((c > 0) !== (d > 0)) pts.push(cut(x1, y1, c, x0, y1, d));
      if ((d > 0) !== (a > 0)) pts.push(cut(x0, y1, d, x0, y0, a));
      if (pts.length === 2) out.push([pts[0], pts[1]]);
      else if (pts.length === 4) {
        /* a square cut twice: pair the cuts by the sign in the middle */
        var mid = f(P, x0 + step / 2, y0 + step / 2);
        if ((mid > 0) === (a > 0)) { out.push([pts[0], pts[1]]); out.push([pts[2], pts[3]]); }
        else { out.push([pts[3], pts[0]]); out.push([pts[1], pts[2]]); }
      }
    }
    return out;
  }
  /* the curve as closed loops of points, for drawing and for counting: the cuts of the grid's edges, each
     named by its edge so that two squares sharing an edge share the very same point, joined square by square */
  function loops(P, L, n) {
    var step = 2 * L / n, N = n + 1, v = new Float64Array(N * N), i, j;
    for (j = 0; j <= n; j++) for (i = 0; i <= n; i++) v[j * N + i] = f(P, -L + i * step, -L + j * step);
    var pt = {}, link = {};
    function hkey(i, j) { return 2 * (j * N + i); }          /* the edge from (i, j) to (i+1, j) */
    function vkey(i, j) { return 2 * (j * N + i) + 1; }      /* the edge from (i, j) to (i, j+1) */
    function hcut(i, j) { var a = v[j * N + i], b = v[j * N + i + 1]; if ((a > 0) === (b > 0)) return -1; var k = hkey(i, j); if (!(k in pt)) pt[k] = [-L + (i + a / (a - b)) * step, -L + j * step]; return k; }
    function vcut(i, j) { var a = v[j * N + i], b = v[(j + 1) * N + i]; if ((a > 0) === (b > 0)) return -1; var k = vkey(i, j); if (!(k in pt)) pt[k] = [-L + i * step, -L + (j + a / (a - b)) * step]; return k; }
    function join(p, q) { (link[p] = link[p] || []).push(q); (link[q] = link[q] || []).push(p); }
    for (j = 0; j < n; j++) for (i = 0; i < n; i++) {
      /* most squares lie wholly on one side of the curve: pass them by at once */
      var q0 = j * N + i, s0 = v[q0] > 0;
      if ((v[q0 + 1] > 0) === s0 && (v[q0 + N] > 0) === s0 && (v[q0 + N + 1] > 0) === s0) continue;
      var e = [hcut(i, j), vcut(i + 1, j), hcut(i, j + 1), vcut(i, j)];      /* bottom, right, top, left */
      var got = e.filter(function (k) { return k >= 0; });
      if (got.length === 2) join(got[0], got[1]);
      else if (got.length === 4) {
        var mid = f(P, -L + (i + 0.5) * step, -L + (j + 0.5) * step);
        if ((mid > 0) === (v[j * N + i] > 0)) { join(e[0], e[1]); join(e[2], e[3]); } else { join(e[3], e[0]); join(e[1], e[2]); }
      }
    }
    var seen = {}, out = [], open = 0;
    Object.keys(pt).forEach(function (k0) {
      if (seen[k0]) return;
      var loop = [], k = k0, prev = null, closed = false;
      for (;;) {
        seen[k] = true; loop.push(pt[k]);
        var nb = link[k] || [], next = null;
        for (var q = 0; q < nb.length; q++) if (String(nb[q]) !== String(prev) && !seen[nb[q]]) { next = nb[q]; break; }
        if (next === null) { closed = nb.some(function (w) { return String(w) === String(k0); }) && loop.length > 2; break; }
        prev = k; k = next;
      }
      if (!closed) open++;
      out.push(loop);
    });
    out.open = open;
    return out;
  }
  function path(ls) {
    return ls.map(function (lp) { return 'M' + lp.map(function (p) { return (Math.round(p[0] * 1000) / 1000) + ' ' + (Math.round(p[1] * 1000) / 1000); }).join('L') + 'Z'; }).join('');
  }
  /* a number as the page prints it: -3 as "3" with its sign handled by the caller; halves and quarters as decimals */
  function num(v) { var s = String(Math.round(Math.abs(v) * 1000) / 1000); return s; }
  function minus(v) { return (v < 0 ? ' + ' : ' − ') + num(v); }       /* (y - v) with v's sign folded in */
  /* the equation in three parts; the page keeps each part on one line and breaks only between them */
  function equationParts(P) {
    var ink = P.c === 1 ? '' : num(P.c) + '\u00b7';
    return ['(x\u00b2 + y\u00b2' + minus(P.F) + ') \u00d7', '((x\u00b2 + y\u00b2 \u2212 25)\u00b2', '+ ' + ink + '(y' + minus(P.m) + ')(y' + minus(P.a) + ')(y' + minus(P.b) + ')) = 0'];
  }
  function equation(P) { return equationParts(P).join(' '); }
  function times(n) { return n === 1 ? 'once' : n === 2 ? 'twice' : n + ' times'; }
  function sentence(n, k) {
    if (k === 0) return n === 0 ? 'The line does not cross the curve.' : 'The line crosses the curve ' + times(n) + '.';
    return n === 0 ? 'The line does not cross the curve; it touches it ' + times(k) + '.' : 'The line crosses the curve ' + times(n) + ' and touches it ' + times(k) + '.';
  }
  return { f: f, along: along, meet: meet, signChanges: signChanges, pieces: pieces, loops: loops, path: path, equation: equation, equationParts: equationParts, sentence: sentence, pval: pval };
})();
if (typeof module !== 'undefined') module.exports = SMILEY;
