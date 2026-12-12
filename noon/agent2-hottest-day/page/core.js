// core.js : the page's own reckoning of when a year's curve is warmest and coldest, the same seven ways as the study's
// programs (clim.py, after.py).  A curve is 365 whole numbers, hundredths of a degree, one for each calendar day from
// 1 January (day 0) to 31 December (day 364); 29 February is left out.
(function (root) {
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var LEN = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var JUN21 = 171, DEC21 = 354, W = 2 * Math.PI / 365;
  function roundHalfEven(x) { var f = Math.floor(x), d = x - f; if (d > 0.5) return f + 1; if (d < 0.5) return f; return f % 2 === 0 ? f : f + 1; }
  function dayParts(day) { var d = ((roundHalfEven(day) % 365) + 365) % 365, m = 0; while (d >= LEN[m]) { d -= LEN[m]; m++; } return [m, d + 1]; }
  function dateOf(day) { var p = dayParts(day); return p[1] + ' ' + MONTHS[p[0]]; }
  function lag(day, start) { var x = (((day - start) % 365) + 365) % 365; return x < 182.5 ? x : x - 365; }
  // the fitted curve of n waves: on 365 evenly spaced days the waves are orthogonal, so least squares is plain sums
  function fit(curve, n) {
    var c = [0], k, t, a, b; for (t = 0; t < 365; t++) c[0] += curve[t]; c[0] /= 365;
    for (k = 1; k <= n; k++) { a = 0; b = 0; for (t = 0; t < 365; t++) { a += curve[t] * Math.cos(k * W * t); b += curve[t] * Math.sin(k * W * t); } c.push(2 * a / 365, 2 * b / 365); }
    return c;
  }
  function at(c, t) { var y = c[0], k; for (k = 1; 2 * k < c.length + 1; k++) y += c[2 * k - 1] * Math.cos(k * W * t) + c[2 * k] * Math.sin(k * W * t); return y; }
  // a running mean over k days (k odd), round the year's end; kept as whole sums so that equal means are exactly equal
  function runningSums(curve, k) { var h = (k - 1) / 2, out = [], t, j, s; for (t = 0; t < 365; t++) { s = 0; for (j = -h; j <= h; j++) s += curve[(t + j + 365) % 365]; out.push(s); } return out; }
  function smooth(curve, how) {          // the smoothed curve on the 365 whole days, in hundredths of a degree
    var out = [], t, c, k;
    if (how.charAt(0) === 'w') { c = fit(curve, +how.slice(1)); for (t = 0; t < 365; t++) out.push(at(c, t)); return out; }
    k = +how.slice(1); c = runningSums(curve, k); for (t = 0; t < 365; t++) out.push(c[t] / k); return out;
  }
  function extreme(curve, how, sign) {          // the day on which the smoothed curve is highest (sign 1) or lowest (sign -1)
    var best = -Infinity, bt = 0, t, y, c, i;
    if (how.charAt(0) === 'w') { c = fit(curve, +how.slice(1)); for (i = 0; i < 36500; i++) { y = sign * at(c, i / 100); if (y > best) { best = y; bt = i / 100; } } return bt; }
    c = runningSums(curve, +how.slice(1)); for (t = 0; t < 365; t++) { y = sign * c[t]; if (y > best) { best = y; bt = t; } } return bt;
  }
  function warmest(curve, how) { return lag(extreme(curve, how, 1), JUN21); }          // days after 21 June
  function coldest(curve, how) { return lag(extreme(curve, how, -1), DEC21); }         // days after 21 December
  // the unbroken stretch of days round the highest (sign 1) or the lowest (sign -1) day of the smoothed curve on which it lies
  // within tol (hundredths of a degree) of that extreme: [how many days, first, last], the first and last as lags after
  // 21 June (sign 1) or after 21 December (sign -1).  (Days within tol that lie apart from this stretch are not counted.)
  function top(curve, how, tol, sign) {
    var mx = -Infinity, e = 0, t, s, k = 1, a, b, n; sign = sign || 1; var start = sign > 0 ? JUN21 : DEC21;
    if (how.charAt(0) === 'r') { k = +how.slice(1); s = runningSums(curve, k); } else s = smooth(curve, how);          // whole sums for the running means: no rounding at the edge
    for (t = 0; t < 365; t++) if (sign * s[t] > mx) { mx = sign * s[t]; e = t; }
    a = e; b = e; n = 1;
    while (n < 365 && sign * s[(a + 364) % 365] >= mx - tol * k) { a = (a + 364) % 365; n++; }
    while (n < 365 && sign * s[(b + 1) % 365] >= mx - tol * k) { b = (b + 1) % 365; n++; }
    return [n, lag(a, start), lag(b, start)];
  }
  // the middle of the warm top (sign 1) or the cold bottom (sign -1): half-way between the first and last day on which
  // the 11-day running mean lies within one degree of its extreme
  function middle(curve, sign) {
    var c = runningSums(curve, 11), mx = -Infinity, t, lags = [], start = sign > 0 ? JUN21 : DEC21;
    for (t = 0; t < 365; t++) if (sign * c[t] > mx) mx = sign * c[t];
    for (t = 0; t < 365; t++) if (sign * c[t] >= mx - 1100) lags.push(lag(t, start));          // one degree is 100 hundredths, times 11 days
    lags.sort(function (a, b) { return a - b; }); return [(lags[0] + lags[lags.length - 1]) / 2, lags.length];
  }
  var api = { MONTHS: MONTHS, LEN: LEN, JUN21: JUN21, DEC21: DEC21, dateOf: dateOf, dayParts: dayParts, lag: lag, fit: fit, at: at, smooth: smooth, warmest: warmest, coldest: coldest, top: top, middle: middle, roundHalfEven: roundHalfEven };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.HotCore = api;
})(this);
