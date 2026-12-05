// core.js -- what the page "The ruler in the list" reckons and says, with no page in it (so that node can test it).
(function (root) { 'use strict';
  var A = {}; A.DATA = /*DATA*/null/*END*/;
  A.GUESS = ['FIN', 'ESP']; A.STEPS = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20];          // the slider's openings: 0.5 km doubled ten times (every other one of the twenty-one measured)
  A.START = 7;                                                                          // the slider opens at 64 km
  A.LOCKED = 'The measuring opens when you have guessed.';
  A.c = function (code) { for (var i = 0; i < A.DATA.countries.length; i++) if (A.DATA.countries[i].code === code) return A.DATA.countries[i]; return null; };
  A.fmt = function (x) { var s = String(Math.round(x)), o = ''; while (s.length > 3) { o = ',' + s.slice(-3) + o; s = s.slice(0, -3); } return s + o; };
  A.km = function (x) { return (x > 0 && x < 100 && x !== Math.round(x) ? String(x) : A.fmt(x)) + ' km'; };
  A.open = function (k) { var r = A.DATA.rulers[k]; return (r === Math.round(r) ? String(r) : String(r)) + ' km'; };
  A.s = function (name) { return name + '’s'; };
  A.cross = function (a, b) {           // the openings at which two countries' lengths are equal (a straight line in logarithms between neighbouring openings)
    var out = [], R = A.DATA.rulers, k, d0, d1;
    for (k = 0; k < R.length - 1; k++) {
      if (Math.min(a.L[k], b.L[k], a.L[k + 1], b.L[k + 1]) <= 0) continue;
      d0 = Math.log(a.L[k] / b.L[k]); d1 = Math.log(a.L[k + 1] / b.L[k + 1]);
      if (d0 * d1 < 0) out.push(Math.exp(Math.log(R[k]) + d0 / (d0 - d1) * Math.log(R[k + 1] / R[k])));
    }
    return out;
  };
  A.times = function (big, small) { var q = big / small, q1 = Math.round(q * 10) / 10; return q < 1.05 ? null : q1 < 10 ? q1.toFixed(1) : A.fmt(q); };
  A.verdict = function (pick) {
    var f = A.c('FIN'), e = A.c('ESP'), R = A.DATA.rulers, fine = 0, wide = 14, p = A.c(pick), k, finTo = -1, espFrom = -1;
    for (k = 0; k < R.length; k++) { if (f.L[k] > e.L[k]) finTo = k; else if (espFrom < 0) espFrom = k; }          // Finland the longer up to one step, Spain from the next
    var up = 'at every step tried from ' + A.open(espFrom) + ' up to ' + A.open(R.length - 1), down = 'at every one from ' + A.open(finTo) + ' down to ' + A.open(0);
    return 'It depends on how finely you measure. Step round both coasts on a map with a pair of dividers (the two-pointed tool) set ' + A.open(fine) + ' apart, and ' + A.s(f.name) + ' comes to ' + A.km(f.L[fine]) + ', ' + A.s(e.name) + ' to ' + A.km(e.L[fine]) +
      '. Set them ' + A.open(wide) + ' apart, and ' + A.s(f.name) + ' comes to ' + A.km(f.L[wide]) + ', ' + A.s(e.name) + ' to ' + A.km(e.L[wide]) + '. You said ' + p.name + ': ' + (pick === 'ESP' ? 'right ' + up + ', wrong ' + down : 'right ' + down.replace('at every one', 'at every step tried') + ', wrong ' + up.replace('at every step tried', 'at every one')) + '.';
  };
  A.sayGB = function (k) {
    var w = A.DATA.gb.walks[k], r = A.DATA.rulers[k];
    return 'Round Great Britain\u2019s main island: ' + A.fmt(w.steps) + ' step' + (w.steps === 1 ? '' : 's') + ' of ' + A.open(k) + ' and a last gap of ' + w.rem.toFixed(1) + ' km make ' + A.km(Math.round(w.steps * r + w.rem)) + '.' + (w.pts ? '' : ' (Steps this short cannot be drawn here; the line shown is the walk with steps of 8 km.)');
  };
  A.sayPair = function (a, b, k) {
    var x = a.L[k], y = b.L[k], t;
    if (a.code === b.code) return 'With steps this long, this shoreline makes ' + A.s(a.name) + ' coast ' + A.km(x) + '.';
    if (x <= 0 && y <= 0) return 'With steps this long, neither ' + a.name + ' nor ' + b.name + ' has a piece of shore wide enough to step round: nothing.';
    if (x <= 0 || y <= 0) return 'With steps this long, ' + (x <= 0 ? a : b).name + ' has no piece of shore wide enough to step round, and this shoreline makes ' + A.s((x <= 0 ? b : a).name) + ' coast ' + A.km(Math.max(x, y)) + '.';
    t = A.times(Math.max(x, y), Math.min(x, y));
    return 'With steps this long, this shoreline makes ' + A.s(a.name) + ' coast ' + A.km(x) + ' and ' + A.s(b.name) + ' ' + A.km(y) + (t ? ': ' + A.s((x > y ? a : b).name) + ' is ' + t + ' times ' + A.s((x > y ? b : a).name) + '.' : ': about the same.');
  };
  A.sayLists = function (a, b) {
    if (a.code === b.code) return 'Two published lists: the CIA\u2019s World Factbook prints ' + A.km(a.fb) + ' for ' + a.name + '; the World Resources Institute, ' + A.km(a.wri) + '.';
    return 'Two published lists: the CIA\u2019s World Factbook prints ' + A.km(a.fb) + ' for ' + a.name + ' and ' + A.km(b.fb) + ' for ' + b.name + '; the World Resources Institute, ' + A.km(a.wri) + ' and ' + A.km(b.wri) + '.';
  };
  A.step = function (imp) { return imp < 10 ? imp.toFixed(1) : A.fmt(imp); };
  A.sayImp = function (c) {
    if (c.imp === 'finer') return 'The Factbook\u2019s figure for ' + c.name + ' is more than steps of half a kilometre give here.';
    if (c.imp === 'coarser') return 'The Factbook\u2019s figure for ' + c.name + ' is less than steps of 512 km give here.';
    return 'The Factbook\u2019s figure for ' + c.name + ' is what steps of ' + A.step(c.imp) + ' km give here.';
  };
  A.bar = function (a, b, k) { var top = Math.max(a.L[0], b.L[0]); return [a.L[k] / top, b.L[k] / top]; };          // each bar as a share of the longer coast at the finest opening
  A.path = function (k) { var w = A.DATA.gb.walks[k]; if (!w.pts) return null; return w.pts.map(function (p) { return (p[0] / 10) + ',' + (p[1] / 10); }).join(' '); };
  A.CHART0 = 0.35; A.CHART1 = 512;      // the chart's scale of openings, km, logarithmic ("finer than the data" is drawn at the left end)
  A.chartX = function (imp) { var v = imp === 'finer' ? A.CHART0 : imp === 'coarser' ? A.CHART1 : imp; return Math.log(v / A.CHART0) / Math.log(A.CHART1 / A.CHART0); };
  A.chartRows = function () { return A.DATA.chart.map(A.c).sort(function (p, q) { return A.chartX(p.imp) - A.chartX(q.imp) || (p.name < q.name ? -1 : 1); }); };
  A.sayRow = function (c) { return c.name + ': the Factbook prints ' + A.km(c.fb) + ', which is ' + (c.imp === 'finer' ? 'more than steps of half a kilometre give on this shoreline.' : c.imp === 'coarser' ? 'less than steps of 512 km give on this shoreline.' : 'what steps of ' + A.step(c.imp) + ' km give on this shoreline.'); };
  A.ROW_HINT = 'Tap a country.';
  if (typeof module !== 'undefined' && module.exports) module.exports = { COAST: A }; else root.COAST = A;
})(typeof window !== 'undefined' ? window : this);
