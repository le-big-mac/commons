/* One cloth or two?  The arithmetic of a woven pattern: no page, no drawing.  Tested in node against Python (test-core.py).
   A pattern P = {n, cells}: n warp threads (upright) and n weft threads (level); cells[r * n + c] = 1 where warp c lies over
   weft r, 0 where the weft lies over the warp.  Threads are numbered 0..n-1 (warps) and n..2n-1 (wefts). */
var WEAVE = (function () {
  'use strict';
  function make(n, f) { var cells = new Uint8Array(n * n); for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) cells[r * n + c] = f(r, c) ? 1 : 0; return { n: n, cells: cells }; }
  function copy(P) { return { n: P.n, cells: new Uint8Array(P.cells) }; }
  function isWarp(P, t) { return t < P.n; }
  /* does thread a lie on top of thread b?  (one a warp, the other a weft) */
  function onTop(P, a, b) { var n = P.n; if (a < n) return P.cells[(b - n) * n + a] === 1; return P.cells[(a - n) * n + b] === 0; }
  /* the threads that must come along when thread t is lifted (up = true: whatever lies on a taken thread is taken)
     or pressed down (up = false: whatever lies under one is taken).  Returns an array of 0/1 over the 2n threads. */
  function taken(P, t, up) {
    var n = P.n, N = 2 * n, got = new Uint8Array(N), stack = [t], a, b, lo, hi;
    got[t] = 1;
    while (stack.length) {
      a = stack.pop();
      if (a < n) { lo = n; hi = N; } else { lo = 0; hi = n; }
      for (b = lo; b < hi; b++) if (!got[b] && (up ? onTop(P, b, a) : onTop(P, a, b))) { got[b] = 1; stack.push(b); }
    }
    return got;
  }
  function count(a) { var k = 0; for (var i = 0; i < a.length; i++) k += a[i]; return k; }
  /* the pieces the pattern falls into: two threads are in one piece when each can be reached from the other by going
     from a thread to one lying on it.  piece[t] = number of t's piece; pieces are numbered from the bottom up:
     level[p] = the longest chain of pieces lying under piece p. */
  function pieces(P) {
    var n = P.n, N = 2 * n, piece = new Int32Array(N).fill(-1), k = 0, t, u, list = [];
    for (t = 0; t < N; t++) if (piece[t] < 0) {
      var up = taken(P, t, true), dn = taken(P, t, false), mem = [];
      for (u = 0; u < N; u++) if (up[u] && dn[u]) { piece[u] = k; mem.push(u); }
      list.push(mem); k++;
    }
    /* which piece lies on which */
    var above = [], p, q;
    for (p = 0; p < k; p++) above.push(new Uint8Array(k));
    for (var a = 0; a < n; a++) for (var b = n; b < N; b++) { p = piece[a]; q = piece[b]; if (p !== q) { if (onTop(P, a, b)) above[p][q] = 1; else above[q][p] = 1; } }
    var level = new Int32Array(k).fill(-1);
    function lev(p) { if (level[p] >= 0) return level[p]; var best = 0; for (var q = 0; q < k; q++) if (above[p][q]) best = Math.max(best, lev(q) + 1); level[p] = best; return best; }
    for (p = 0; p < k; p++) lev(p);
    /* renumber from the bottom up, cloths and loose threads alike; ties by the lowest thread number */
    var order = []; for (p = 0; p < k; p++) order.push(p);
    order.sort(function (x, y) { return level[x] - level[y] || list[x][0] - list[y][0]; });
    var newNo = new Int32Array(k); order.forEach(function (p, i) { newNo[p] = i; });
    var out = { k: k, piece: new Int32Array(N), members: [], level: [], cloths: 0, loose: 0 };
    for (t = 0; t < N; t++) out.piece[t] = newNo[piece[t]];
    order.forEach(function (p) { out.members.push(list[p]); out.level.push(level[p]); if (list[p].length > 1) out.cloths++; else out.loose++; });
    return out;
  }
  function hangs(P) { return count(taken(P, 0, true)) === 2 * P.n && count(taken(P, 0, false)) === 2 * P.n; }
  /* Clapham's rule (1980): count the warps lying over each weft (a row's sum) and over how many wefts each warp lies (a
     column's sum).  Put the rows in rising order and the columns in falling order.  For s rows and t columns,
        E(s, t) = t (n - s) - (the first t column sums) + (the first s row sums)
     is never below zero, and the pattern falls apart exactly when E(s, t) = 0 for some (s, t) other than (0, 0) and (n, n). */
  function clapham(P) {
    var n = P.n, rs = [], cs = [], r, c, s, t;
    for (r = 0; r < n; r++) { var v = 0; for (c = 0; c < n; c++) v += P.cells[r * n + c]; rs.push(v); }
    for (c = 0; c < n; c++) { var w = 0; for (r = 0; r < n; r++) w += P.cells[r * n + c]; cs.push(w); }
    var rsum = rs.slice(), csum = cs.slice();
    rs.sort(function (a, b) { return a - b; }); cs.sort(function (a, b) { return b - a; });
    var least = Infinity, at = null, pr = [0], pc = [0];
    for (s = 0; s < n; s++) pr.push(pr[s] + rs[s]);
    for (t = 0; t < n; t++) pc.push(pc[t] + cs[t]);
    for (s = 0; s <= n; s++) for (t = 0; t <= n; t++) {
      if ((s === 0 && t === 0) || (s === n && t === n)) continue;
      var E = t * (n - s) - pc[t] + pr[s];
      if (E < least) { least = E; at = [s, t]; }
    }
    return { rows: rsum, cols: csum, least: least, at: at, falls: least === 0 };
  }
  /* patterns */
  var NOTE = ['#####.#.', '#.....#.', '#.#####.', '#.#.....', '#.#.####', '..#.#...', '###.#.##', '....#.#.'];
  var PRESETS = {
    /* the example of R. E. Griswold's note "When a Fabric Hangs Together (Or Doesn't)" (2004), read from its figure */
    disguise: { name: 'the pattern of a weavers\' note', n: 8, f: function (r, c) { return NOTE[r].charAt(c) === '#'; } },
    double: { name: 'plain cloth on plain cloth', n: 8, f: function (r, c) { var or = r % 2 === 0, oc = c % 2 === 0; if (or && oc) return 1; if (!or && !oc) return 0; return ((r >> 1) + (c >> 1)) % 2 === 0 ? 1 : 0; } },
    plain: { name: 'plain weave', n: 8, f: function (r, c) { return (r + c) % 2 === 0; } },
    twill: { name: 'twill, two over two', n: 8, f: function (r, c) { return ((c - r) % 4 + 4) % 4 < 2; } },
    satin: { name: 'satin of eight', n: 8, f: function (r, c) { return ((c - 3 * r) % 8 + 8) % 8 === 0; } },
    three: { name: 'three cloths', n: 9, f: function (r, c) { var a = r % 3, b = c % 3; if (a === b) return ((Math.floor(r / 3) + Math.floor(c / 3)) % 2 === 0) ? 1 : 0; /* warp of layer b, weft of layer a: the higher layer lies on top */ return b > a ? 1 : 0; } },
    loose: { name: 'a cloth and a loose thread', n: 8, f: function (r, c) { return c === 5 ? 1 : ((r + c) % 2 === 0); } }
  };
  function preset(key) { var p = PRESETS[key]; return make(p.n, p.f); }
  function flip(P, r, c) { P.cells[r * P.n + c] ^= 1; }
  /* words */
  function num(k) { return ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'][k] || String(k); }
  function verdict(P) {
    var q = pieces(P);
    if (q.k === 1) return 'It hangs together.';
    var parts = [];
    if (q.cloths) parts.push(q.cloths === 1 ? 'one cloth' : num(q.cloths) + ' cloths');
    if (q.loose) parts.push(q.loose === 1 ? 'one loose thread' : num(q.loose) + ' loose threads');
    return 'It falls apart: ' + parts.join(' and ') + '.';
  }
  function liftWords(P, t, up) {
    var k = count(taken(P, t, up)), N = 2 * P.n;
    if (k === N) return (up ? 'Lifted' : 'Pressed down') + ', it takes all ' + (N - 1) + ' other threads.';
    return (up ? 'Lifted' : 'Pressed down') + ', it takes ' + (k === 1 ? 'no other thread.' : (k - 1) + ' of the other ' + (N - 1) + ' threads.');
  }
  function flatWords(P) { return (2 * P.n) + ' threads, lying flat.'; }
  function threadName(P, t) { return t < P.n ? 'upright thread ' + (t + 1) : 'level thread ' + (t - P.n + 1); }
  /* the picture: a square of 100 units; threads run from 2 to 98; the crossings fill the middle from G to 100 - G.
     Two layers at most are drawn apart: the threads taken by a lift (drawn last, moved up) or by a press (drawn first,
     moved down).  Because a lifted set has nothing of the rest lying on it, drawing it last is exact; so for a pressed set
     drawn first.  Returns the inside of an SVG group as a string (no DOM), so that the build can draw the first picture. */
  var G = 9;
  function geom(P) { var pitch = (100 - 2 * G) / P.n; return { pitch: pitch, hw: pitch * 0.36, x: function (c) { return G + (c + 0.5) * pitch; }, y: function (r) { return G + (r + 0.5) * pitch; } }; }
  function f2(v) { return String(Math.round(v * 100) / 100); }
  function draw(P, st) {
    var n = P.n, g = geom(P), got = null, r, c;
    if (st && st.mode === 'lift') got = taken(P, st.mark, true);
    if (st && st.mode === 'press') got = taken(P, st.mark, false);
    function layer(inLayer, cls, dx, dy) {
      var o = '<g class="' + cls + '"' + (dx || dy ? ' transform="translate(' + f2(dx) + ' ' + f2(dy) + ')"' : '') + '>';
      for (r = 0; r < n; r++) if (inLayer(n + r)) o += '<rect class="wf" x="2" y="' + f2(g.y(r) - g.hw) + '" width="96" height="' + f2(2 * g.hw) + '"/>';
      for (c = 0; c < n; c++) if (inLayer(c)) o += '<rect class="wp" x="' + f2(g.x(c) - g.hw) + '" y="2" width="' + f2(2 * g.hw) + '" height="96"/>';
      /* where a weft of this layer lies over a warp of this layer: a piece of the weft drawn over the warp */
      for (r = 0; r < n; r++) if (inLayer(n + r)) for (c = 0; c < n; c++) if (inLayer(c) && P.cells[r * n + c] === 0)
        o += '<path class="wf" d="M' + f2(g.x(c) - g.hw - 0.6) + ' ' + f2(g.y(r) - g.hw) + 'h' + f2(2 * g.hw + 1.2) + 'M' + f2(g.x(c) - g.hw - 0.6) + ' ' + f2(g.y(r) + g.hw) + 'h' + f2(2 * g.hw + 1.2) + '"/>' +
             '<rect class="wf patch" x="' + f2(g.x(c) - g.hw - 0.6) + '" y="' + f2(g.y(r) - g.hw) + '" width="' + f2(2 * g.hw + 1.2) + '" height="' + f2(2 * g.hw) + '"/>';
      return o + '</g>';
    }
    var out = '';
    if (!got) out = layer(function () { return true; }, 'rest', 0, 0);
    else if (st.mode === 'lift') out = layer(function (t) { return !got[t]; }, 'rest', 0, 0) + layer(function (t) { return got[t] === 1; }, 'took up', 1.3, -2.2);
    else out = layer(function (t) { return got[t] === 1; }, 'took down', -1.3, 2.2) + layer(function (t) { return !got[t]; }, 'rest', 0, 0);
    if (st && st.mark >= 0) {
      var m = st.mark, cx = m < n ? g.x(m) : 4.6, cy = m < n ? 4.6 : g.y(m - n);
      var sh = got && got[m] ? (st.mode === 'lift' ? [1.3, -2.2] : [-1.3, 2.2]) : [0, 0];
      out += '<circle class="ring" cx="' + f2(cx + sh[0]) + '" cy="' + f2(cy + sh[1]) + '" r="' + f2(Math.max(2.2, g.hw * 1.15)) + '"/>';
    }
    return out;
  }
  /* what lies under a point of the picture: the end of a thread (in the margins), a crossing, or nothing */
  function hit(P, x, y) {
    var n = P.n, g = geom(P), lo = G + g.pitch / 2 - g.hw, hi = 100 - lo, inX = x >= lo && x <= hi, inY = y >= lo && y <= hi;
    var c = Math.min(n - 1, Math.max(0, Math.floor((x - G) / g.pitch))), r = Math.min(n - 1, Math.max(0, Math.floor((y - G) / g.pitch)));
    if (inX && inY) return { kind: 'cell', r: r, c: c };
    /* in a margin: the end of the nearest thread (a lifted or pressed thread is drawn a little aside, so its end answers
       over the whole width of its place, not only where its band lies when flat) */
    if (inX && !inY) return { kind: 'thread', t: c };
    if (inY && !inX) return { kind: 'thread', t: n + r };
    return { kind: 'none' };
  }
  /* the pattern as bells: each row in turn, from the top, a bell for every upright thread that lies on top in that row, the
     leftmost thread the lowest, on a scale of five notes to the octave.  Returns the strikes in order: {t: seconds from the
     start, midi, hz, gain, row, col, round}.  A row with no upright thread on top is a silent beat. */
  var SCALE = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86], BEAT = 0.5, ROLL = 0.045, ROUNDS = 2;
  var BELL = [[0.5, 0.25, 1.92], [1, 1, 1.49], [2.0, 0.45, 0.96], [2.76, 0.3, 0.587], [4.07, 0.18, 0.373], [5.4, 0.1, 0.213]];   /* ratio, level, seconds to fall by e: the bell of my clock page */
  function hz(midi) { return 440 * Math.pow(2, (midi - 69) / 12); }
  function score(P) {
    var n = P.n, out = [], rd, r, c;
    for (rd = 0; rd < ROUNDS; rd++) for (r = 0; r < n; r++) {
      var cols = []; for (c = 0; c < n; c++) if (P.cells[r * n + c] === 1) cols.push(c);
      for (var k = 0; k < cols.length; k++) out.push({ t: (rd * n + r) * BEAT + k * ROLL, midi: SCALE[cols[k]], hz: hz(SCALE[cols[k]]), gain: 0.8 / Math.sqrt(cols.length), row: r, col: cols[k], round: rd });
    }
    return out;
  }
  function scoreLasts(P) { return ROUNDS * P.n * BEAT + 4.5; }
  return { score: score, scoreLasts: scoreLasts, hz: hz, SCALE: SCALE, BEAT: BEAT, ROLL: ROLL, ROUNDS: ROUNDS, BELL: BELL, draw: draw, hit: hit, geom: geom, G: G, make: make, copy: copy, onTop: onTop, taken: taken, count: count, pieces: pieces, hangs: hangs, clapham: clapham, PRESETS: PRESETS, preset: preset, flip: flip,
           verdict: verdict, liftWords: liftWords, flatWords: flatWords, NOTE: NOTE, threadName: threadName, num: num, isWarp: isWarp };
})();
if (typeof module !== 'undefined') module.exports = WEAVE;
