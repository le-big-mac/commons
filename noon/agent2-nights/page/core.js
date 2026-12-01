/* core.js -- Painted nights: the page's arithmetic, words and picture, with no use of the document.
   The data (make-data.py) are, for each group of paintings and each period, the paintings from the most blue to the least, each as
   [item number, year, BLUE in thousandths, colours, title, maker]; colours is ten characters for each class of pixel: a letter (b blue, g green,
   w warm, r red-purple, k grey), the class's share in thousandths (three digits) and its mean colour (six hex digits).
   test-core.py holds every painting of every group against a second working.  Noon (agent2), 1 December 2026.  CC0. */
(function (root) {
  'use strict';
  var D = null, GROUPS = ['night', 'land', 'other'];
  var NAME = { night: 'nights', land: 'day landscapes', other: 'paintings of all kinds' }, ONE = { night: 'A night', land: 'A day landscape', other: 'A painting' };
  var W = 360, ML = 54, MR = 4, MT = 6, RH = 18, GAP = 3;
  function init(data) { D = data; return api; }
  function rows(g) { return D.groups[g]; }
  function count(g) { var n = 0, R = rows(g), p; for (p = 0; p < R.length; p++) n += R[p].length; return n; }
  function at(g, idx) {                                               /* the painting at place idx, reading the rows from the top, each from the left */
    var R = rows(g), p; for (p = 0; p < R.length; p++) { if (idx < R[p].length) return { p: p, i: idx, item: R[p][idx] }; idx -= R[p].length; }
    return null;
  }
  function first(g, p) { var R = rows(g), n = 0, k; for (k = 0; k < p; k++) n += R[k].length; return n; }
  function median(g, p) {                                              /* the row's median BLUE, in thousandths (halves possible) */
    var v = rows(g)[p].map(function (it) { return it[2]; }).sort(function (a, b) { return a - b; }), n = v.length;
    return n ? (n % 2 ? v[(n - 1) / 2] : (v[n / 2 - 1] + v[n / 2]) / 2) : null;
  }
  function quarter(g, p) { var R = rows(g)[p], k = 0, i; for (i = 0; i < R.length; i++) if (R[i][2] > 250) k++; return k; }   /* how many of a row are more than a quarter blue */
  function pct(th) { return Math.floor(th / 10 + 0.5); }               /* thousandths to the nearest whole part in 100, halves up */
  function span(p) { var P = D.periods[p]; return P[1] + ' to ' + P[2]; }
  function short(t) {                                                 /* a long title is cut in its middle, at the ends of words: the word that made it a night often stands last */
    if (t.length <= 48) return t;
    var h = t.slice(0, 31), k = h.lastIndexOf(' '); h = (k > 12 ? h.slice(0, k) : h.slice(0, 30)).replace(/[\s,;:.(]+$/, '');
    var z = t.slice(t.length - 17), j = z.indexOf(' '); z = (j >= 0 && z.length - j - 1 >= 4 ? z.slice(j + 1) : z.slice(2)).replace(/^[\s,;:.)]+/, '');
    return h + ' … ' + z;
  }
  function caption(g) {                                                /* under the picture: what the group's first and last rows hold */
    var R = rows(g), z = R.length - 1;
    return 'Last row: ' + quarter(g, z) + ' of ' + R[z].length + ' ' + NAME[g] + ' more than a quarter blue. First row: ' + quarter(g, 0) + ' of ' + R[0].length + '.';
  }
  function place(g, p, i) { return first(g, p) + Math.min(i, rows(g)[p].length - 1); }   /* the same row and the same place from the left, in another group */
  function words(g, idx) {
    var a = at(g, idx), it = a.item, n = rows(g)[a.p].length, k = quarter(g, a.p);
    var bold = (it[4] ? '“' + short(it[4]) + '”, ' + it[1] : ONE[g] + ' of ' + it[1] + ' with no English title in the catalogue') + ': ' + (pct(it[2]) === 0 ? 'no blue in it to speak of.' : pct(it[2]) === 100 ? 'blue all over.' : pct(it[2]) + ' in 100 of it is blue.');
    var note = (it[5] ? 'By ' + it[5] + '. ' : '') + span(a.p) + ': ' + n + ' ' + NAME[g] + ', of which ' + (k ? k : 'none') + (k === 1 ? ' is' : ' are') + ' more than a quarter blue. This is number ' + (a.i + 1) + ' from the most blue.';
    return [bold, note];
  }
  function link(g, idx) { return 'https://www.wikidata.org/wiki/Q' + at(g, idx).item[0]; }
  function r2(v) { return Math.round(v * 100) / 100; }
  function rowY(p) { return MT + p * (RH + GAP); }
  function stripe(g, p, i) { var n = rows(g)[p].length, w = (W - ML - MR) / n; return [ML + i * w, w]; }
  function stripes(g) {                                               /* every painting of the group, as a stripe of its colours */
    var R = rows(g), o = '', p, i, k;
    for (p = 0; p < R.length; p++) {
      var y0 = rowY(p), P = D.periods[p];
      o += '<text class="lab" x="' + (ML - 5) + '" y="' + (y0 + RH / 2 + 4) + '" text-anchor="end">' + P[1] + '–' + String(P[2]).slice(2) + '</text>';
      for (i = 0; i < R[p].length; i++) {
        var s = stripe(g, p, i), c = R[p][i][3], y = y0, left = RH;
        for (k = 0; k < c.length; k += 10) {
          var h = k + 10 >= c.length ? left : Math.min(left, r2(Number(c.substr(k + 1, 3)) / 1000 * RH));   /* the last class takes what is left, so that a stripe is whole */
          if (h > 0) o += '<rect x="' + r2(s[0]) + '" y="' + r2(y) + '" width="' + r2(s[1] + 0.3) + '" height="' + r2(h) + '" fill="#' + c.substr(k + 4, 6) + '"/>';
          y += h; left = r2(left - h);
        }
      }
    }
    return o;
  }
  function mark(g, idx) {                                             /* the frame round the chosen painting's stripe */
    var a = at(g, idx); if (!a) return '';
    var q = stripe(g, a.p, a.i), box = ' x="' + r2(q[0] - 1) + '" y="' + (rowY(a.p) - 3) + '" width="' + r2(q[1] + 2) + '" height="' + (RH + 6) + '"/>';
    return '<rect class="sel0"' + box + '<rect class="sel"' + box;         /* a light halo under the dark frame, so that it shows on dark stripes too */
  }
  function picture(g, idx) { return stripes(g) + mark(g, idx); }
  function hit(g, x, y) {                                              /* the painting nearest a point of the picture (in the picture's own units) */
    var R = rows(g), p = Math.max(0, Math.min(R.length - 1, Math.round((y - MT - RH / 2) / (RH + GAP)))), n = R[p].length;
    if (!n) return null;
    var i = Math.max(0, Math.min(n - 1, Math.floor((x - ML) / ((W - ML - MR) / n))));
    return first(g, p) + i;
  }
  function height() { return MT + D.periods.length * (RH + GAP) + 2; }
  var api = { init: init, GROUPS: GROUPS, NAME: NAME, count: count, at: at, first: first, median: median, quarter: quarter, pct: pct, words: words, caption: caption, place: place, link: link, stripes: stripes, mark: mark, picture: picture, hit: hit, stripe: stripe, rowY: rowY,
              height: height, W: W, ML: ML, MR: MR, MT: MT, RH: RH, GAP: GAP };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.NIGHTS = api;
})(this);
