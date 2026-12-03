/* core.js -- "More often wrongly than rightly quoted": the page's arithmetic, words and pictures, with no use of the document.
   The data (make-data.py): for each of Fowler's nineteen sayings the true words and the wrong form, a short name of each, where the true words
   stand, the two forms' frequency in Google's books decade by decade (1800s to 2010s, thousand-millionths), the wrong and the true frequency in
   1900 to 1925 and in 2000 to 2019 (unrounded: a share is rounded once, here), and which form stands on
   the first button.  The author's own words are called "the original" throughout.  test-core.py holds every figure and sentence against a second working.  Noon (agent2), 3 December 2026.  CC0. */
(function (root) {
  'use strict';
  var D = null, W = 360, H = 196, ML = 30, MR = 54, MT = 16, MB = 20, AW = 360, AROW = 14, ATOP = 30, AL = 158, AR = 12;
  function init(data) { D = data; return api; }
  function count() { return D.say.length; }
  function buttons(i) { var s = D.say[i]; return s.first === 0 ? [s['true'], s.wrong] : [s.wrong, s['true']]; }      /* the two forms in the order of the buttons */
  function right(i) { return D.say[i].first === 0 ? 0 : 1; }                                                          /* which button holds the author's words */
  function share(p) { return p[0] + p[1] > 0 ? p[0] / (p[0] + p[1]) : null; }                                         /* the wrong form's share of a pair [wrong, true] */
  function in100(sh) {                                                                                                /* a share as "N in 100", rounded once, halves up */
    if (sh === null) return 'none';
    var n = Math.floor(sh * 100 + 0.5); return (n === 0 && sh > 0) ? 'fewer than 1 in 100' : (n === 100 && sh < 1) ? 'more than 99 in 100' : n + ' in 100';
  }
  function ahead(i, when) { var p = D.say[i][when]; return p[0] > p[1]; }                                             /* is the wrong form the commoner then (or now) */
  function howmany(when) { var k = 0, i; for (i = 0; i < count(); i++) if (ahead(i, when)) k++; return k; }
  function left(i) { var s = D.say[i], a = s.then[0] + s.then[1], b = s.now[0] + s.now[1]; return a > 0 ? b / a : null; }   /* both forms together, now over then */
  function per100(r) { if (r === null) return 'none'; var n = Math.floor(r * 100 + 0.5); return n < 1 ? 'fewer than 1' : String(n); }
  function verdict(i, pick) { return pick === right(i) ? 'Yes.' : 'No.'; }
  function of100(sh, wrong) {                                                                                         /* a share as "N of every 100"; the original's is what the wrong wording's leaves of 100 */
    if (sh === null) return 'none';
    if (wrong !== undefined) { var w = Math.floor(wrong * 100 + 0.5); return (w === 0 && wrong > 0) ? 'more than 99 of every 100' : (w === 100 && wrong < 1) ? 'fewer than 1 of every 100' : (100 - w) + ' of every 100'; }
    var n = Math.floor(sh * 100 + 0.5); return (n === 0 && sh > 0) ? 'fewer than 1 of every 100' : (n === 100 && sh < 1) ? 'more than 99 of every 100' : n + ' of every 100';
  }
  function other(sh) {                                                                                                /* the original's share, as what is left of 100 once the wrong form's is rounded */
    var t = in100(sh); return t === 'none' ? 'none' : t === 'fewer than 1 in 100' ? 'more than 99 in 100' : t === 'more than 99 in 100' ? 'fewer than 1 in 100' : (100 - Math.floor(sh * 100 + 0.5)) + ' in 100';
  }
  function words(i, pick) {                                                                                           /* after a guess: the answer; the two legend sentences */
    var s = D.say[i], t = share(s.then), n = share(s.now), r = left(i);
    return [verdict(i, pick) + ' The original is the ' + (right(i) === 0 ? 'first' : 'second') + ': ' + s.who + '.',
            'The wrong wording was used ' + of100(t) + ' times the saying was printed in the books of 1900 to 1925, and ' + of100(n) + ' in those of 2000 to 2019.',
            'The original was used ' + of100(t === null ? null : 1 - t, t) + ' times then, and ' + of100(n === null ? null : 1 - n, n) + ' now.'];
  }
  function lead(i) { var s = D.say[i], n = 0, first = null, k; for (k = 0; k < s.w.length; k++) if (s.w[k] > s.r[k]) { n++; if (first === null) first = D.decades[k]; } return [n, first]; }   /* in how many decades the wrong form is ahead, and the first of them */
  function note(i) {                                                                                                  /* under the legend: a caveat where one is owed, and the saying's decades */
    var s = D.say[i], L = lead(i), all = s.w.length;
    var tot = 'Counting both wordings together, the saying now turns up ' + per100(left(i)) + ' times for every 100 times then, for the same amount of print.';
    var h = L[0] === 0 ? 'The wrong wording was the more common one in none of the ' + all + ' decades since 1800.'
          : L[0] === all ? 'The wrong wording was the more common one in all ' + all + ' decades since 1800.'
          : 'The wrong wording was the more common one in ' + L[0] + ' of the ' + all + ' decades since 1800; the first was the ' + L[1] + 's.';
    return s.note ? (s.hist ? s.note + ' ' + h : s.note) : tot + ' ' + h;                                              /* a caveat takes the place of the sentence on the saying's fading */
  }
  function tally(good, done) { return done === 0 ? '' : good + ' right of ' + done; }
  function place(i) { return 'Saying ' + (i + 1) + ' of ' + count(); }
  /* the picture of one saying: two lines, decade by decade */
  function top(i) { var s = D.say[i], m = 0, k; for (k = 0; k < s.w.length; k++) m = Math.max(m, s.w[k], s.r[k]);
    var steps = [0.5, 1, 2, 4, 5, 10, 20, 40, 50, 100, 200, 400, 500, 1000]; for (k = 0; k < steps.length; k++) if (steps[k] >= m) return steps[k]; return Math.ceil(m / 1000) * 1000; }
  function r2(v) { return Math.round(v * 100) / 100; }
  function px(year) { return ML + (year - 1800) / 220 * (W - ML - MR); }
  function py(i, v) { return MT + (1 - v / top(i)) * (H - MT - MB); }
  function line(i, key) { var v = D.say[i][key], o = '', k; for (k = 0; k < v.length; k++) o += (k ? 'L' : 'M') + r2(px(D.decades[k] + 5)) + ' ' + r2(py(i, v[k])); return o; }
  function scene(i) {
    var s = D.say[i], t = top(i), o = '', k, y, n = s.w.length - 1;
    o += '<rect class="band" x="' + r2(px(1900)) + '" y="' + MT + '" width="' + r2(px(1926) - px(1900)) + '" height="' + (H - MT - MB) + '"/>';
    o += '<text class="tick" x="' + r2((px(1900) + px(1926)) / 2) + '" y="' + (MT + 10) + '" text-anchor="middle">1900–25</text>';   /* inside the band's top, where no saying's line runs (the highest reaches 0.89 of the scale there) */
    o += '<text class="tick" x="' + ML + '" y="' + (MT - 4) + '">times per billion words</text>';
    for (k = 0; k <= 2; k++) { y = r2(py(i, t * k / 2)); o += '<line class="' + (k ? 'grid' : 'axis') + '" x1="' + ML + '" x2="' + (W - MR) + '" y1="' + y + '" y2="' + y + '"/><text class="tick" x="' + (ML - 4) + '" y="' + (y + 3.5) + '" text-anchor="end">' + (t * k / 2) + '</text>'; }
    for (k = 1800; k <= 2000; k += 50) o += '<text class="tick" x="' + r2(px(k)) + '" y="' + (H - 6) + '" text-anchor="middle">' + k + '</text>';
    o += '<path class="ltrue" d="' + line(i, 'r') + '"/><path class="lwrong" d="' + line(i, 'w') + '"/>';
    var yw = py(i, s.w[n]), yt = py(i, s.r[n]), x = r2(px(D.decades[n] + 5));
    o += '<circle class="dtrue" cx="' + x + '" cy="' + r2(yt) + '" r="3"/><circle class="dwrong" cx="' + x + '" cy="' + r2(yw) + '" r="3"/>';
    var lw = yw, lt = yt; if (Math.abs(lw - lt) < 12.5) { var mid = (lw + lt) / 2; if (yw <= yt) { lw = mid - 6.25; lt = mid + 6.25; } else { lw = mid + 6.25; lt = mid - 6.25; } }   /* the two names kept apart */
    var lo = H - MB - 5, hi = MT + 4;                                                                                 /* the names stay clear of the bottom line and of each other */
    lw = Math.min(lo, Math.max(hi, lw)); lt = Math.min(lo, Math.max(hi, lt));
    if (Math.abs(lw - lt) < 12.5) { if (lw <= lt) lw = lt - 12.5; else lt = lw - 12.5; }
    o += '<text class="lab" x="' + (x + 6) + '" y="' + r2(lw + 3.5) + '">wrong</text><text class="lab" x="' + (x + 6) + '" y="' + r2(lt + 3.5) + '">original</text>';
    return o;
  }
  function blank(line1, line2) {                                                                                     /* the picture before a choice: its frame, and two lines saying what will come */
    var o = '', k, y = r2(MT + (H - MT - MB));
    o += '<line class="axis" x1="' + ML + '" x2="' + (W - MR) + '" y1="' + y + '" y2="' + y + '"/>';
    for (k = 1800; k <= 2000; k += 50) o += '<text class="tick" x="' + r2(px(k)) + '" y="' + (H - 6) + '" text-anchor="middle">' + k + '</text>';
    var cx = (ML + W - MR) / 2, cy = MT + (H - MT - MB) / 2;
    return o + '<text class="wait" x="' + cx + '" y="' + (cy - 4) + '" text-anchor="middle">' + line1 + '</text><text class="wait" x="' + cx + '" y="' + (cy + 12) + '" text-anchor="middle">' + line2 + '</text>';
  }
  function hit(x) { var k = Math.floor((x - ML) / (W - ML - MR) * 22); return Math.max(0, Math.min(21, k)); }          /* the decade under a place of the picture */
  function f1(v) { return v >= 10 ? String(Math.floor(v + 0.5)) : v >= 1 ? (Math.floor(v * 10 + 0.5) / 10).toFixed(1) : (Math.floor(v * 100 + 0.5) / 100).toFixed(2); }
  function tip(i, k) { var s = D.say[i]; return D.decades[k] + 's: wrong ' + f1(s.w[k]) + ', original ' + f1(s.r[k]); }
  function tipbox(i, k) {
    var t = tip(i, k), x = px(D.decades[k] + 5), w = t.length * 5.3 + 12, bx = Math.max(ML, Math.min(W - 4 - w, x - w / 2));
    return '<line class="hair" x1="' + r2(x) + '" x2="' + r2(x) + '" y1="' + MT + '" y2="' + (H - MB) + '"/><rect class="tipbg" x="' + r2(bx) + '" y="' + (MT + 2) + '" width="' + r2(w) + '" height="17" rx="3"/><text class="tiptx" x="' + r2(bx + 6) + '" y="' + (MT + 14) + '">' + t + '</text>';
  }
  /* the picture of all nineteen: the wrong form's share then (a ring) and now (a dot), the widest lead then at the top */
  function order() { var ix = [], i; for (i = 0; i < count(); i++) ix.push(i); ix.sort(function (a, b) { return share(D.say[b].then) - share(D.say[a].then) || a - b; }); return ix; }
  function ax(sh) { return AL + sh * (AW - AL - AR); }
  function allHeight() { return ATOP + count() * AROW + 6; }
  function all() {
    var ix = order(), o = '', j, y, s, a, b, k;
    for (k = 0; k <= 4; k++) { var x = r2(ax(k / 4)); o += '<line class="' + (k === 2 ? 'half' : 'grid') + '" x1="' + x + '" x2="' + x + '" y1="' + (ATOP - 4) + '" y2="' + (allHeight() - 4) + '"/><text class="tick" x="' + x + '" y="' + (ATOP - 8) + '" text-anchor="middle">' + (k * 25) + '</text>'; }
    o += '<text class="tick" x="' + (AW - AR) + '" y="9" text-anchor="end">of every 100 times in print, how many are the wrong wording</text>';
    for (j = 0; j < ix.length; j++) {
      s = D.say[ix[j]]; y = ATOP + j * AROW + AROW / 2; a = ax(share(s.then)); b = ax(share(s.now));
      o += '<text class="row" x="' + (AL - 8) + '" y="' + (y + 3.5) + '" text-anchor="end">' + s.sw.replace('&', '&amp;') + '</text>';
      o += '<line class="stem" x1="' + r2(a) + '" x2="' + r2(b) + '" y1="' + y + '" y2="' + y + '"/><circle class="ring" cx="' + r2(a) + '" cy="' + y + '" r="4.6"/><circle class="dot" cx="' + r2(b) + '" cy="' + y + '" r="3"/>';   /* the dot is the smaller: it shows inside the ring where the two fall together */
    }
    return o;
  }
  function n100(sh) { if (sh === null) return ''; var n = Math.floor(sh * 100 + 0.5); return (n === 0 && sh > 0) ? 'under 1' : (n === 100 && sh < 1) ? 'over 99' : String(n); }
  function table() {                                                                                                  /* every saying: the two short names; of 100 printings how many are wrong, then, now, and in the newspapers */
    var ix = order(), o = [], j, s;
    for (j = 0; j < ix.length; j++) { s = D.say[ix[j]]; o.push([s.sw, s.st, n100(share(s.then)), n100(share(s.now)), s.mark]); }   /* the two short names; of 100 printings how many are wrong, then and now; a mark where one is owed */
    return o;
  }
  var api = { init: init, count: count, buttons: buttons, right: right, share: share, in100: in100, ahead: ahead, howmany: howmany, left: left, per100: per100, verdict: verdict, words: words, other: other, of100: of100, blank: blank, n100: n100, lead: lead, note: note, tally: tally, place: place,
              top: top, scene: scene, hit: hit, tip: tip, tipbox: tipbox, order: order, all: all, allHeight: allHeight, table: table, W: W, H: H, AW: AW, ML: ML, MR: MR, MT: MT, MB: MB };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.QUOTE = api;
})(this);
