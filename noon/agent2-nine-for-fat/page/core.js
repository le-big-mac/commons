/* core.js -- the arithmetic and the words of the page "Nine for fat", with no page in it: node runs it for its test, the page pastes it in.
   The plain sum behind the calories on a label:  4 x protein + 9 x fat + 4 x carbohydrate  (grams in 100 grams of the food; kilocalories,
   which a label calls calories).  The foods and the rows of the picture come from the USDA's table by make-numbers.py and are handed in
   as A.DATA (page-data.json). */
(function (root) {
  var A = {};
  A.DATA = /*DATA*/null/*END*/;
  A.GUESS = ['Minced beef, raw', 'Butter', 'White bread', 'Cocoa powder'];                 // the four foods of the question, as named in the list
  A.food = function (name) { var i, f = A.DATA.foods; for (i = 0; i < f.length; i++) if (f[i].name === name) return f[i]; return null; };
  A.sum = function (f) { return 4 * f.p + 9 * f.f + 4 * f.c; };
  A.off = function (f) { return Math.round(100 * (A.sum(f) / f.table - 1)); };              // how far the sum lies from the table's figure, in 100 of that figure
  A.g = function (x) { return String(Math.round(100 * x) / 100); };                         // grams as the table gives them, to two places
  A.s1 = function (x) { return String(Math.round(10 * x) / 10); };                          // the sum, to one place, so that it can be done again from the grams shown
  A.half = function (x) { return Math.floor(x + 0.5); };                                    // to the nearest whole number, halves up
  A.where = function (d) { return d === 0 ? 'The two agree.' : 'The sum is ' + Math.abs(d) + ' per cent ' + (d > 0 ? 'higher.' : 'lower.'); };
  A.sayIn = function (f) { return 'In 100 grams: ' + A.g(f.p) + ' g of protein, ' + A.g(f.f) + ' g of fat, ' + A.g(f.c) + ' g of carbohydrate.'; };
  A.saySum = function (f) { return '4 × ' + A.g(f.p) + ' + 9 × ' + A.g(f.f) + ' + 4 × ' + A.g(f.c) + ' = ' + A.s1(A.sum(f)) + ' calories.'; };
  A.NOTE = { 'Cider vinegar': ' Its energy is in its acid, which is none of the three.', 'Dark chocolate': ' Here the table’s figure is itself the plain sum.', 'Cocoa powder': ' The Department of Agriculture’s handbook of 1955 takes it that the body uses only 32 parts in 100 of cocoa’s carbohydrate, and calls that figure tentative.' };
  A.sayGap = function (f) {
    var own = f.factors ? 'The food table uses ' + f.factors[0] + ', ' + f.factors[1] + ' and ' + f.factors[2] + ' in place of 4, 9 and 4, and says ' : 'The food table says ';
    return own + Math.round(f.table) + '. ' + A.where(A.off(f)) + (A.NOTE[f.name] || '');
  };
  A.answer = function () { var best = null; A.GUESS.forEach(function (n) { var f = A.food(n); if (!best || Math.abs(A.off(f)) > Math.abs(A.off(best))) best = f; }); return best.name; };
  A.short = function (n) { return n.replace(', raw', ''); };
  A.verdict = function (pick) {
    var a = A.food(A.answer()), p = A.food(pick), tail = 'the sum says ' + Math.round(A.sum(a)) + ' calories in 100 grams, the food table ' + Math.round(a.table) + '.';
    if (pick === a.name) return '✓ ' + A.short(a.name) + ': ' + tail;
    return '✗ You said ' + A.short(pick).toLowerCase() + ' (sum ' + Math.round(A.sum(p)) + ', table ' + Math.round(p.table) + '). It is ' + A.short(a.name).toLowerCase() + ': ' + tail;
  };
  A.LOCKED = 'The list of foods opens when you have guessed.';
  A.BLANK = 'a food';                                                                       // what the list shows before the guess: none of the four
  A.LABEL = ['Do the sum for', 'Now do the sum for'];                                       // the list's label, before the guess and after
  // fibre: the plain sum counts it as carbohydrate, at 4; the European rule counts it at 2; another lawful sum leaves it out
  A.fib = function (f, w) { var x = Math.min(f.fibre || 0, f.c); return A.sum(f) - (4 - w) * x; };
  A.sayFibre = function (f) { return f.fibre >= 0.5 ? 'Of that carbohydrate, ' + A.g(f.fibre) + ' g is fibre. With the fibre counted at 2 calories a gram the sum is ' + A.s1(A.fib(f, 2)) + '; with the fibre left out, ' + A.s1(A.fib(f, 0)) + '.' : ''; };
  // the picture: one row for each kind of food, under each of three ways of counting fibre; x runs from 40 per cent below the table's figure to 40 above
  A.WAYS = ['4', '2', '0'];
  A.WAY_NAME = { '4': 'Fibre at 4', '2': 'Fibre at 2', '0': 'Fibre left out' };
  A.WAY_SAY = { '4': 'With the plain sum (fibre counted like any carbohydrate, at 4)', '2': 'With the fibre counted at 2', '0': 'With the fibre left out' };
  A.X0 = 0.60; A.X1 = 1.40;
  A.x = function (r) { return (Math.max(A.X0, Math.min(A.X1, r)) - A.X0) / (A.X1 - A.X0); };      // 0 .. 1 across the plot
  A.pct = function (r) { var d = Math.round(100 * (r - 1)); return d === 0 ? 'level with the table' : Math.abs(d) + ' per cent ' + (d > 0 ? 'higher' : 'lower'); };
  A.sayRow = function (r, w) { var q = r.ways[w]; return r.name + ': ' + r.n + ' foods. For the one in the middle the sum is ' + A.pct(q.median) + '; for eight in ten it lies between ' + A.pct(q.p10) + ' and ' + A.pct(q.p90) + '.'; };
  // over all the foods of the picture: two shares are said and the third is "the rest", so that nothing has to be rounded to make three numbers add up
  A.sayAll = function (w) { var a = A.DATA.all[w];
    return A.WAY_SAY[w] + ', the sum comes within a twentieth of the table’s figure for ' + A.half(a.within5) + ' of every 100 of these foods. It is higher than that for ' + A.half(a.over5) + ' and lower for the rest.'; };
  A.ROW_HINT = 'Tap a kind of food.';
  root.ATWATER = A;
})(typeof module !== 'undefined' ? module.exports : window);
