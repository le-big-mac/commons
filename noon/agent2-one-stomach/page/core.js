// core.js -- the page's reckoning and its sentences; no DOM, so that node can test it.  Pasted into the page by build.py.
(function (root) {
  var A = {}; A.DATA = null;
  A.row = function (n) { for (var i = 0; i < A.DATA.rows.length; i++) if (A.DATA.rows[i].n === n) return A.DATA.rows[i]; return null; };
  A.RANK = { exact: 0, other: 1, untimed: 2, none: 3 };
  A.order = function () { return A.DATA.rows.slice().sort(function (a, b) { return Math.round(a.t / 15) - Math.round(b.t / 15) || A.RANK[A.kind(a)] - A.RANK[A.kind(b)] || a.t - b.t || a.n - b.n; }); };          // by the table's time (to the quarter of an hour), and within one time by what the book has for the row
  A.meals = function (r) { return r.m.map(function (x) { var m = A.DATA.meals[x[0]]; return { id: m[0], food: m[1], eaten: m[2], empty: m[3], min: m[4], mixed: !!m[5], string: !!m[6], how: m[7], date: m[8], s: !!x[1] }; }); };
  A.timed = function (r) { return A.meals(r).filter(function (m) { return m.min !== null; }); };
  A.kind = function (r) { var ms = A.meals(r), t = A.timed(r); if (!ms.length) return 'none'; if (!t.length) return 'untimed'; return t.some(function (m) { return m.min === r.t; }) ? 'exact' : 'other'; };
  A.mean = function (r) { var t = A.timed(r), s = 0; t.forEach(function (m) { s += m.min; }); return t.length ? s / t.length : null; };
  A.hm = function (min) { min = Math.round(min); var h = Math.floor(min / 60), m = min % 60; return h + ' h' + (m ? ' ' + (m < 10 ? '0' : '') + m : ''); };
  A.clock = function (t) { var p = t.split(':'), h = +p[0], m = +p[1]; if (h === 12 && m === 0) return 'noon'; var hh = h % 12 === 0 ? 12 : h % 12; return hh + (m ? ':' + p[1] : '') + (h < 12 ? ' a.m.' : ' p.m.'); };
  A.SERIES = { 1: 'first', 2: 'second', 3: 'third', 4: 'fourth' };
  A.where = function (id) { var p = id.split('-'); return A.SERIES[p[0]] + ' series, experiment ' + p[1]; };
  A.name = function (r) { return r.a + ', ' + r.p.toLowerCase(); };
  A.sayMeal = function (m) { return '“' + m.food + '” (' + A.where(m.id) + ')' + (m.how === 'clock' ? ', eaten at ' + A.clock(m.eaten) + ', gone by ' + A.clock(m.empty) + ': ' + A.hm(m.min) : m.how === 'words' ? ', for which the book gives no hours but a length: ' + A.hm(m.min) : ', with no time given'); };
  A.tally = function () { var t = { exact: 0, other: 0, untimed: 0, none: 0, mixed: 0 }; A.DATA.rows.forEach(function (r) { var k = A.kind(r); t[k]++; if (k === 'exact' && A.timed(r).filter(function (m) { return m.min === r.t; }).every(function (m) { return m.mixed; })) t.mixed++; }); return t; };
  A.UNSAID = 'the experiment names the food, but not everything the table’s row says of it, such as how it was cooked';
  A.chance = function (r) { var set = {}, k = 0; A.timed(r).forEach(function (m) { set[m.min] = 1; }); A.DATA.rows.forEach(function (x) { if (set[x.t]) k++; }); return k; };          // how many of the table's times are the length of some timed meal of this row
  A.CHANCE = 24;          // from this many on (a quarter of the table's 97 times) the row's sentence says that a fit means little
  A.sibling = function (r) { var mine = {}, out = null; A.meals(r).forEach(function (m) { mine[m.id + '/' + m.food] = 1; });          // a meal of exactly this row's time found for ANOTHER row of the same article (and not for this one): the first by row and by meal
    A.DATA.rows.forEach(function (x) { if (out || x.a !== r.a || x.n === r.n) return; A.timed(x).forEach(function (m) { if (!out && m.min === r.t && !mine[m.id + '/' + m.food]) out = { row: x, meal: m }; }); }); return out; };
  A.saySibling = function (r, did) { var s = A.sibling(r); return s ? ' But a meal found for the row “' + A.name(s.row) + '” ' + (did ? 'did' : 'took exactly the table’s ' + A.hm(r.t)) + ': ' + A.sayMeal(s.meal) + '. That may be chance: the table has ' + A.DATA.sibling.found + ' such fits, and with its times dealt out at random it has about ' + A.DATA.sibling.chance + '.' : ''; };
  A.hasClock = function (r) { return A.meals(r).some(function (m) { return m.how === 'clock'; }); };          // whether "gone by" will be read anywhere for this row
  A.sayRow = function (r) {
    var ms = A.meals(r), t = A.timed(r), k = A.kind(r), head = A.name(r) + ': ' + A.hm(r.t) + ' in the table. ', un = ms.filter(function (m) { return !m.s; }).length, s, ex, mean, c;
    if (k === 'none') return head + 'I found no meal of it among the book’s experiments.';
    if (ms.length === 1) return head + 'I found one meal with it: ' + A.sayMeal(ms[0]) + '.' + (ms[0].min === null ? '' : ms[0].min === r.t ? ' That meal took exactly the table’s time' + (ms[0].mixed ? ', though other things were eaten with it.' : '.') : A.sibling(r) ? ' That is not the table’s time.' + A.saySibling(r, false) : ' That is not the table’s time, and I cannot say where the table’s ' + A.hm(r.t) + ' comes from.') + (un ? ' (The' + A.UNSAID.slice(3) + '.)' : '');
    s = head + 'I found ' + ms.length + ' meals with it';
    if (!t.length) return s + ', none of them timed.';
    mean = A.mean(r);
    s += (t.length < ms.length ? ', ' + t.length + ' of them timed' : '') + (t.length > 1 && t[0].min !== t[t.length - 1].min ? ': from ' + A.hm(t[0].min) + ' to ' + A.hm(t[t.length - 1].min) + ', ' + A.hm(mean) + ' on average.' : t.length > 1 ? ': each ' + A.hm(t[0].min) + '.' : ': ' + A.hm(t[0].min) + '.');
    if (t.length >= 3) s += ' The table’s time is ' + (r.t < mean - 15 ? 'below that average.' : r.t > mean + 15 ? 'above that average.' : 'within a quarter of an hour of that average.');
    ex = t.filter(function (m) { return m.min === r.t; }); c = A.chance(r);
    s += !ex.length ? ' None took exactly the table’s time.' + A.saySibling(r, true) : ex.length === t.length && t.length > 1 ? ' ' + (t.length === 2 ? 'Both' : 'All ' + t.length) + ' took exactly the table’s time.' : ' ' + (ex.length === 1 ? 'One took' : ex.length + ' took') + ' exactly the table’s time' + (ex.length === 1 ? ': ' + A.sayMeal(ex[0]) : '') + '.';
    if (ex.length && c >= A.CHANCE) s += ' That says little: ' + c + ' of the table’s ' + A.DATA.rows.length + ' times are the length of one of these meals.';
    return s + (un ? ' (In ' + (un === ms.length ? 'all' : un) + ' of them ' + A.UNSAID + '.)' : ''); };
  A.listRow = function (r) { return A.meals(r).map(function (m) { return A.sayMeal(m) + (m.min !== null && m.min === r.t ? ' (the table’s time)' : ''); }); };          // every meal found for the row, one line each
  A.NOTED = [[1, 'Rice'], [2, 'Pig’s feet'], [5, 'Boiled trout'], [12, 'Tapioca'], [71, 'Bread'], [94, 'Roast pork']];          // rows the page speaks of, as buttons
  A.alpha = function () { return A.DATA.rows.slice().sort(function (a, b) { var x = A.name(a).toLowerCase(), y = A.name(b).toLowerCase(); return x < y ? -1 : x > y ? 1 : a.n - b.n; }); };          // the rows by name, for the list
  A.indexOf = function (n) { var o = A.order(), i; for (i = 0; i < o.length; i++) if (o[i].n === n) return i; return -1; };
  A.many = function () { var out = { n: 0, below: 0, above: 0, within: 0 }; A.DATA.rows.forEach(function (r) { var t = A.timed(r), m; if (t.length < 3) return; m = A.mean(r); out.n++; if (r.t < m - 15) out.below++; else if (r.t > m + 15) out.above++; else out.within++; }); return out; };          // rows with three or more timed meals: the table against their average
  // the two guesses
  A.Q1 = ['One', 'Three', 'About ten', 'More than twenty'];
  A.right1 = function () { var n = A.meals(A.row(1)).length; return n <= 1 ? 'One' : n <= 5 ? 'Three' : n <= 15 ? 'About ten' : 'More than twenty'; };
  A.verdict1 = function (g) { var r = A.right1(), t = A.tally(), m = A.meals(A.row(1))[0], b = A.meals(A.row(2))[0];
    return (g === r ? '✓ ' + r + '.' : '✗ You said ' + g.toLowerCase() + '. The book has ' + r.toLowerCase() + '.') + ' One evening St Martin ate “a full meal of boiled rice” at ' + A.clock(m.eaten) + '; at ' + A.clock(m.empty) + ' his stomach was “empty and clean”. The only other rice I found in the book is in a chicken soup. (Among its notes on the table the book says that “several experiments have been omitted”; it does not say which.) For ' + t.exact + ' of the table’s ' + A.DATA.rows.length + ' rows I found at least one meal that took exactly the table’s time. For ' + (t.exact - t.mixed) + ' of them, rice among them, such a meal was of the one food alone; for the other ' + t.mixed + ', every such meal was of several things eaten together. One breakfast of soused tripe, pig’s feet and bread was gone in ' + (b.min === 60 ? 'an hour' : A.hm(b.min)) + ', and the table gives tripe an hour and pig’s feet an hour. Counted most strictly, ' + A.DATA.strict.sheet + ' rows have such a meal, not ' + t.exact + ': the three ways of counting are under “How this was made”.'; };
  A.ROW2 = 41; A.Q2 = [150, 175, 225, 270];          // the second guess: what the table gives for raw oysters, in minutes (the book's eight timed meals: 3 h to 5 h 30, 3 h 44 on average)
  A.right2 = function () { return A.row(A.ROW2).t; };
  A.verdict2 = function (g) { var r = A.right2(), row = A.row(A.ROW2), t = A.timed(row), under = t.filter(function (m) { return m.min <= r; }).length;
    return (g === r ? '✓ ' + A.hm(r) + '.' : '✗ You said ' + A.hm(g) + '. The table gives ' + A.hm(r) + '.') + (under === 0 ? ' Less than the quickest of the ' + t.length + ' meals.' : ' ' + under + ' of the ' + t.length + ' meals were as quick.') + ' Under the table Beaumont writes that it “is formed from all the experiments made upon St Martin, since 1825, taking the average”. For raw oysters the figure is below every meal the book records, and I cannot say why. During one of the eight meals he hung one more oyster in the stomach on a string; an hour and a half later it was “gone from the string, except a small piece”. The book does not say whether the table counts that oyster, nor which experiments it means when it says that several “have been omitted”.'; };
  A.sayMany = function () { var m = A.many(); return 'Each dot is one of the eight meals; the line is the table’s time. Raw oysters are not alone. Of the ' + m.n + ' rows with three or more timed meals, the table’s time is more than a quarter of an hour below the meals’ average for ' + m.below + ', above it for ' + m.above + ', and within it for ' + m.within + '.'; };
  // the first chart: a dot for every row, stacked over its time
  A.W = 360; A.L = 14; A.R = 10; A.H1 = 172; A.B1 = 24; A.DOT = 8.6; A.T0 = 60; A.T1 = 330;
  A.x1 = function (t) { return A.L + (A.W - A.L - A.R) * (t - A.T0) / (A.T1 - A.T0); };
  A.dots1 = function () { var seen = {}, out = []; A.order().forEach(function (r) { var k = Math.round(r.t / 15); seen[k] = (seen[k] || 0) + 1; out.push({ r: r, x: A.x1(k * 15), y: A.H1 - A.B1 - A.DOT / 2 - 1 - (seen[k] - 1) * A.DOT, kind: A.kind(r) }); }); return out; };
  // the second picture: the timed meals of one row as dots over their durations, and the table's time as a line
  A.H2 = 86; A.S0 = 120; A.S1 = 345;
  A.xs = function (t) { return A.L + (A.W - A.L - A.R) * (t - A.S0) / (A.S1 - A.S0); };
  A.strip2 = function () { var seen = {}, out = []; A.timed(A.row(A.ROW2)).forEach(function (m) { seen[m.min] = (seen[m.min] || 0) + 1; out.push({ m: m, x: A.xs(m.min), y: A.H2 - 26 - (seen[m.min] - 1) * 10 }); }); return out; };
  A.LOCKED = 'Guess, and you can open every row of the table and see the meals I found for it.';
  root.STOMACH = A; if (typeof module !== 'undefined') module.exports = { STOMACH: A };
})(typeof window !== 'undefined' ? window : globalThis);
