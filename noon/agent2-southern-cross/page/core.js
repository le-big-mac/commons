/* core.js -- Which flag has the Southern Cross right?  The page's arithmetic, words and picture, with no use of the document.
   The data (make-data.py): the sky's beta, delta and epsilon Crucis and each flag's, PINNED: turned and scaled until alpha is at (0, 0) and gamma at
   (0, 10000), in ten-thousandths of the Cross's height (its long limb), x toward the fly (west in the sky, as a watcher on the ground sees it), y up.
   A flag: [name, beta, delta, epsilon or null, 1 if shown in a mirror, best-fit leftover in tenths of a hundredth, angle of the limbs in tenths of a
   degree, short limb in ten-thousandths of the long, the law, how far beta, delta and epsilon are off in tenths of a hundredth].  test-core.py holds every flag against a second working.
   Noon (agent2), 2 December 2026.  CC0. */
(function (root) {
  'use strict';
  var D = null, KEYS = ['b', 'd', 'e'], GREEK = { a: 'α', b: 'β', g: 'γ', d: 'δ', e: 'ε' }, WORD = { b: 'beta', d: 'delta', e: 'epsilon' };
  var W = 360, H = 236, UNIT = 190, X0 = 180, Y0 = 218;                  /* the picture: alpha at (X0, Y0), gamma UNIT above it */
  function init(data) { D = data; return api; }
  function count() { return D.flags.length; }
  function flag(i) { return D.flags[i]; }
  function name(i) { var f = flag(i); return f[0] + (f[4] ? ', in a mirror' : ''); }
  function label(i) { var f = flag(i); return f[0] + (f[4] ? ', mirrored' : ''); }
  function star(i, k) { return k === 'a' ? [0, 0] : k === 'g' ? [0, 10000] : flag(i)[KEYS.indexOf(k) + 1]; }
  function sky(k) { return k === 'a' ? [0, 0] : k === 'g' ? [0, 10000] : D.sky[k]; }
  function off(i, k) { var v = flag(i)[9][KEYS.indexOf(k)]; return v === null ? null : v / 10; }   /* hundredths of the Cross's height, as make-data.py worked them from the unrounded places */
  function offDrawn(i, k) { var p = star(i, k), q = sky(k); return p ? Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])) / 100 : null; }   /* the same from the places as drawn: the test holds the two together */
  function one(v) { var t = Math.floor(Math.abs(v) * 10 + 0.5); return Math.floor(t / 10) + '.' + (t % 10); }          /* to one decimal, halves up, rounded once */
  function worst(i) { var w = -1, kk = null, k; for (k = 0; k < 3; k++) { var o = off(i, KEYS[k]); if (o !== null && o > w) { w = o; kk = KEYS[k]; } } return [w, kk]; }   /* the star furthest off, and how far */
  function backward(i) { var b = star(i, 'b'); return b[0] > 0; }        /* beta on the fly side: the Cross as seen from outside the sky */
  function two(v) { var t = Math.floor(v / 100 + 0.5); return Math.floor(t / 100) + '.' + (t % 100 < 10 ? '0' : '') + (t % 100); }   /* ten-thousandths to two decimals, halves up, rounded once */
  function words(i) {
    var f = flag(i), parts = [], k, bold, note;
    for (k = 0; k < 3; k++) { var o = off(i, KEYS[k]); if (o !== null) parts.push(GREEK[KEYS[k]] + ' ' + one(o)); }
    if (backward(i)) bold = name(i) + ': left and right are swapped. The flag shows the sky as a globe seen from outside.';
    else { var w = worst(i); bold = name(i) + ': ' + WORD[w[1]] + ' (' + GREEK[w[1]] + ') is furthest off, by ' + one(w[0]) + ' hundredths of the Cross’s height.'; }
    note = (backward(i) ? 'Press “' + f[0] + ', mirrored” to see it in a mirror. ' : 'Off by: ' + parts.join(', ') + ' hundredths' + (f[3] ? '. ' : ' (this flag has no ε). ')) +
      'Limbs at ' + one(f[6] / 10) + '° (the sky’s: ' + one(D.sky.angle / 10) + '°); short limb ' + two(f[7]) + ' of the long (the sky’s: ' + two(D.sky.short) + '). From ' + f[8] + '.';
    return [bold, note];
  }
  function r2(v) { return Math.round(v * 100) / 100; }
  function px(p) { return [r2(X0 + p[0] / 10000 * UNIT), r2(Y0 - p[1] / 10000 * UNIT)]; }
  function starPath(c, R) {                                             /* a five-pointed star, one point up */
    var o = '', j; for (j = 0; j < 10; j++) { var r = j % 2 ? R * 0.382 : R, t = Math.PI * j / 5; o += (j ? 'L' : 'M') + r2(c[0] + r * Math.sin(t)) + ' ' + r2(c[1] - r * Math.cos(t)); } return o + 'Z';
  }
  function scene(i) {
    var o = '<rect class="night" x="0" y="0" width="' + W + '" height="' + H + '" rx="4"/><text class="pin" x="' + (W - 8) + '" y="18" text-anchor="end">top and bottom stars matched</text>', all = ['g', 'a', 'b', 'd', 'e'], k;
    for (k = 0; k < all.length; k++) {                                  /* the sky: a ring and its letter, the letter on the side away from the flag's star */
      var q = px(sky(all[k])), st = star(i, all[k]), a0 = st ? px(st) : q, vx = q[0] - a0[0], vy = q[1] - a0[1], len = Math.sqrt(vx * vx + vy * vy), lx, ly;
      if (len < 3 || backward(i)) {                                    /* where the stars are swapped each letter keeps its usual place */ if (all[k] === 'b' || all[k] === 'd') { lx = q[0]; ly = q[1] + 25; } else { lx = q[0] - 18; ly = q[1] + 5; } }
      else { lx = q[0] + vx / len * 19; ly = q[1] + vy / len * 19 + 5; }
      o += '<circle class="ring" cx="' + q[0] + '" cy="' + q[1] + '" r="' + (all[k] === 'e' ? 6 : 9) + '"/><text class="gk" x="' + r2(lx) + '" y="' + r2(ly) + '" text-anchor="middle">' + GREEK[all[k]] + '</text>';
    }
    for (k = 0; k < all.length; k++) {                                  /* the flag: a line from each star to its ring, then the star */
      var p = star(i, all[k]); if (!p) continue; var a = px(p), b = px(sky(all[k]));
      if (all[k] !== 'a' && all[k] !== 'g') o += '<line class="' + (backward(i) ? 'swap' : 'miss') + '" x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '"/>';
      o += '<path class="star" d="' + starPath(a, all[k] === 'e' ? 5 : 7.5) + '"/>';
    }
    return o;                                                             /* an orange line is a miss; where left and right are swapped the lines are pale and broken: they show the swap */
  }
  var api = { init: init, count: count, name: name, label: label, star: star, sky: sky, off: off, offDrawn: offDrawn, one: one, worst: worst, backward: backward, words: words, scene: scene, px: px, W: W, H: H, UNIT: UNIT, X0: X0, Y0: Y0, KEYS: KEYS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.CRUX = api;
})(this);
