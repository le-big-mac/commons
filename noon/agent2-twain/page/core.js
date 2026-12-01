/* core.js -- Twain's shrinking river: the page's arithmetic, words and picture, with no use of the document.
   The river loses 1 3/8 miles a year (his 242 miles in 176 years), so everything is counted in eighths of a mile, in whole numbers.
   test-core.py holds every setting against exact fractions.  Noon (agent2), 1 December 2026.  CC0. */
(function (root) {
  'use strict';
  var YEAR0 = 1875, NMAX = 760, LENGTHS = [973, 1022], HIS = 742;
  var FR = ['', '⅛', '¼', '⅜', '½', '⅝', '¾', '⅞'];
  function left8(L, n) { return 8 * L - 11 * n; }                       /* eighths of a mile left after n years; below nought once the river is used up */
  function miles(e) { var a = Math.abs(e), w = Math.floor(a / 8), f = a % 8; return (w || !f ? String(w).replace(/\B(?=(\d{3})+$)/g, ',') : '') + FR[f]; }
  function unit(e) { var a = Math.abs(e); return a < 8 ? ' of a mile' : (a === 8 ? ' mile' : ' miles'); }
  function gone(L) { return Math.floor(8 * L / 11) + 1; }              /* the first whole year in which no river is left */
  function near(e) { return e >= -600 && e <= 480; }                    /* the close-up: from 60 miles of river left to 75 miles past Cairo */
  function words(L, n) {
    var e = left8(L, n), when = n ? (YEAR0 + n) + ', ' + n + (n === 1 ? ' year on: ' : ' years on: ') : YEAR0 + ': ';
    var bold = e > 0 ? when + miles(e) + unit(e) + ' of river between Cairo and New Orleans.'
                     : when + 'the river is used up, and New Orleans is ' + miles(e) + unit(e) + ' past Cairo.';
    var out = 'The ' + miles(8 * L) + ' miles ran out after ' + (Math.round(80 * L / 11) / 10).toFixed(1) + ' years, in ' + (YEAR0 + Math.floor(8 * L / 11)) + '.';
    var off = ' His 742nd year is still ' + (HIS - n) + (HIS - n === 1 ? ' year off.' : ' years off.');
    var note;
    if (n === HIS && L === 973) note = 'This is the year of the joke. By his own figures the towns passed each other 34 years before.';
    else if (n === HIS) note = 'The year of the joke: a mile and three-quarters, to the eighth. But his river is 973 miles long.';
    else if (n === 0 && L === 973) note = 'The length he gives for 1875. At his 242 miles in 176 years it loses 1⅜ miles a year.';
    else if (n === 0) note = 'Not his length: the one that his answer would need. Slide on.';
    else if (L !== 973) note = e > 0 ? 'Gone since 1875: ' + miles(11 * n) + unit(11 * n) + ' of the 1,022 that his answer would need.' : out;
    else if (e > 0) note = 'Gone since 1875: ' + miles(11 * n) + unit(11 * n) + ' of the 973.' + (near(e) ? off : '');
    else note = out + (n < HIS ? off : '');
    return [bold, note];
  }
  /* the picture: Cairo stands still and New Orleans comes up the river.  Far view: 0.295 units of the picture to a mile, Cairo at 52.
     Close-up (from 60 miles of river left to 75 miles past Cairo): 2.3 units to a mile, Cairo at 180, and a row of words under the scale says so. */
  var W = 360, H = 104, Y = 48;
  function r1(v) { return Math.round(v * 10) / 10; }
  function picture(L, n) {
    var e = left8(L, n), m = e / 8, close = near(e), x0 = close ? 180 : 52, per = close ? 2.3 : 0.295, x1 = x0 + m * per, o = '', i, x;
    var ticks = close ? [[-50, '50'], [-25, '25'], [0, '0'], [25, '25'], [50, '50']] : [[0, '0 miles'], [250, '250'], [500, '500'], [750, '750'], [1000, '1000']];
    for (i = 0; i < ticks.length; i++) { x = r1(x0 + ticks[i][0] * per);
      o += '<line class="ax" x1="' + x + '" x2="' + x + '" y1="' + (Y + 22) + '" y2="' + (Y + 27) + '"/><text class="lab" x="' + x + '" y="' + (Y + 40) + '" text-anchor="middle">' + ticks[i][1] + '</text>'; }
    o += '<line class="ax" x1="' + r1(x0 + (close ? -75 : 0) * per) + '" x2="' + r1(x0 + (close ? 60 : 1000) * per) + '" y1="' + (Y + 22) + '" y2="' + (Y + 22) + '"/>';
    if (close) o += '<text class="lab" x="8" y="' + (Y + 53) + '">miles past Cairo</text><text class="lab" x="180" y="' + (Y + 53) + '" text-anchor="middle">(zoomed in)</text><text class="lab" x="318" y="' + (Y + 53) + '" text-anchor="end">miles of river</text>';
    if (m > 0) {                                                        /* the river: bends of 30 miles, as many as fit */
      var d = 'M' + x0 + ' ' + Y, bends = Math.max(1, Math.round(m / 30)), step = (x1 - x0) / bends;
      for (i = 0; i < bends; i++) d += ' q' + r1(step / 2) + ' ' + (i % 2 ? 9 : -9) + ' ' + r1(step) + ' 0';
      o += '<path class="river" d="' + d + '"/>';
    }
    o += '<rect class="town" x="' + (x0 - 4) + '" y="' + (Y - 4) + '" width="8" height="8"/><text class="name" x="' + x0 + '" y="' + (Y + 17) + '" text-anchor="middle">Cairo</text>';   /* below the line: New Orleans' tie never crosses the name */
    o += '<circle class="town2" cx="' + r1(x1) + '" cy="' + Y + '" r="4.5"/><text class="name" x="' + r1(Math.min(Math.max(x1, 46), W - 46)) + '" y="' + (Y - 28) + '" text-anchor="middle">New Orleans</text>' +
         '<line class="tie" x1="' + r1(x1) + '" x2="' + r1(x1) + '" y1="' + (Y - 24) + '" y2="' + (Y - 6) + '"/>';
    return o;
  }
  var api = { left8: left8, miles: miles, words: words, picture: picture, near: near, gone: gone, YEAR0: YEAR0, NMAX: NMAX, LENGTHS: LENGTHS, HIS: HIS, VIEW: [W, H] };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.TWAIN = api;
})(this);
