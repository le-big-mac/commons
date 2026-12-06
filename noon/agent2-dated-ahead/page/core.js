// core.js -- the page's reckoning and its sentences; no DOM, so that node can test it.  Pasted into the page by build.py.
(function (root) {
  var A = {}; A.DATA = null;
  A.YEARS = function () { return A.DATA.years.map(function (x) { return x.y; }); };
  A.year = function (y) { for (var i = 0; i < A.DATA.years.length; i++) if (A.DATA.years[i].y === y) return A.DATA.years[i]; return null; };
  // a year's issues by the day they came out, counted from the first day of the month on the cover (d < 0: before it; the ends hold all that lie further out)
  A.stats = function (y) { var o = A.year(y), h = o.h, n = o.n, i, c = 0, lo = A.DATA.lo, late = 0, far = 0, on = 0, m1 = null, m2 = null, k1 = Math.floor((n - 1) / 2), k2 = Math.floor(n / 2);
    for (i = 0; i < h.length; i++) { var d = lo + i; if (d >= 0) late += h[i]; if (d === 0) on += h[i]; if (d <= -28) far += h[i]; if (m1 === null && c + h[i] > k1) m1 = d; if (m2 === null && c + h[i] > k2) m2 = d; c += h[i]; }
    return { n: n, median: (m1 + m2) / 2, late: late / n, far: far / n, before: (n - late) / n, on: on / n, after: (late - on) / n }; };          // median: the day of the middle issue (of the two middle ones, the mean)
  // three shares as whole numbers in 100 that add up to 100 (the largest remainders are rounded up)
  A.three = function (s) { var v = [100 * s.before, 100 * s.on, 100 * s.after], f = v.map(Math.floor), left = 100 - f[0] - f[1] - f[2], ord = [0, 1, 2].sort(function (a, b) { return (v[b] - f[b]) - (v[a] - f[a]); }); for (var i = 0; i < left; i++) f[ord[i]]++; return f; };
  A.num = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); };
  A.pct = function (x) { return Math.round(100 * x); };
  A.dayWords = function (d) { var r = Math.abs(d), s = (r === 1 ? '1 day' : r + ' days'); return d === 0 ? 'on the first day of its month' : d > 0 ? s + ' after the first of its month' : s + ' before its month began'; };
  A.remark = function (y) { var k = A.DATA.notes[String(y)]; if (!k) return '';
    return y === 1910 ? ' This volume is laid out in another way: my program kept these and lost about ' + A.num(Math.round(k.lost / 100) * 100) + ' more. With them the middle one came out ' + A.dayWords(-k.lead) + '.'
      : ' The machine misread half of this volume’s dates. With them there are ' + A.num(k.n) + ' issues, and the middle one came out ' + A.dayWords(-k.lead) + '.'; };
  A.sayYear = function (y) { var s = A.stats(y), f = A.three(s); return y + ': ' + A.num(s.n) + ' issues found with one month on the cover. The middle one came out ' + A.dayWords(s.median) + '. ' + f[0] + ' in 100 came out before the first of their month, ' + f[1] + ' on it, ' + f[2] + ' after it; ' + A.pct(s.far) + ' in 100 four weeks or more before.' + A.remark(y); };
  A.range1 = function () { var lo = Infinity, hi = -Infinity; A.YEARS().forEach(function (y) { var d = A.stats(y).median; lo = Math.min(lo, d); hi = Math.max(hi, d); }); return [lo, hi]; };          // the middle issue's day, the least and the greatest of the years
  A.BIN = 3;
  A.bins = function (y) { var o = A.year(y), out = [], i, lo = A.DATA.lo; for (i = 0; i < o.h.length; i += A.BIN) { var c = 0, j; for (j = i; j < Math.min(o.h.length, i + A.BIN); j++) c += o.h[j]; out.push({ d0: lo + i, c: c, share: c / o.n, ahead: lo + i < 0 }); } return out; };
  // the first guess: when did the middle issue of 1935 come out?
  A.Y1 = 1935; A.Q1 = ['Three weeks before its month', 'A week before its month', 'On about the first of its month', 'Two weeks into its month'];
  A.right1 = function () { var d = A.stats(A.Y1).median; return d <= -17 ? A.Q1[0] : d <= -4 ? A.Q1[1] : d < 7 ? A.Q1[2] : A.Q1[3]; };
  A.total = function () { var t = 0; A.DATA.years.forEach(function (x) { t += x.n; }); return t; };
  A.verdict1 = function (g) { var r = A.right1(), s = A.stats(A.Y1), f = A.three(s);
    return (g === r ? '✓ ' + r + '.' : '✗ You said: ' + g.toLowerCase() + '. It was: ' + r.toLowerCase() + '.') + ' By its publisher’s own statement the middle issue of ' + A.Y1 + ' came out ' + A.dayWords(s.median) + ': ' + f[0] + ' in 100 came out before the first, ' + f[1] + ' on it, ' + f[2] + ' after it. By the stated days, the middle issue came out in the first week of its month in each of the fourteen years counted, 1910 to 1975. Newsstand magazines were ahead, as everyone knows: they are a small part of these issues, among the blue bars.'; };
  // under the first picture: what kinds of papers the issues are, and the named magazines
  A.sayKinds = function () { var k = A.DATA.kinds[String(A.Y1)]; return 'Of a hundred issues drawn by lot from ' + A.Y1 + ' and sorted by their titles, ' + k.n + ' were magazines for the general public and ' + (k.t + k.o) + ' were trade papers or the papers of companies, churches, lodges and schools; the other ' + (100 - k.n - k.t - k.o) + ' were something else, could not be told, or were sorted two ways. So I named sixty newsstand magazines, from Harper’s to Action Comics, before my program looked for their issues: the middle one of the ' + A.DATA.pn[String(A.Y1)] + ' found in ' + A.Y1 + ' came out ' + A.fmt(A.DATA.panel[String(A.Y1)]) + ' days before its month.'; };
  // the named magazines
  A.mag = function (name) { for (var i = 0; i < A.DATA.mags.length; i++) if (A.DATA.mags[i].name === name) return A.DATA.mags[i]; return null; };
  A.lead = function (name, y) { var m = A.mag(name); return m && m.y[String(y)] ? m.y[String(y)][0] : null; };
  A.fmt = function (v) { var r = Math.round(v * 100) / 100; return (r < 0 ? '−' : '') + String(Math.abs(r)); };          // medians of whole days: whole, halves or quarters
  A.aheadWords = function (v) { var r = Math.round(Math.abs(v) * 10) / 10, s = (r === 1 ? '1 day' : r + ' days'); return v === 0 ? 'on the first day of its month' : v > 0 ? s + ' before its month began' : s + ' after the first of its month'; };
  A.RYEARS = function () { return A.YEARS().concat([1941, 1942, 1943, 1944]).sort(function (a, b) { return a - b; }); };          // every volume read: every fifth year, and the four between 1940 and 1945
  A.LYEARS = function () { return A.RYEARS().filter(function (y) { return A.DATA.panel[String(y)] !== undefined; }); };          // the second picture's years: those in which eight or more named magazines were found
  A.sayMag = function (name) { var m = A.mag(name), k = A.LYEARS().filter(function (y) { return m.y[String(y)]; }).length;
    var neg = A.LYEARS().some(function (y) { return m.y[String(y)] && m.y[String(y)][0] < 0; });
    return name + ': found in ' + k + ' of the ' + A.LYEARS().length + ' years. The figures are days before the month on the cover' + (neg ? ' (a minus: after the first)' : '') + ', the middle of the issues found. A half or a quarter is the mean of two middle figures.' + (A.NOTE[name] || ''); };
  A.NOTE = { 'Popular Mechanics': ' Its 30.5 for 1944 is what Popular Mechanics told the Copyright Office. In its own pages it announced the change for its issues of July to September 1944, as Popular Science did: see “When they moved, and why”.' };
  // the table under the second picture: for each year, the magazine's lead (null: fewer than three numbers found), the middle one of the named magazines found, and how many were found
  A.tableMag = function (name) { var m = A.mag(name); return A.LYEARS().map(function (y) { var c = m.y[String(y)]; return [y, c ? A.fmt(c[0]) : '–', A.fmt(A.DATA.panel[String(y)]), A.DATA.pn[String(y)]]; }); };
  A.NOTED = ['Popular Science', 'Ladies\' Home Journal', 'National Geographic', 'Reader\'s Digest', 'Action Comics', 'Seventeen'];
  A.M2 = 'Popular Science'; A.Q2 = [[45, 'About 45 days before'], [30, 'About 30 days before, as in 1940'], [14, 'Two weeks before'], [0, 'On the first of the month']];
  A.right2 = function () { var v = A.lead(A.M2, 1945); return v >= 38 ? 45 : v >= 22 ? 30 : v >= 7 ? 14 : 0; };
  A.med = function (v) { v = v.slice().sort(function (a, b) { return a - b; }); return v.length % 2 ? v[(v.length - 1) / 2] : (v[v.length / 2 - 1] + v[v.length / 2]) / 2; };
  // 1940 against 1945, for the magazines counted in both: how many came closer to their month by ten days or more, how many went further ahead by ten or more, and of the rest how many changed by a day or less
  A.turn = function () { var both = 0, big = 0, far = 0, small = 0, a40 = [], a45 = [], names = []; A.DATA.mags.forEach(function (m) { var a = m.y['1940'], b = m.y['1945']; if (!a || !b) return; both++; a40.push(a[0]); a45.push(b[0]); var d = a[0] - b[0]; if (d >= 10) big++; else if (d <= -10) { far++; names.push(m.name); } else if (Math.abs(d) <= 1) small++; });
    return { both: both, big: big, far: far, rest: both - big - far, small: small, m40: A.med(a40), m45: A.med(a45), farNames: names }; };
  A.verdict2 = function (g) { var r = A.right2(), k = A.DATA.turn, lab = function (v) { for (var i = 0; i < A.Q2.length; i++) if (A.Q2[i][0] === v) return A.Q2[i][1]; };
    return (g === r ? '✓ ' + lab(r) + '.' : '✗ You said: ' + lab(g).toLowerCase() + '. It was: ' + lab(r).toLowerCase() + '.') + ' For ' + k.ps45[0] + ' of its ' + k.ps45[1] + ' issues found in the catalog of 1945, ' + A.M2 + ' gave the first day of the cover month as its day of publication; in 1940 it had given a day ' + k.ps40[0] + ' to ' + k.ps40[1] + ' days before. It had told its readers so in June 1944: “the July 1944 issue will be published on June 9, the August issue on July 19, and the September issue on August 30”, and after that on or about the first of the cover month. The catalog has those three days.'; };
  A.sayTurn = function () { var t = A.turn(); return 'It was not alone. Of the ' + t.both + ' named magazines I can follow in both 1940 and 1945, ' + t.big + ' came closer to the month on their cover by ten days or more, ' + t.far + ' went further ahead by ten or more, and of the other ' + t.rest + ', ' + t.small + ' changed by a day or less. They were still ahead: the middle one of the ' + t.both + ' came out ' + A.fmt(t.m40) + ' days before its month in 1940 and ' + A.fmt(t.m45) + ' in 1945. (The table below has ' + A.fmt(A.DATA.panel['1940']) + ' and ' + A.fmt(A.DATA.panel['1945']) + ' for those years: that is the middle one of all the magazines found in each, ' + A.DATA.pn['1940'] + ' and ' + A.DATA.pn['1945'] + '.)'; };
  A.WHY = 'Why some moved: in 1941 McCall’s and the Ladies’ Home Journal changed for their advertisers (a historian wrote in 1956 that they “eliminated a gap of about twenty days”); in 1943 Redbook did, and a trade paper counted that among the publishers’ answers to a wartime cut in paper; in 1944 Popular Science and Popular Mechanics did together: “to bring the date when POPULAR SCIENCE MONTHLY goes on sale closer to the date on the cover”, the one told its readers; “Magazine and calendar will be in step”, the other told its advertisers.';
  // the first picture: bars of three days each
  A.W = 360; A.L = 8; A.R = 8; A.H1 = 170; A.B1 = 26; A.T1 = 14;
  A.x1 = function (d) { return A.L + (A.W - A.L - A.R) * (d - A.DATA.lo) / (A.DATA.hi + 1 - A.DATA.lo); };
  A.top1 = function () { var t = 0; A.DATA.years.forEach(function (o) { A.bins(o.y).forEach(function (b) { if (b.share > t) t = b.share; }); }); return t; };          // one scale for all years
  A.bars1 = function (y) { var top = A.top1(), base = A.H1 - A.B1; return A.bins(y).map(function (b) { var h = (base - A.T1) * b.share / top; return { x: A.x1(b.d0) + 1, w: A.x1(b.d0 + A.BIN) - A.x1(b.d0) - 2, y: base - h, h: h, ahead: b.ahead, d0: b.d0, share: b.share }; }); };
  // the second picture: a magazine's lead by year, and the panel's middle
  A.H2 = 190; A.B2 = 24; A.T2 = 12; A.V0 = -15; A.V1 = 90;
  A.x2 = function (y) { return 30 + (A.W - 30 - 12) * (y - 1910) / (1975 - 1910); };
  A.y2 = function (v) { v = Math.max(A.V0, Math.min(A.V1, v)); return A.T2 + (A.H2 - A.B2 - A.T2) * (A.V1 - v) / (A.V1 - A.V0); };
  A.pts2 = function (name) { var m = A.mag(name); return A.LYEARS().filter(function (y) { return m.y[String(y)]; }).map(function (y) { return { y: y, v: m.y[String(y)][0], x: A.x2(y), py: A.y2(m.y[String(y)][0]) }; }); };
  A.panel2 = function () { return A.LYEARS().filter(function (y) { return A.DATA.panel[String(y)] !== undefined; }).map(function (y) { return { y: y, v: A.DATA.panel[String(y)], x: A.x2(y), py: A.y2(A.DATA.panel[String(y)]) }; }); };
  // a line joins two points only where their years are neighbours among the volumes read (so 1915 and 1925, with 1920 between, are not joined)
  A.segs = function (pts) { var ry = A.RYEARS(), out = [], cur = []; pts.forEach(function (p, i) { if (i && ry.indexOf(p.y) - ry.indexOf(pts[i - 1].y) !== 1) { out.push(cur); cur = []; } cur.push(p); }); if (cur.length) out.push(cur); return out; };
  // the grey line is thin and dashed where it rests on fewer than twenty magazines at either end
  A.THIN = 20;
  A.pathParts = function (pts) { var solid = [], thin = []; A.segs(pts).forEach(function (s) { for (var i = 1; i < s.length; i++) { var d = 'M' + s[i - 1].x.toFixed(1) + ' ' + s[i - 1].py.toFixed(1) + ' L' + s[i].x.toFixed(1) + ' ' + s[i].py.toFixed(1); (Math.min(A.DATA.pn[String(s[i - 1].y)], A.DATA.pn[String(s[i].y)]) < A.THIN ? thin : solid).push(d); } }); return { solid: solid.join(' '), thin: thin.join(' ') }; };
  A.path = function (pts) { return A.segs(pts).filter(function (s) { return s.length > 1; }).map(function (s) { return s.map(function (p, i) { return (i ? 'L' : 'M') + p.x.toFixed(1) + ' ' + p.py.toFixed(1); }).join(' '); }).join(' '); };
  A.LOCKED = 'Guess, and you can see every fifth year from 1910 to 1975.';
  root.AHEAD = A; if (typeof module !== 'undefined') module.exports = { AHEAD: A };
})(typeof window !== 'undefined' ? window : globalThis);
