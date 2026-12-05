// core.js -- what the page on the age of the news reckons and says, with no page in it (so that node can test it).  The figures come in as
// NEWS.DATA (pasted by build.py from page-data.json): world (the 1848 tables), box (the 1846 box, day by day), long (1842 to 1914).
(function (root) { 'use strict';
  var A = { DATA: null };
  A.median = function (a) { a = a.slice().sort(function (x, y) { return x - y; }); var n = a.length; return n ? (n % 2 ? a[(n - 1) / 2] : (a[n / 2 - 1] + a[n / 2]) / 2) : null; };
  A.rd = function (x) { return Math.floor(x + 0.5); };                       // whole days, halves up
  A.days = function (d) { d = A.rd(d); return d === 1 ? '1 day' : d + ' days'; };
  A.pc = function (k, n) { return Math.floor(100 * k / n + 0.5); };
  A.low = function (s) { return s.charAt(0).toLowerCase() + s.slice(1); };
  // ---------- part 1: the world in days, from the tables of 1848
  A.place = function (k) { var p = A.DATA.world.places, i; for (i = 0; i < p.length; i++) if (p[i].k === k) return p[i]; return null; };
  A.Q1 = ['constantinoe', 'bombay', 'hongkong', 'oregon'];                   // the four offered, in the order shown
  A.right1 = function () { var best = null; A.Q1.forEach(function (k) { var p = A.place(k); if (!best || p.fresh > best.fresh) best = p; }); return best.k; };
  A.verdict1 = function (k) {
    var r = A.place(A.right1()), p = A.place(k), o = A.Q1.map(A.place).sort(function (a, b) { return a.fresh - b.fresh; }),
      tail = ' When the table first showed a later date from ' + r.name + ', that date was ' + A.days(r.fresh) + ' old: more than four months (the middle case of ' + r.ch + '). From ' + o[2].name + ' ' + A.rd(o[2].fresh) + ' days, from ' + o[1].name + ' ' + A.rd(o[1].fresh) + ', from ' + o[0].name + ' ' + A.rd(o[0].fresh) + '. Oregon is on the paper’s own continent; yet on all ' + A.DATA.world.oc[0] + ' tables that give a date for both, its news is older than Hong Kong’s or Canton’s. Where the paper says how that news came, it came overland.';
    return (k === r.k ? '✓ ' + r.name + '.' : '✗ You said ' + p.name + '. It was ' + r.name + '.') + tail; };
  A.LADDER = ['neworleans', 'veracruz', 'liverpool', 'london', 'paris', 'berlin', 'cityofmexico', 'cuba', 'madrid', 'vienna', 'riodejaneiro', 'rome', 'athens', 'stpetersburg', 'constantinoe', 'santafe', 'lima', 'bombay', 'calcutta', 'singapore', 'lapaz', 'hongkong', 'capeofgoodhope', 'sandwichislands', 'cityofangels', 'sydney', 'oregon', 'newzealand'];
  A.SHORT = { cityofangels: 'City of Angels', sandwichislands: 'Sandwich Islands', lapaz: 'La Paz (California)' };                              // a name too long for the ladder's margin
  A.label = function (p) { return A.SHORT[p.k] || p.name; };
  A.ladder = function () { return A.LADDER.map(A.place).filter(function (p) { return p && p.fresh !== null; }).sort(function (a, b) { return a.fresh - b.fresh; }); };
  A.sayPlace = function (p) { return p.name + ': a later date first appeared ' + (p.ch === 1 ? 'once, ' + A.days(p.fresh) + ' old' : p.ch + ' times, ' + A.days(p.fresh) + ' old in the middle case') + '. It is on ' + p.n + ' of the ' + A.DATA.world.tables + ' tables, ' + (p.lo < 0 ? 'and on one its date is after the table’s own: a slip of the print or of the reading.' : 'and its date is never less than ' + A.days(p.lo) + ' old.'); };
  A.LW = 360; A.ROW = 18; A.LL = 118; A.LR = 34; A.LTOP = 170;              // the ladder: a row for each place, a bar as long as its days
  A.lx = function (d) { return A.LL + (A.LW - A.LL - A.LR) * Math.min(d, A.LTOP) / A.LTOP; };
  // ---------- part 2: the box of 1846, day by day
  A.MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'];
  A.MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  A.WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  A.date = function (n) { return new Date(Date.UTC(1845, 0, 1 + n)); };      // the figures count days from 1 January 1845
  A.boxDay = function (n) { var d = A.date(n); return A.MON[d.getUTCMonth()] + ' ' + d.getUTCDate(); };
  A.longDay = function (n) { var d = A.date(n); return A.WD[d.getUTCDay()] + ', ' + d.getUTCDate() + ' ' + A.MONTHS[d.getUTCMonth()] + ' ' + d.getUTCFullYear(); };
  A.iso = function (n) { return A.date(n).toISOString().slice(0, 10); };
  A.n2 = function () { return A.DATA.box.d.length; };
  A.boxAge = function (i) { var b = A.DATA.box; return b.d[i] - b.liv[i]; };
  A.knownAge = function (i) { var b = A.DATA.box; return b.d[i] - b.kn[i]; };
  A.noAge = function (i) { var b = A.DATA.box; return b.d[i] - b.no[i]; };
  A.index = function (isoDay) { var b = A.DATA.box, i; for (i = 0; i < b.d.length; i++) if (A.iso(b.d[i]) === isoDay) return i; return -1; };
  A.stat2 = function () { var k = [], bx = [], no = [], i, n = A.n2(), top = 0, low = 0, behind = 0;
    for (i = 0; i < n; i++) { k.push(A.knownAge(i)); bx.push(A.boxAge(i)); no.push(A.noAge(i)); if (k[i] > k[top]) top = i; if (k[i] < k[low]) low = i; if (bx[i] > k[i]) behind++; }
    return { n: n, known: A.median(k), box: A.median(bx), no: A.median(no), top: top, low: low, behind: behind }; };
  A.ANSWERS2 = [['About a week', 0, 10], ['About two weeks', 11, 17], ['Three to four weeks', 18, 31], ['More than six weeks', 43, 999]];
  A.right2 = function () { var m = A.stat2().known, i; for (i = 0; i < A.ANSWERS2.length; i++) if (m >= A.ANSWERS2[i][1] && m <= A.ANSWERS2[i][2]) return A.ANSWERS2[i][0]; return null; };
  A.verdict2 = function (pick) { var s = A.stat2(), r = A.right2();
    return (pick === r ? '✓ ' + r + '.' : '✗ You said ' + A.low(pick) + '. It was ' + A.low(r) + '.') + ' On the middle morning of the year the latest news from Liverpool was ' + A.days(s.known) + ' old, or a little less: the box was sometimes behind the paper’s own news pages. A steamer’s news was in print two to three weeks after she left; then it grew a day older every day until the next came in, and in winter the steamers came once a month. The best morning: ' + A.days(A.knownAge(s.low)) + '. The worst I found: ' + A.days(A.knownAge(s.top)) + '. The box above, of 10 March, is from an older morning than most.'; };
  A.sayDay = function (i) { var b = A.DATA.box, t = A.longDay(b.d[i]) + '. The box: London ' + A.boxDay(b.lon[i]) + ', Havre ' + A.boxDay(b.hav[i]) + ', Liverpool ' + A.boxDay(b.liv[i]) + ', New-Orleans ' + A.boxDay(b.no[i]) + '. ';
    if (b.bk.indexOf(i) >= 0) t += 'The box has gone back to an older date (I do not know why): it had shown Liverpool ' + A.boxDay(b.kn[i]) + ', which is ' + A.days(A.knownAge(i)) + ' old this morning.';
    else if (b.kn[i] > b.liv[i] && b.nm.indexOf(i) >= 0) t += 'The box is behind: Liverpool news to ' + A.boxDay(b.kn[i]) + ' is already in print, ' + A.days(A.knownAge(i)) + ' old.';
    else if (b.kn[i] > b.liv[i]) t += 'The box is behind: a later steamer’s news is already in print. The box will date it ' + A.boxDay(b.kn[i]) + ', ' + A.days(A.knownAge(i)) + ' old.';
    else t += 'Its latest Liverpool date is ' + A.days(A.knownAge(i)) + ' old.';
    return t + (A.noAge(i) < 0 ? ' Its New-Orleans date is after the paper’s own: a slip.' : ' New Orleans: ' + A.days(A.noAge(i)) + '.'); };
  A.EVENTS2 = [['1846-01-24', 'This morning the paper prints the Hibernia’s news, come “BY SPECIAL AND EXTRAORDINARY EXPRESS!”: “TWENTY-TWO DAYS LATER FROM EUROPE!” (later than the last news, of 13 December). The box does not show it for seven more issues.'],
    ['1846-02-19', 'The oldest morning I found: nothing later than 4 January, in the box or by my search of the news columns. The Cambria’s news is in the paper tomorrow.'],
    ['1846-05-05', 'The orange line dips here: the box gives New Orleans “May 6” in the paper of 5 May.'],
    ['1846-07-18', 'The Cambria’s news is headed “BY ELECTRIC TELEGRAPH”: it came from Boston over a line finished three weeks before. Fourteen days from Liverpool to this page, the youngest of the year.'],
    ['1846-07-27', 'From the 22nd to the 25th the box showed July 7. It stays at July 4 for twelve issues, until 8 August.'],
    ['1846-11-17', 'The Great Western came in last evening, sixteen days from Liverpool, and her news is in the paper. The box never shows her day, 31 October.']];
  A.notes2 = function () { return A.EVENTS2.map(function (e) { var i = A.index(e[0]); return [i, A.boxDay(A.DATA.box.d[i]).replace('.', '')]; }); };          // the mornings that have a note: index and a short name
  A.event2 = function (i) { var d = A.iso(A.DATA.box.d[i]), k; for (k = 0; k < A.EVENTS2.length; k++) if (A.EVENTS2[k][0] === d) return A.EVENTS2[k][1]; return ''; };
  A.W = 360; A.H2 = 200; A.L = 28; A.R = 8; A.T = 8; A.B = 22; A.TOP2 = 55;
  A.x2 = function (n) { return A.L + (A.W - A.L - A.R) * (n - 365) / 364; };                  // 1 January 1846 is day 365, 31 December day 729
  A.y2 = function (age) { return A.T + (A.H2 - A.T - A.B) * (1 - Math.max(0, Math.min(age, A.TOP2)) / A.TOP2); };
  A.path2 = function (age) { var b = A.DATA.box, s = '', i; for (i = 0; i < b.d.length; i++) s += (i ? 'L' : 'M') + A.x2(b.d[i]).toFixed(1) + ' ' + A.y2(age(i)).toFixed(1); return s; };
  // ---------- part 3: seventy years of dated news (six issues a year)
  A.G = function (key) { var g = A.DATA.long.groups, i; for (i = 0; i < g.length; i++) if (g[i].key === key) return g[i]; return null; };
  A.ages = function (key, y0, y1) { var c = A.G(key).cells, out = [], i, k; for (i = 0; i < c.length; i++) if (c[i][0] >= y0 && c[i][0] <= y1) for (k = 0; k < c[i][2]; k++) out.push(c[i][1]); return out.sort(function (a, b) { return a - b; }); };
  A.stat = function (key, y0, y1) { var a = A.ages(key, y0, y1), n = a.length, young = 0, old = 0, i; for (i = 0; i < n; i++) { if (a[i] <= 2) young++; if (a[i] >= 7) old++; }
    return { n: n, med: A.median(a), min: n ? a[0] : null, max: n ? a[n - 1] : null, young: young, old: old }; };
  A.sayYear = function (key, y) { var g = A.G(key), s = A.stat(key, y, y), a = A.ages(key, y, y);
    if (!s.n) return y + ': nothing dated from ' + g.name + ' in the issues read.';
    if (s.n < 5) return y + ': ' + (s.n === 1 ? 'one dated item from ' + g.name + ' in the issues read, ' + A.days(a[0]) + ' old.' : s.n + ' dated items from ' + g.name + ' in the issues read: ' + a.slice(0, -1).join(', ') + ' and ' + A.days(a[s.n - 1]) + ' old.');
    return y + ': ' + s.n + ' dated items from ' + g.name + '. The middle one is ' + A.days(s.med) + ' old; ' + (s.young === s.n ? 'all ' + s.n : s.young + ' of the ' + s.n) + ' are at most two days old' + (s.old ? ', and ' + s.old + (s.old === 1 ? ' is' : ' are') + ' a week old or more.' : '.'); };
  A.EVENTS3 = [[1866, 'ENG', 'In the summer of 1866 the news began to cross by cable. In the issue of 6 August most of it is two to four days old; in the two issues of November, one day.']];
  A.event3 = function (key, y) { for (var i = 0; i < A.EVENTS3.length; i++) if (A.EVENTS3[i][0] === y && A.EVENTS3[i][1] === key) return A.EVENTS3[i][2]; return ''; };
  A.H3 = 210; A.TOP3 = 45;
  A.x3 = function (y) { return A.L + (A.W - A.L - A.R) * (y - A.DATA.long.y0) / (A.DATA.long.y1 - A.DATA.long.y0); };
  A.y3 = function (age) { return A.T + (A.H3 - A.T - A.B) * (1 - Math.min(age, A.TOP3) / A.TOP3); };
  A.r3 = function (n) { return Math.min(3.2, 0.7 + 0.6 * Math.sqrt(n)); };
  A.dots = function (key) { var c = A.G(key).cells, m = {}, out = [], i, k; for (i = 0; i < c.length; i++) { k = c[i][0] + ':' + Math.min(c[i][1], A.TOP3); m[k] = (m[k] || 0) + c[i][2]; }
    for (k in m) out.push([+k.split(':')[0], +k.split(':')[1], m[k]]); return out.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }); };
  A.LOCKED = 'Guess, and you will see the table itself, the world as it had it, and then a year of mornings.';
  if (typeof module !== 'undefined' && module.exports) module.exports = { NEWS: A }; else root.NEWS = A;
})(typeof window !== 'undefined' ? window : this);
