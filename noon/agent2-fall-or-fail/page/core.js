/* core.js -- the arithmetic and the words of the page "Fall or fail?", with no page in it: node runs it for its test, the page pastes it in.
   A row is a span of five years: { y: its first year, fall: printings found with "fall", fail: with "fail" }. */
(function (root) {
  var F = {};
  F.W = 360; F.H = 196; F.L = 8; F.R = 8; F.MID = 100; F.UP = 80; F.DOWN = 80;        // the picture: the line of years at MID; fall above it, fail below
  F.label = function (r) { return r.y + ' to ' + (r.y + 4); };
  F.share = function (r) { var n = r.fall + r.fail; return n ? Math.round(100 * r.fail / n) : null; };
  F.top = function (rows) { var m = 0; rows.forEach(function (r) { m = Math.max(m, r.fall, r.fail); }); return m; };
  F.step = function (rows) { return (F.W - F.L - F.R) / rows.length; };
  F.bars = function (rows) { var m = F.top(rows), s = F.step(rows); return rows.map(function (r, i) { return { x: F.L + i * s + 1, w: s - 2, up: F.UP * r.fall / m, down: F.DOWN * r.fail / m }; }); };
  F.at = function (x, rows) { return Math.max(0, Math.min(rows.length - 1, Math.floor((x - F.L) / F.step(rows)))); };
  F.yearX = function (year, rows) { return F.L + (year - rows[0].y) / 5 * F.step(rows); };
  F.count = function (r) {
    var n = r.fall + r.fail; if (!n) return F.label(r) + ': no printing found.';
    return F.label(r) + ': ' + r.fall + ' with fall, ' + r.fail + ' with fail.';          // no share: in a span of five years it would rest on a dozen printings
  };
  F.NOTES = [                                                                          // the year from which each note holds
    [1860, 'Lincoln is elected and the South is leaving. Newspapers reprint his words of 1839, with fall.'],
    [1865, 'After he is shot, papers reprint the passage, now with fail. Bishop Simpson quotes it so at the burial; sermons and biographies copy him.'],
    [1870, 'Few printings. A biography of 1872 prints the speech at length, with fall.'],
    [1880, 'Biographies that copy Simpson are still printed, with fail; the speech itself is printed with fall.'],
    [1890, 'His collected works (1894) have the speech with fall. A book of sayings (1895) has “The possibility that we may fail”.'],
    [1900, 'Around the centenary of his birth the speech is reprinted from the collected works, with fall. Books of his stories and sayings have fail.'],
    [1920, 'At length, with its speech, the sentence has fall; by itself, as a saying, it has fail.'],
    [1940, 'Today’s form appears by itself: “… a cause we believe to be just”, with fail. Many of these are books that the library lends out: only the line with the word could be seen.'],
    [1960, 'Most of these are books that the library lends out and does not show whole: only the line with the word could be seen.']
  ];
  F.note = function (r) { var t = ''; F.NOTES.forEach(function (n) { if (r.y >= n[0]) t = n[1]; }); return t; };
  F.since = function (rows, year) { var a = 0, b = 0; rows.forEach(function (r) { if (r.y >= year) { a += r.fall; b += r.fail; } }); return { fall: a, fail: b, share: Math.round(100 * b / (a + b)) }; };
  F.VERDICT = { fall: '✓ Fall: so he said. Yet two in three printings since 1960 have fail.', fail: '✗ He said fall. You are not alone: two in three printings since 1960 have fail.' };
  F.START = 1865;                                                                      // the span shown first after the guess
  root.FALL = F;
})(typeof module !== 'undefined' ? module.exports : window);
