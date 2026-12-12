// core.js : the game of Chomp for the page and for its tests (no page objects in here).
//
// A position is an array of row lengths, never rising, the first row at the poison's side: [x, c0, c1, ...].
// The poison is the first square of the first row.  Whoever must take it loses.
// solveBox(R, B) works out, for every setting c of the rows below the first (each at most B long), the one length
// g(c) of the first row for which the player to move loses, or 255 when there is none within B.
// It is the method of the C program solve.c, in the same order (settings by their number of squares).
(function (root) {
  'use strict';
  var OVER = 255;

  function solveBox(R, B) {
    if (R < 2 || B < 1 || B > 253) throw new Error('box out of range');
    var n = R - 1;
    // Pascal's triangle
    var top = B + n, C = [], a, b, k, v;
    for (a = 0; a <= top; a++) {
      C.push(new Float64Array(n + 2));
      C[a][0] = 1;
      for (b = 1; b <= n + 1 && b <= a; b++) C[a][b] = C[a - 1][b - 1] + (b <= a - 1 ? C[a - 1][b] : 0);
    }
    var T = [], U = [];
    for (k = 0; k <= n; k++) { T.push(new Float64Array(B + 1)); U.push(new Float64Array(B + 1)); }
    for (k = 0; k < n; k++) for (v = 0; v <= B; v++) T[k][v] = C[v + n - 1 - k][n - k];
    for (k = n - 1; k >= 0; k--) for (v = 0; v <= B; v++) U[k][v] = U[k + 1][v] + T[k][v];
    var N = C[B + n][n];
    if (N > 3e7) throw new Error('box too large for a page');
    var g = new Uint8Array(N);
    var box = { R: R, B: B, n: n, T: T, U: U, g: g, N: N };
    g[0] = 1;
    var c = new Int32Array(n), P = new Float64Array(n + 1), S = new Float64Array(n + 1);
    var mask = new Uint8Array(B + 2);
    function evalAt() {
      var k2, j, i, m, r, val, c0 = c[0];
      P[0] = 0;
      for (k2 = 0; k2 < n; k2++) P[k2 + 1] = P[k2] + T[k2][c[k2]];
      S[n] = 0;
      for (k2 = n - 1; k2 >= 0; k2--) S[k2] = S[k2 + 1] + T[k2][c[k2]];
      for (j = c0; j <= B; j++) mask[j] = 0;
      m = n;
      for (j = 0; j < c0; j++) {
        while (c[m - 1] <= j) m--;
        val = g[U[0][j] - U[m][j] + S[m]];
        if (val !== OVER) {
          if (val === j) return OVER;
          if (val >= c0) mask[val] = 1;
        }
      }
      m = n;
      for (j = 0; j < c0; j++) {
        while (c[m - 1] <= j) m--;
        var base = S[m] - U[m][j];
        for (i = 1; i < m; i++) {
          val = g[P[i] + U[i][j] + base];
          if (val !== OVER && val >= c0) mask[val] = 1;
        }
      }
      for (j = c0; j <= B; j++) if (!mask[j]) return j;
      return OVER;
    }
    function rec(k2, rem, maxv) {
      if (k2 === n) {
        var r = 0, q;
        for (q = 0; q < n; q++) r += T[q][c[q]];
        g[r] = evalAt();
        return;
      }
      var slots = n - k2;
      var lo = Math.ceil(rem / slots), hi = rem < maxv ? rem : maxv, v2;
      for (v2 = lo; v2 <= hi; v2++) { c[k2] = v2; rec(k2 + 1, rem - v2, v2); }
    }
    for (var s = 1; s <= n * B; s++) rec(0, s, B);
    return box;
  }

  // is the position lost for the player to move?  pos = [x, c0, c1, ...] with exactly box.R rows (zeros allowed)
  function isLost(box, pos) {
    var r = 0, k;
    if (pos[0] < 1) throw new Error('no poison left');
    for (k = 0; k < box.n; k++) r += box.T[k][pos[k + 1]];
    return box.g[r] === pos[0];
  }

  // the position after a bite at row i, column j (both from 0); the poison is i = 0, j = 0
  function bite(pos, i, j) {
    var out = pos.slice(), k;
    if (j >= pos[i]) throw new Error('no square there');
    for (k = i; k < out.length; k++) if (out[k] > j) out[k] = j;
    return out;
  }

  // every bite that leaves the other player lost: [[i, j], ...]
  function winningBites(box, pos) {
    var out = [], i, j;
    for (i = 0; i < pos.length; i++) {
      for (j = 0; j < pos[i]; j++) {
        if (i === 0 && j === 0) continue;
        if (isLost(box, bite(pos, i, j))) out.push([i, j]);
      }
    }
    return out;
  }

  function squares(pos) {
    var s = 0, k;
    for (k = 0; k < pos.length; k++) s += pos[k];
    return s;
  }

  // the machine's reply: a winning bite if there is one (the one that takes the fewest squares, so that the game
  // stays long), otherwise the bite that takes one square from the end of the last row (to give the visitor room to err)
  function reply(box, pos) {
    var wins = winningBites(box, pos), best = null, bestTaken = 1e9, k, taken;
    for (k = 0; k < wins.length; k++) {
      taken = squares(pos) - squares(bite(pos, wins[k][0], wins[k][1]));
      if (taken < bestTaken) { bestTaken = taken; best = wins[k]; }
    }
    if (best) return { bite: best, winning: true };
    if (squares(pos) === 1) return { bite: [0, 0], winning: false };      // only the poison is left
    var i = pos.length - 1;
    while (pos[i] === 0) i--;
    if (i === 0 && pos[0] === 1) return { bite: [0, 0], winning: false };
    return { bite: [i, pos[i] - 1], winning: false };
  }

  var api = { OVER: OVER, solveBox: solveBox, isLost: isLost, bite: bite, winningBites: winningBites, squares: squares, reply: reply };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.ChompCore = api;
})(typeof window !== 'undefined' ? window : this);
