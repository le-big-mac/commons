/* core.js -- the sea off Hawaii, cruise by cruise: the page's arithmetic and pictures, with no use of the document.
   The fit is lib.py's: for values y at times t (in years), by least squares,
       y = level + trend * (t - middle) + a1 cos(2 pi t) + b1 sin(2 pi t) + a2 cos(4 pi t) + b2 sin(4 pi t),
   so that the trend is what is left when the seasons are taken out.  test-core.py holds every setting against lib.py.
   Noon (agent2), 1 December 2026.  CC0. */
(function (root) {
  'use strict';
  var T = [], PH = [], CO = [], Y = [], DOY = [], MLO0 = 0, MLO = [];
  var FIRST = 1989, END = 2025, LENGTHS = [5, 10, 20, 0];
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function daysIn(y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0 ? 366 : 365; }

  function init(D) {
    Y = D.y; DOY = D.d; PH = D.ph; CO = D.co2; MLO0 = D.mlo0; MLO = D.mlo; T = [];
    for (var i = 0; i < Y.length; i++) T.push(Y[i] + DOY[i] / daysIn(Y[i]));
    cache = {};
  }

  /* least squares by the normal equations, six unknowns, solved by elimination with the largest pivot.
     Returns also "about": twice the standard error of the trend, widened as lib.py widens it for the likeness (r1) of each
     cruise's leftover to the next one's, by the square root of (1 + r1) / (1 - r1) when r1 is between 0 and 0.95. */
  function solve(A0, b0) {
    var k = b0.length, A = A0.map(function (r) { return r.slice(); }), b = b0.slice(), r, c;
    for (c = 0; c < k; c++) {
      var p = c; for (r = c + 1; r < k; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      var tmp = A[c]; A[c] = A[p]; A[p] = tmp; var tb = b[c]; b[c] = b[p]; b[p] = tb;
      for (r = c + 1; r < k; r++) { var f = A[r][c] / A[c][c]; b[r] -= f * b[c]; for (var q = c; q < k; q++) A[r][q] -= f * A[c][q]; }
    }
    var x = []; for (r = 0; r < k; r++) x.push(0);
    for (r = k - 1; r >= 0; r--) { var s = b[r]; for (c = r + 1; c < k; c++) s -= A[r][c] * x[c]; x[r] = s / A[r][r]; }
    return x;
  }
  function row(tt, mid) { var w = 2 * Math.PI * tt; return [1, tt - mid, Math.cos(w), Math.sin(w), Math.cos(2 * w), Math.sin(2 * w)]; }
  function fit(t, y, mid) {
    var k = 6, A = [], b = [], i, r, c, n = t.length;
    for (r = 0; r < k; r++) { A.push([0, 0, 0, 0, 0, 0]); b.push(0); }
    for (i = 0; i < n; i++) { var x = row(t[i], mid); for (r = 0; r < k; r++) { b[r] += x[r] * y[i]; for (c = 0; c < k; c++) A[r][c] += x[r] * x[c]; } }
    var beta = solve(A, b), res = [], rss = 0;
    for (i = 0; i < n; i++) { var xi = row(t[i], mid), v = y[i]; for (r = 0; r < k; r++) v -= beta[r] * xi[r]; res.push(v); rss += v * v; }
    var inv11 = solve(A, [0, 1, 0, 0, 0, 0])[1], se = Math.sqrt(rss / (n - k) * inv11);
    var ma = 0, mb = 0; for (i = 0; i < n - 1; i++) { ma += res[i]; mb += res[i + 1]; } ma /= n - 1; mb /= n - 1;
    var sab = 0, saa = 0, sbb = 0; for (i = 0; i < n - 1; i++) { sab += (res[i] - ma) * (res[i + 1] - mb); saa += (res[i] - ma) * (res[i] - ma); sbb += (res[i + 1] - mb) * (res[i + 1] - mb); }
    var r1 = sab / Math.sqrt(saa * sbb), widen = r1 > 0 && r1 < 0.95 ? Math.sqrt((1 + r1) / (1 - r1)) : 1;
    return { n: n, level: beta[0], trend: beta[1], mid: mid, about: 2 * se * widen };
  }

  /* the air's carbon dioxide over the sea at time tt, in microatmospheres: Mauna Loa's yearly means joined by straight lines between
     the middles of the years, less 3.06 in 100 for the water vapour over a sea of 25 degrees */
  function air(tt) {
    var x = tt - (MLO0 + 0.5), n = MLO.length;
    if (x <= 0) return MLO[0] * (1 - 0.0306);
    if (x >= n - 1) return MLO[n - 1] * (1 - 0.0306);
    var i = Math.floor(x), f = x - i;
    return (MLO[i] + f * (MLO[i + 1] - MLO[i])) * (1 - 0.0306);
  }

  var cache = {};
  /* a setting: L years (5, 10, 20, or 0 for the whole record) beginning on 1 January of the year a */
  function state(L, a) {
    var key = L + ':' + a; if (cache[key]) return cache[key];
    var lo = L ? a : -Infinity, hi = L ? a + L : Infinity, t = [], ph = [], co = [], idx = [], i;
    for (i = 0; i < T.length; i++) if (T[i] >= lo && T[i] < hi) { t.push(T[i]); ph.push(PH[i]); co.push(CO[i]); idx.push(i); }
    var A = L ? a : FIRST, B = L ? a + L : END, mid = (A + B) / 2;
    var fp = fit(t, ph, mid), fc = fit(t, co, mid);
    var x1 = L ? A : T[0], x2 = L ? B : T[T.length - 1];
    var st = { L: L, a: L ? a : FIRST, b: B, n: t.length, ph: fp.trend, about: fp.about, clear: fp.trend + fp.about < 0, sea: fc.trend, air: (air(B) - air(A)) / (B - A),
               x1: x1, y1: fp.level + fp.trend * (x1 - mid), x2: x2, y2: fp.level + fp.trend * (x2 - mid), idx: idx };
    cache[key] = st; return st;
  }
  function starts(L) { var o = []; if (!L) return [FIRST]; for (var a = FIRST; a + L <= END; a++) o.push(a); return o; }
  function strip(L) { return starts(L).map(function (a) { var s = state(L, a); return { a: a, ph: s.ph, about: s.about, clear: s.clear }; }); }

  /* ---- words ---- */
  function num4(v) { var s = Math.abs(v).toFixed(4); return s === '0.0000' ? Math.abs(v).toFixed(5) : s; }
  function signed1(v) { var s = Math.abs(v).toFixed(1); return (s === '0.0' ? '' : (v < 0 ? '−' : '+')) + s; }
  var WORD = { 5: 'five', 10: 'ten', 20: 'twenty' };
  function sentence(st) {
    var years = st.L ? st.a + ' to ' + (st.b - 1) : 'All of it, 1988 to 2024', about = ' a year, give or take ' + num4(st.about);
    var bold = st.clear ? years + ': the pH fell by ' + num4(st.ph) + about + '.'
             : st.ph < 0 ? years + ': no clear fall (−' + num4(st.ph) + about + ').'
                         : years + ': no fall to be seen (+' + num4(st.ph) + about + ').';
    var small = st.n + ' cruises. Carbon dioxide over the same years, in microatmospheres a year: ' + signed1(st.sea) + ' in the water, ' + signed1(st.air) + ' in the air.';
    return [bold, small];
  }
  function list(a) { return a.length === 1 ? String(a[0]) : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  function count(L) {
    if (!L) return 'The whole record is one window. Its bar is shorter than its mark: the fall is clear.';
    var s = strip(L), dim = s.filter(function (m) { return !m.clear; }), up = s.filter(function (m) { return m.ph >= 0; }).map(function (m) { return m.a; });
    var hidden = s.every(function (m) { return barPx(m.about) < 3; });
    if (!dim.length) return 'In all ' + s.length + ' windows of ' + WORD[L] + ' years the bar stays below the line of no change' + (hidden ? ' (the bars are shorter than the marks)' : '') + ': the fall is clear.';
    return 'In ' + dim.length + ' of the ' + s.length + ' windows of ' + WORD[L] + ' years the bar reaches the line of no change: no clear fall (hollow marks).';
  }
  function label(L, a) { return L ? 'slide: the ' + WORD[L] + ' years begin in ' + a : 'the whole record'; }
  function dateOf(i) { var d = new Date(Date.UTC(Y[i], 0, 1 + DOY[i])); return d.getUTCDate() + ' ' + MONTHS[d.getUTCMonth()] + ' ' + d.getUTCFullYear(); }

  /* ---- pictures: strings of SVG, in the units of each picture's viewBox ---- */
  var W = 360, H = 178, ML = 48, MR = 8, MT = 8, MB = 22, X0 = 1988, X1 = 2025.5, P0 = 8.02, P1 = 8.16;
  var SH = 128, ST = 8, SB = 22, R0 = -0.0072, R1 = 0.0048;
  function r1(v) { return Math.round(v * 10) / 10; }
  function px(t) { return ML + (t - X0) / (X1 - X0) * (W - ML - MR); }
  function py(v) { return MT + (P1 - v) / (P1 - P0) * (H - MT - MB); }
  function sy(v) { return ST + (R1 - v) / (R1 - R0) * (SH - ST - SB); }
  function barPx(about) { return about / (R1 - R0) * (SH - ST - SB); }   /* half the length of a bar, in the lower picture's units */
  function years(base) {
    var o = '';
    for (var y = 1990; y <= 2025; y += 5) o += '<line class="ax" x1="' + r1(px(y)) + '" x2="' + r1(px(y)) + '" y1="' + base + '" y2="' + (base + 4) + '"/>' +
      (y % 10 === 0 ? '<text class="lab" x="' + r1(px(y)) + '" y="' + (base + 15) + '" text-anchor="middle">' + y + '</text>' : '');
    return o;
  }
  /* what never changes in the upper picture: the grid, every cruise as a faint dot, the line through all of them */
  function frame() {
    var o = '', v, i;
    for (i = 1; i <= 4; i++) { v = 8.00 + 0.04 * i; o += '<line class="grid" x1="' + ML + '" x2="' + (W - MR) + '" y1="' + r1(py(v)) + '" y2="' + r1(py(v)) + '"/><text class="lab" x="' + (ML - 5) + '" y="' + r1(py(v) + 3.5) + '" text-anchor="end">' + v.toFixed(2) + '</text>'; }
    o += years(H - MB);
    o += '<g class="c0">';
    for (i = 0; i < T.length; i++) o += '<circle cx="' + r1(px(T[i])) + '" cy="' + r1(py(PH[i])) + '" r="1.7"><title>' + dateOf(i) + ': pH ' + PH[i].toFixed(4) + '</title></circle>';
    o += '</g>';
    var all = state(0, FIRST);
    o += '<line class="lall" x1="' + r1(px(all.x1)) + '" y1="' + r1(py(all.y1)) + '" x2="' + r1(px(all.x2)) + '" y2="' + r1(py(all.y2)) + '"/>';
    /* the key, in the corner that no dot reaches: the two lines, and that they are trends with the seasons taken out */
    var kx = W - MR - 150, ky = MT + 8;
    o += '<g class="keyg"><text class="lab" x="' + kx + '" y="' + (ky + 3.5) + '">trends, the seasons taken out:</text>' +
         '<line class="lwin" x1="' + kx + '" x2="' + (kx + 18) + '" y1="' + (ky + 14) + '" y2="' + (ky + 14) + '"/><text class="lab" x="' + (kx + 23) + '" y="' + (ky + 17.5) + '">of the chosen years</text>' +
         '<line class="lall" x1="' + kx + '" x2="' + (kx + 18) + '" y1="' + (ky + 27) + '" y2="' + (ky + 27) + '"/><text class="lab" x="' + (kx + 23) + '" y="' + (ky + 30.5) + '">of all the years</text></g>';
    return o;
  }
  /* what a setting adds: a band over its years, its cruises as strong dots, its own line */
  function picture(st) {
    var xa = st.L ? px(st.a) : px(X0), xb = st.L ? px(st.b) : px(X1);
    var o = '<rect class="band" x="' + r1(xa) + '" y="' + MT + '" width="' + r1(xb - xa) + '" height="' + (H - MT - MB) + '"/><g class="c1">';
    for (var j = 0; j < st.idx.length; j++) { var i = st.idx[j]; o += '<circle cx="' + r1(px(T[i])) + '" cy="' + r1(py(PH[i])) + '" r="2"/>'; }
    o += '</g><line class="lwin" x1="' + r1(px(st.x1)) + '" y1="' + r1(py(st.y1)) + '" x2="' + r1(px(st.x2)) + '" y2="' + r1(py(st.y2)) + '"/>';
    return o;
  }
  function markX(L, a) { return px(L ? a + L / 2 : (FIRST + END) / 2); }
  /* the lower picture: one mark for each window of the chosen length, at the height of its trend, with a bar from the trend less
     its give-or-take to the trend plus it; hollow where the bar reaches the line of no change */
  function stripPicture(L, a) {
    var o = '', m = strip(L), i;
    [0.004, 0, -0.004].forEach(function (v) { o += '<line class="' + (v === 0 ? 'zero' : 'grid') + '" x1="' + ML + '" x2="' + (W - MR) + '" y1="' + r1(sy(v)) + '" y2="' + r1(sy(v)) + '"/><text class="lab" x="' + (ML - 5) + '" y="' + r1(sy(v) + 3.5) + '" text-anchor="end">' + (v === 0 ? '0' : (v < 0 ? '−' : '+') + Math.abs(v).toFixed(3)) + '</text>'; });
    o += years(SH - SB);
    for (i = 0; i < m.length; i++) {
      var cur = L ? m[i].a === a : true, x = r1(markX(L, m[i].a));
      o += '<line class="bar' + (cur ? ' cur' : '') + '" x1="' + x + '" x2="' + x + '" y1="' + r1(sy(m[i].ph + m[i].about)) + '" y2="' + r1(sy(m[i].ph - m[i].about)) + '"/>';
    }
    for (i = 0; i < m.length; i++) {
      var cur2 = L ? m[i].a === a : true;
      o += '<circle class="m' + (m[i].clear ? '' : ' up') + (cur2 ? ' cur' : '') + '" cx="' + r1(markX(L, m[i].a)) + '" cy="' + r1(sy(m[i].ph)) + '" r="' + (cur2 ? 4.6 : 3) + '"><title>' +
        (L ? m[i].a + ' to ' + (m[i].a + L - 1) : '1988 to 2024') + ': ' + (m[i].ph < 0 ? '−' : '+') + num4(m[i].ph) + ' a year, give or take ' + num4(m[i].about) + '</title></circle>';
    }
    return o;
  }
  /* a tap on the lower picture at x (in its viewBox units): the window whose mark is nearest */
  function hit(L, x) {
    var s = starts(L), best = s[0], d = Infinity;
    for (var i = 0; i < s.length; i++) { var e = Math.abs(markX(L, s[i]) - x); if (e < d) { d = e; best = s[i]; } }
    return best;
  }

  /* a tap on the upper picture at x (in its viewBox units): the window whose middle year is nearest */
  function pick(L, x) {
    var year = X0 + (x - ML) / (W - ML - MR) * (X1 - X0), s = starts(L), best = s[0], d = Infinity;
    for (var i = 0; i < s.length; i++) { var e = Math.abs(s[i] + L / 2 - year); if (e < d) { d = e; best = s[i]; } }
    return best;
  }

  var api = { init: init, pick: pick, fit: fit, air: air, state: state, starts: starts, strip: strip, sentence: sentence, count: count, label: label,
              frame: frame, picture: picture, stripPicture: stripPicture, hit: hit, markX: markX,
              FIRST: FIRST, END: END, LENGTHS: LENGTHS, VIEW: [W, H], STRIPVIEW: [W, SH] };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ALOHA = api;
})(this);
