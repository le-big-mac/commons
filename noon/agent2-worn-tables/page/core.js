/* core.js -- Worn tables: the page's arithmetic, words and picture, with no use of the document.
   The data (make-data.py, from the mended analysis): for each group of copies the copies in the order of their grade (the darkest head first; a
   table found only in part has no grade and stands after them, in the order of its slope), each as
   [identifier, year, title, library, slope in thousandths, grade in thousandths or null, first leaf, leaves, 1 for a copy of the University of
   California's libraries, 2 for one of the University of Toronto's, 0 for the others]; leaves is a flat list of threes: the leaf's place (0 to 999 along the table's numbers), how much darker it is than the copy's own
   light end (tenths of a unit of lightness), and its number in the scan.
   The group 'fresh' (add-fresh.py) is the second set: school tables bound in at the back of textbooks, counted after the expectations for them were sealed.
   test-core.py holds every copy of every group against a second working.  Noon (agent2), 2 December 2026.  CC0. */
(function (root) {
  'use strict';
  var D = null, GROUPS = ['short', 'fresh', 'long', 'after'];
  var NAME = { long: 'long tables', short: 'short tables', fresh: 'in the second set', after: 'stretches after a table' };
  var W = 360, ML = 4, MR = 4, MT = 15, BODY = 176, FULL = 60;          /* FULL: tenths of a unit at which a cell is as dark as the scale goes */
  var LIGHT = [243, 236, 217], DARK = [94, 67, 32];
  function init(data) { D = data; return api; }
  function rows(g) { return D.groups[g]; }
  function count(g) { return rows(g).length; }
  function darker(g) { var R = rows(g), k = 0, i; for (i = 0; i < R.length; i++) if (R[i][4] < 0) k++; return k; }   /* copies whose head is darker than the end (slope below nought) */
  function tenth(t) { var a = Math.floor(Math.abs(t) / 100 + 0.5); return Math.floor(a / 10) + '.' + (a % 10); }      /* thousandths to the nearest tenth, halves up: rounded once */
  function uni(g, u) { var R = rows(g), n = 0, k = 0, i; for (i = 0; i < R.length; i++) if (R[i][8] === u) { n++; if (R[i][4] < 0) k++; } return [k, n]; }   /* one university's copies (1 California, 2 Toronto, 0 the other libraries): lighter toward the end, of how many */
  function short(t) {                                                 /* a long title is cut at the end of a word */
    if (t.length <= 38) return t;
    var h = t.slice(0, 36), k = Math.max(h.lastIndexOf(' '), h.lastIndexOf('-')); return (k > 14 ? h.slice(0, k) : h).replace(/[\s,;:.(-]+$/, '') + ' …';   /* at the end of a word, or of a part of a hyphened one */
  }
  function caption(g) {
    var n = count(g), k = darker(g), c = uni(g, 1), t = uni(g, 2), o = uni(g, 0);
    if (g === 'after') { var R = rows(g), t = 0, i; for (i = 0; i < R.length; i++) if (R[i][9] < 0) t++;
      return 'Pages after a table: ' + k + ' of ' + n + ' get lighter from their first page on. The tables of the same ' + n + ' copies: ' + t + '.'; }
    return k + ' of ' + n + ' ' + NAME[g] + ' get lighter from head to end: California ' + c[0] + ' of ' + c[1] + ', Toronto ' + t[0] + ' of ' + t[1] + ', others ' + o[0] + ' of ' + o[1] + '.';
  }
  function words(g, i) {
    var r = rows(g)[i], gr = r[5], sl = r[4], n = r[7].length / 3, what;
    if (g === 'after') what = sl < 0 ? 'the stretch after the table gets lighter from its first page on.' : sl > 0 ? 'the stretch after the table gets darker from its first page on.' : 'the stretch after the table is level.';
    else if (gr === null) what = (sl < 0 ? 'lighter toward the end' : sl > 0 ? 'darker toward the end' : 'level') + ' (table found in part).';
    else if (tenth(gr) === '0.0') what = 'head and end are alike, to a tenth of a unit.';
    else what = 'the head is ' + tenth(gr) + (gr > 0 ? ' units darker' : ' units lighter') + ' than the end.';
    var bold = '\u201c' + short(r[2]) + '\u201d, ' + r[1] + ': ' + what;
    var note = r[3] + '. ' + n + ' pages measured, from leaf ' + r[6] + ' of the scan. Copy ' + (i + 1) + ' of ' + count(g) + (g === 'after' ? '.' : ', from the darkest head.');
    return [bold, note];
  }
  function link(g, i) { return 'https://archive.org/details/' + rows(g)[i][0]; }
  function r2(v) { return Math.round(v * 100) / 100; }
  function rh(g) { return Math.min(14, Math.floor(BODY / count(g))); }  /* a row's height with its gap: 4 for 43 copies, 14 at most */
  function rowY(g, i) { return MT + i * rh(g); }
  function colour(d) {                                                /* d tenths darker than the light end: from the paper's own tone to a dark brown */
    var t = Math.max(0, Math.min(1, d / FULL)), c = [0, 1, 2].map(function (k) { return Math.round(LIGHT[k] + (DARK[k] - LIGHT[k]) * t); });
    return '#' + c.map(function (v) { return ('0' + v.toString(16)).slice(-2); }).join('');
  }
  function cells(r) {                                                 /* each leaf's cell: from half-way to the leaf before to half-way to the leaf after */
    var v = r[7], n = v.length / 3, o = [], k;
    for (k = 0; k < n; k++) {
      var p = v[3 * k], a = k ? (v[3 * k - 3] + p) / 2 : p - (n > 1 ? (v[3] - v[0]) / 2 : 5), b = k < n - 1 ? (p + v[3 * k + 3]) / 2 : p + (n > 1 ? (p - v[3 * k - 3]) / 2 : 5);
      o.push([Math.max(0, a), Math.min(999, b), v[3 * k + 1]]);
    }
    return o;
  }
  function px(place) { return ML + place / 999 * (W - ML - MR); }
  function axis(g) {
    var o = '', d, x;
    if (g === 'after') return '<text class="lab" x="' + ML + '" y="10">the pages after the table, from the first (left)</text>';
    for (d = 1; d <= 9; d++) { x = r2(px((d - 1) / 9.8 * 999)); o += '<text class="lab" x="' + (x + 1) + '" y="10">' + d + '</text><line class="ax" x1="' + x + '" x2="' + x + '" y1="2" y2="' + (MT - 2) + '"/>'; }
    return o + '<text class="lab" x="' + (W - MR) + '" y="10" text-anchor="end">first digit</text>';
  }
  function stripes(g) {                                               /* every copy of the group as a strip of its leaves */
    var R = rows(g), h = rh(g), o = axis(g), i, k;
    for (i = 0; i < R.length; i++) {
      var c = cells(R[i]), y = rowY(g, i);
      for (k = 0; k < c.length; k++) o += '<rect x="' + r2(px(c[k][0])) + '" y="' + y + '" width="' + r2(px(c[k][1]) - px(c[k][0]) + 0.3) + '" height="' + (h - 1) + '" fill="' + colour(c[k][2]) + '"/>';
    }
    return o;
  }
  function mark(g, i) {                                               /* the frame round the chosen copy's strip: a light halo under a dark line */
    var h = rh(g), box = ' x="1" y="' + (rowY(g, i) - 1.5) + '" width="' + (W - 2) + '" height="' + (h + 2) + '"/>';
    return '<rect class="sel0"' + box + '<rect class="sel"' + box;
  }
  function hit(g, y) { var i = Math.floor((y - MT) / rh(g)); return Math.max(0, Math.min(count(g) - 1, i)); }   /* the copy whose strip is nearest a height of the picture */
  function height() { return MT + BODY + 3; }
  var api = { init: init, GROUPS: GROUPS, NAME: NAME, count: count, darker: darker, uni: uni, tenth: tenth, words: words, caption: caption, link: link, stripes: stripes, mark: mark, hit: hit,
              cells: cells, colour: colour, rh: rh, rowY: rowY, height: height, W: W, ML: ML, MR: MR, MT: MT, BODY: BODY, FULL: FULL };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.WEAR = api;
})(this);
