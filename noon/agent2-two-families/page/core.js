// core.js : the page's own reckoning, from DATA (made by make-data.py from the table of levels).  No drawing here.
// TwoCore.info(a): the bar of four rows and a columns: the row and column of its winning first bite, the middle and the
// largest fourth row among the lost positions of that width, and the family, both by the paper's rule (the middle of d/a at
// most 0.21, from 200 columns on) and by the bite (row 2 or not).  Whole numbers throughout; shares are rounded once.
var TwoCore = (function () {
  function num(x) { return String(x).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  // x/a to three decimals, half up, worked in whole numbers
  function share3(x, a) { var q = Math.floor((2000 * x + a) / (2 * a)); var f = String(q % 1000); while (f.length < 3) f = '0' + f; return Math.floor(q / 1000) + '.' + f; }
  function ok(D, a) { return a === Math.floor(a) && a >= D.first && a <= D.top; }
  function info(D, a) {
    if (!ok(D, a)) return null;
    var r = +D.row.charAt(a), t = D.t[a], med = D.med[a];
    return { a: a, row: r, col: t + 1, t: t, med: med, share: share3(med, a), family: a < 200 ? null : (med * 100 <= 21 * a ? 'LOW' : 'HIGH'), byBite: r === 2 ? 'LOW' : 'HIGH',
      maxd: D.maxd[a], maxshare: share3(D.maxd[a], a), lost: D.lost[a] };
  }
  function sentence(D, a) {
    var i = info(D, a); if (!i) return 'Pick a width from ' + D.first + ' to ' + num(D.top) + ' columns.';
    var sq = num(i.t) + (i.t === 1 ? ' square' : ' squares');
    var left = i.row === 2 ? 'It leaves row 1 whole and ' + sq + ' in each of rows 2, 3 and 4.' : (i.row === 3 ? 'It leaves rows 1 and 2 whole and ' + sq + ' in each of rows 3 and 4.' : 'It leaves rows 1, 2 and 3 whole and ' + sq + ' in row 4.');
    var s = 'A bar of four rows and ' + num(a) + ' columns: the winning first bite is in row ' + i.row + ' at column ' + num(i.col) + '. ' + left + ' ';
    s += 'This width has ' + num(i.lost) + ' lost positions; the middle one has a fourth row of ' + num(i.med) + ' squares, ' + i.share + ' of the width';
    s += i.family === null ? '.' : ': the paper’s ' + i.family + ' family.';
    s += i.row === 2 ? ' No lost position of this width has a fourth row longer than ' + num(i.t) + '.' : ' The longest fourth row among them has ' + num(i.maxd) + ' squares, ' + i.maxshare + ' of the width.';
    if (i.family === null) s += ' (The paper sorts widths into families from 200 columns on.)';
    return s;
  }
  // from 200 columns on: how many widths are LOW by the middle, how many by the bite, and at how many the two disagree
  function counts(D) {
    var c = { levels: 0, lowByMiddle: 0, lowByBite: 0, disagree: 0 };
    for (var a = 200; a <= D.top; a++) { var m = D.med[a] * 100 <= 21 * a, b = D.row.charAt(a) === '2'; c.levels++; if (m) c.lowByMiddle++; if (b) c.lowByBite++; if (m !== b) c.disagree++; }
    return c;
  }
  // the next width after a (dir +1) or before it (dir -1) whose bite lies in row 2 (want true) or does not (want false); null if none
  function next(D, a, dir, want) {
    for (var x = a + dir; x >= D.first && x <= D.top; x += dir) if ((D.row.charAt(x) === '2') === want) return x;
    return null;
  }
  return { num: num, share3: share3, info: info, sentence: sentence, counts: counts, next: next };
})();
if (typeof module !== 'undefined') module.exports = TwoCore;
