// core.js -- the page's arithmetic and words, with no page in it (tested by test-core.py against make-numbers.py's own figures).
// DATA = page-data.json: for each of seven feasts, how often each day from two days before the feast to fifteen days after it is
// named as a fair's date in the lists of 1792 and 1816 (a fair set on the day, or reckoned from it), and, of the dates on the old
// day that could be followed from one list into the other, how many are a day later.
var FAIRS = (function () {
  var D = null, W = 360, LEFT = 8, COL = 19, BARW = 13, TOP = [36, 138], H = 74, KEY = [2, 13, 14];
  function init(data) { D = data; }
  function count() { return D.feasts.length; }
  function step(i, d) { var n = count(); return ((i + d) % n + n) % n; }
  function feast(i) { return D.feasts[i]; }
  function title(i) { var f = feast(i); return f.name + ', ' + f.own; }
  function peak(i) { var f = feast(i), m = 0; D.editions.forEach(function (ed) { f.counts[ed].forEach(function (c) { if (c > m) m = c; }); }); return m; }
  function times(n) { return n === 1 ? 'once' : n + ' times'; }
  // the bars of one feast: two panels, one for each list; the three named days (the feast, eleven days on, twelve days on) are 'key'
  function bars(i) {
    var f = feast(i), m = peak(i), out = [];
    D.editions.forEach(function (ed, p) {
      var base = TOP[p] + H, list = [];
      f.counts[ed].forEach(function (c, k) {
        var h = c === 0 ? 0 : Math.max(2, Math.round(H * c / m * 10) / 10);
        list.push({ k: k, x: LEFT + k * COL + (COL - BARW) / 2, y: base - h, w: BARW, h: h, key: KEY.indexOf(k) >= 0, later: k === 14, count: c, label: f.labels[k] });
      });
      out.push({ ed: ed, top: TOP[p], base: base, bars: list });
    });
    return out;
  }
  function column(k) { return { x: LEFT + k * COL, w: COL }; }
  // the sentence under the picture for a feast, and the line for one day when a bar is touched
  function sentence(i) {
    var f = feast(i), a = f.counts['1792'], b = f.counts['1816'];
    return f.name + ' is ' + f.own + ', the first blue bar. Eleven days later is ' + f.old + ', named ' + times(a[13]) + ' in the list of 1792 and ' + times(b[13]) + ' in that of 1816. The day after, ' +
      f.later + ', in orange, goes from ' + a[14] + ' to ' + b[14] + '. Following single dates from one list into the other: of ' + f.followed + ' on ' + f.old + ', ' + f.later_day +
      (f.later_day === 1 ? ' is' : ' are') + ' on the day after in 1816.';
  }
  // the tallest grey bar of the upper row, if it is another feast's old day and at least a third as tall as the tallest bar: a word for it
  function greyLabel(i) {
    var f = feast(i), a = f.counts['1792'], best = -1;
    for (var k = 0; k < a.length; k++) if (KEY.indexOf(k) < 0 && f.notes[k] && f.notes[k].indexOf('eleven days after ') === 0 && (best < 0 || a[k] > a[best])) best = k;
    if (best < 0 || 3 * a[best] < peak(i)) return null;
    return { k: best, text: '11 days after ' + f.notes[best].slice('eleven days after '.length) };
  }
  function rest() { return 'Grey bars are other days, some of them other saints\u2019 old days. Touch a bar to read it.'; }
  function day(i, k) {
    var f = feast(i), what = k === 2 ? ', the feast itself' : k === 13 ? ', eleven days after the feast' : k === 14 ? ', twelve days after the feast' : f.notes[k] ? ', ' + f.notes[k] : '';
    return f.labels[k] + what + ': named ' + times(f.counts['1792'][k]) + ' in the list of 1792, ' + times(f.counts['1816'][k]) + ' in that of 1816.';
  }
  function names() { return D.feasts.map(function (f) { return f.name; }); }
  return { init: init, count: count, step: step, title: title, peak: peak, bars: bars, column: column, sentence: sentence, day: day, rest: rest, greyLabel: greyLabel, names: names, KEY: KEY, W: W, H: H, TOP: TOP };
})();
if (typeof module !== 'undefined') module.exports = FAIRS;
