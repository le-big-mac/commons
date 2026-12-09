// core.js -- the page's sentences and sums, without the page (so that a test can ask the same things of both).
// Minutes of arc throughout; a height "above the pole" is positive.  D is the page's DATA (data.js).
const LODE = (function () {
  // 213.4 minutes -> "3° 33′"
  // a figure to the whole minute, a half counted up, with its sign kept: what the page shows, so that what it shows adds up
  function whole(m) { return (m < 0 ? -1 : 1) * Math.floor(Math.abs(m) + 0.5); }
  function dm(m) { const a = Math.abs(whole(m)); return Math.floor(a / 60) + '° ' + String(a % 60).padStart(2, '0') + '′'; }
  // the pilot's mistake in sea miles, by the rule's allowance r and the sky's height s of the star above the pole (both signed):
  // his latitude is the star's height less its height above the pole, so he is s - r too far north (negative: too far south)
  function miles(r, s) { return whole(s) - r; }
  function side(m) { return m >= 0 ? 'above' : 'under'; }
  // where the Guard stands about the star in each of the eight positions, for a man who faces north (east is on his right)
  const WHERE = ['straight above the star', 'above the star and to its right', 'level with the star, on its right', 'below the star and to its right', 'straight below the star', 'below the star and to its left', 'level with the star, on its left', 'above the star and to its left'];
  // what the page says of a position k (0 north, then round by the east) under the sky of a year
  function sayPos(D, k, year) {
    const r = D.rule[k], s = D.pos[String(year)][k][0], e = miles(r, s);
    const rule = 'Guards in the ' + D.names[k] + ': the Guard is ' + WHERE[k] + '. The old rule: the star is ' + dm(r) + ' ' + side(r) + ' the pole, so ' + (r < 0 ? 'add ' + dm(r) + ' to' : 'take ' + dm(r) + ' off') + ' its height to get the pole’s.';
    // the four positions between (odd k) are my reading, and the sentence says so
    const sky = ' The sky of ' + year + (k % 2 ? ', as I read this position' : '') + ': it stood ' + dm(s) + ' ' + side(s) + '.';
    const out = e === 0 ? ' The rule is right to the mile.' : ' The rule puts your ship ' + Math.abs(e) + ' sea mile' + (Math.abs(e) === 1 ? '' : 's') + ' too far ' + (e > 0 ? 'north' : 'south') + '.';
    return rule + sky + out;
  }
  // the largest mistake of the eight positions under the sky of a year, in sea miles
  function worst(D, year) { let w = 0; for (let k = 0; k < 8; k++) w = Math.max(w, Math.abs(miles(D.rule[k], D.pos[String(year)][k][0]))); return w; }
  // the four large numbers (north, north-east, south, south-west) are the ones that carry the size of the star's round; then the worst of all eight, by name
  function sayYear(D, year) {
    const m = k => Math.abs(miles(D.rule[k], D.pos[String(year)][k][0])); let w = 0; for (let k = 1; k < 8; k++) if (m(k) > m(w)) w = k;
    return 'Under the sky of ' + year + ' the rule’s four large numbers (north, north-east, south, south-west) are ' + m(0) + ', ' + m(1) + ', ' + m(4) + ' and ' + m(5) + ' sea miles out. The worst of the eight is the ' + D.names[w] + ': ' + m(w) + '.';
  }
  // what the page says of a book b (an entry of D.books)
  function sayBook(b) {
    const d = b.shown - whole(b.sky);
    const fig = b.doubted && b.decl ? 'The table as I have it puts the star ' + b.decl + ' from the sky’s equator, which is ' + dm(b.minutes) + ' from the pole; I think ' + b.declMeant + ' was meant, which is ' + dm(b.shown) + ' and is drawn; the sky of ' + b.year + ' had ' + dm(b.sky)
      : b.doubted ? 'The text as I have it gives ' + dm(b.minutes) + ' from the pole; I think ' + dm(b.shown) + ' was meant, which is drawn; the sky of ' + b.year + ' had ' + dm(b.sky)
      : b.decl ? 'Its table puts the star ' + b.decl + ' from the sky’s equator, which is ' + dm(b.shown) + ' from the pole; the sky of ' + b.year + ' had ' + dm(b.sky)
      : b.kind === 'greatest' ? 'The largest number of its rule is ' + dm(b.shown) + '; the sky of ' + b.year + ' had the star ' + dm(b.sky) + ' from the pole'
      : 'That is ' + dm(b.shown) + ' from the pole; the sky of ' + b.year + ' had ' + dm(b.sky);
    const cmp = d === 0 ? 'the same to the minute' : Math.abs(d) + ' minute' + (Math.abs(d) === 1 ? '' : 's') + (d > 0 ? ' too much' : ' too little');
    // the book's words without a full stop of their own at the end
    return b.who + ', ' + b.year + ': “' + b.words.replace(/\.$/, '') + '”. ' + fig + ': ' + cmp + '.';
  }
  // where a point of the sky (dx to the right, dy up, in minutes from the pole) falls in the dial: the star's round is to scale
  const DIAL = { w: 350, h: 270, cx: 175, cy: 135, sc: 0.34, arm: 150 };
  function xy(dx, dy) { return [DIAL.cx + DIAL.sc * dx, DIAL.cy - DIAL.sc * dy]; }
  // the Guard is drawn from the star as the line to it lies against the horizon (position k: upright, then every 45 degrees round by the east) but nearer than it stands
  function guardXY(s, k) { const a = k * Math.PI / 4; return [s[0] + DIAL.arm * Math.sin(a), s[1] - DIAL.arm * Math.cos(a)]; }
  // where a book's dot falls in the chart
  const CHART = { w: 350, h: 230, x0: 34, x1: 342, y0: 12, y1: 196, ya: 120, yb: 260, xa: 1560, xb: 1700 };
  function cx(year) { return CHART.x0 + (year - CHART.xa) / (CHART.xb - CHART.xa) * (CHART.x1 - CHART.x0); }
  function cy(min) { return CHART.y1 - (min - CHART.ya) / (CHART.yb - CHART.ya) * (CHART.y1 - CHART.y0); }
  return { whole, dm, miles, side, WHERE, sayPos, worst, sayYear, sayBook, DIAL, xy, guardXY, CHART, cx, cy };
})();
if (typeof module !== 'undefined') module.exports = LODE;
