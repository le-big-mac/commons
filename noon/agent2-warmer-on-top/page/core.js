// core.js : the guess and its answers, the classes of the squares, and what a square, a mountain and a whole picture say.
// A mountain has one or three VIEWS: all years, and (where the lower station was moved) the years of its earlier site or sites and of its present site.
// No use of the page here: the same code runs in the page and in the test (node).
const WARM = (function () {
  // the five guesses: of 100 January mornings at 7 o'clock, on how many did the Zugspitze's thermometer show a higher temperature than Garmisch-Partenkirchen's
  const GUESSES = [{ v: 0, label: 'none' }, { v: 2, label: 'about 2' }, { v: 6, label: 'about 6' }, { v: 16, label: 'about 16' }, { v: 40, label: 'about 40' }];
  const ANSWER = 16, GUESS_MONTH = 0, GUESS_HOUR = 7;
  const commas = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  // a share of 100 with one decimal; a share that is not nought but rounds to 0.0 is said as such
  function share(k, n) { const s = 100 * k / n; return k > 0 && s < 0.05 ? 'fewer than 0.1' : s.toFixed(1); }
  // the seven classes of a square, of 100 hours: never; under 1; 1 to under 5; 5 to under 10; 10 to under 15; 15 to under 20; 20 or more
  const CLASSES = ['never', 'under 1', '1 to under 5', '5 to under 10', '10 to under 15', '15 to under 20', '20 or more'];
  // the class goes by the share AS IT IS SHOWN, with one decimal, so that a square said to have 15.0 of 100 has the colour of "15 to under 20"
  function cls(k, n) { if (k === 0) return 0; const s = +(100 * k / n).toFixed(1); return s < 1 ? 1 : s < 5 ? 2 : s < 10 ? 3 : s < 15 ? 4 : s < 20 ? 5 : 6; }
  const NEAREST = 'The nearest guess is “about 16”. ';
  // D: the page's data; the first pair is the Zugspitze's, its views are all years, the old site, the present site.
  // Every answer says first whether the guess was right, then the count, then what the lower station's move did to it.
  function judge(v, D) {
    const p = D.pairs[0], c = p.views[0].grid[GUESS_MONTH][GUESS_HOUR], o = p.views[1].grid[GUESS_MONTH][GUESS_HOUR], w = p.views[2].grid[GUESS_MONTH][GUESS_HOUR], whole = x => Math.round(100 * x[0] / x[1]);
    const tail = 'Both stations have a temperature for ' + commas(c[1]) + ' January mornings at 7 o’clock from ' + p.from + ' to 2025. On ' + commas(c[0]) + ' of them the summit’s thermometer showed the higher temperature: ' + whole(c) + ' of 100. ' +
      'But the station in the town was moved ' + p.moveKm + ' km at the end of ' + p.moveYear + ': before the move it was ' + whole(o) + ' of 100 such mornings, since then ' + whole(w) + '. So the ' + whole(c) + ' blends two places, with far more mornings at the present one.';
    if (v === ANSWER) return { right: 'yes', text: 'Yes, about 16. ' + tail };
    if (v === 0) return { right: 'no', text: 'No, it happens, and more often than one might think. ' + NEAREST + tail };
    if (v > ANSWER) return { right: 'no', text: 'No, fewer. ' + NEAREST + tail };
    return { right: 'no', text: 'No, more. ' + NEAREST + tail };
  }
  const hourWords = h => h + ' o’clock';
  function sayCell(p, v, m, h, D) {
    const c = v.grid[m][h], where = D.months[m] + ' at ' + hourWords(h) + (v.id === 'all' ? '' : ', ' + v.short);
    if (c[0] === 0) return where + ': never. In none of the ' + commas(c[1]) + ' such hours was it warmer on the ' + p.top + ' than in ' + p.foot + '.';
    return where + ': warmer on the ' + p.top + ' than in ' + p.foot + ' in ' + commas(c[0]) + ' of ' + commas(c[1]) + ' hours, ' + share(c[0], c[1]) + ' of 100.';
  }
  function sayPair(p, v) {
    if (v.id !== 'all') return 'With the station in ' + p.foot + ' ' + v.words + ', the two stations both have a temperature for ' + commas(v.n) + ' hours. In ' + commas(v.k) + ' of them, ' + share(v.k, v.n) + ' of 100, it was warmer on top.';
    return 'The weather station on the ' + p.top + ' (' + commas(p.topHeight) + ' m) and the one in ' + p.foot + ' (' + commas(p.footHeight) + ' m), ' + p.km + ' km away, both have a temperature for ' + commas(v.n) + ' hours from ' + p.from + ' to 2025. In ' +
      commas(v.k) + ' of them, ' + share(v.k, v.n) + ' of 100, it was warmer on top.';
  }
  // the square with the largest share, and how many of the 288 have no such hour
  function darkest(v) { let best = [0, 0]; for (let m = 0; m < 12; m++) for (let h = 0; h < 24; h++) { const a = v.grid[m][h], b = v.grid[best[0]][best[1]]; if (a[0] * b[1] > b[0] * a[1]) best = [m, h]; } return best; }
  function empties(v) { let e = 0; for (let m = 0; m < 12; m++) for (let h = 0; h < 24; h++) if (v.grid[m][h][0] === 0) e++; return e; }
  function sayGrid(v, D) {
    const [m, h] = darkest(v), c = v.grid[m][h], e = empties(v);
    return 'The largest share is in the square of ' + D.months[m] + ' at ' + hourWords(h) + ': ' + commas(c[0]) + ' of ' + commas(c[1]) + ' hours, ' + share(c[0], c[1]) + ' of 100. ' +
      (e === 0 ? 'No square is empty.' : (e === 1 ? 'One of the 288 squares is empty: in that month at that hour' : e + ' of the 288 squares are empty: in those months at those hours') + ' it was never warmer on top.');
  }
  return { GUESSES, ANSWER, GUESS_MONTH, GUESS_HOUR, CLASSES, commas, share, cls, judge, sayCell, sayPair, sayGrid, darkest, empties, NEAREST };
})();
if (typeof module !== 'undefined') module.exports = WARM;
