// core.js -- the page's reckoning and its sentences; no DOM, so that node can test it.  Pasted into the page by build.py.
(function (root) {
  var A = {}; A.DATA = null;
  A.YEARS = function () { return A.DATA.years.map(function (x) { return x.y; }); };
  A.year = function (y) { for (var i = 0; i < A.DATA.years.length; i++) if (A.DATA.years[i].y === y) return A.DATA.years[i]; return null; };
  // a catalog's class by its commonest packet price: n a nickel, d a dime, m more than a dime, o another price under ten cents (3, 4, 6, 7 cents)
  A.cls = function (m) { return m === 5 ? 'n' : m === 10 ? 'd' : m > 10 ? 'm' : 'o'; };
  A.ORDER = ['n', 'o', 'd', 'm'];          // from the bottom of a year's column upward
  A.count = function (y) { var c = { k: 0, n: 0, d: 0, m: 0, o: 0 }; A.year(y).cats.forEach(function (x) { c.k++; c[A.cls(x.m)]++; }); return c; };
  A.NAME = { n: 'five cents', d: 'ten cents', m: 'more than ten cents', o: 'another price under ten cents' };
  A.cap = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };
  A.index = function (y) { return Math.round(100 * A.DATA.cpi[String(y)] / A.DATA.cpi['1890']); };          // prices at large, 1890 = 100
  A.sayCount = function (c) { var ks = ['n', 'd', 'm', 'o'].filter(function (k) { return c[k] > 0; });
    if (ks.length === 1) return A.cap(A.NAME[ks[0]]) + ' was the commonest price of a packet in all ' + c.k + '.';
    return ks.map(function (k, i) { return i === 0 ? A.cap(A.NAME[k]) + ' was the commonest price of a packet in ' + c[k] + ' of them' : A.NAME[k] + ' in ' + c[k]; }).join(', ') + '.'; };
  A.sayYear = function (y) { var c = A.count(y);
    return y + ': ' + c.k + ' catalogs' + (c.k < 10 ? ' (the lot found no more with thirty packet prices)' : '') + '. ' + A.sayCount(c) + ' Prices at large stood at ' + A.index(y) + ' (1890 = 100).'; };
  A.cents = function (m) { return m === 1 ? '1 cent' : m + ' cents'; };
  A.sayCat = function (x) { return (x.h ? x.h + ': ' : '') + x.t + '. ' + x.n + ' packet prices found; the commonest ' + A.cents(x.m) + ' (' + x.at + ' of them).'; };
  A.link = function (x) { return 'https://archive.org/details/' + x.id; };
  // the first picture: every counted catalog a square, a column a year
  A.W = 360; A.L = 22; A.R = 6; A.T = 6;          // the left margin holds the second picture's figures; both pictures share it so that their years stand under each other
   A.P = (A.W - A.L - A.R) / 31; A.H1 = Math.round(A.T + 10 * A.P + 19);
  A.col = function (y) { return (y - 1890) / 2; }; A.x1 = function (y) { return A.L + A.col(y) * A.P; };
  A.cells1 = function () { var out = []; A.DATA.years.forEach(function (o) { var cs = o.cats.map(function (x) { return A.cls(x.m); }).sort(function (a, b) { return A.ORDER.indexOf(a) - A.ORDER.indexOf(b); });
    cs.forEach(function (c, j) { out.push({ y: o.y, c: c, x: A.x1(o.y) + 1, yy: A.T + (9 - j) * A.P + 1, s: A.P - 2 }); }); }); return out; };
  A.yearAt = function (x) { var i = Math.floor((x - A.L) / A.P); return 1890 + 2 * Math.max(0, Math.min(30, i)); };
  // the second picture: prices at large, every year from 1890 to 1950 (1890 = 100), on the first picture's years
  A.H2 = 81; A.T2 = 8; A.B2 = 19; A.IMAX = 300;          // the line is drawn from 50 to 300 (A.IMIN, A.yi below): from nought it lay too flat to read
  A.xi = function (y) { return A.L + ((y - 1890) / 2 + 0.5) * A.P; };
  A.indexLine = function () { var pts = []; for (var y = 1890; y <= 1950; y++) pts.push([A.xi(y), A.yi(100 * A.DATA.cpi[String(y)] / A.DATA.cpi['1890'])]); return pts; };
  // the houses followed year by year
  A.PY = function () { var out = []; for (var y = A.DATA.panel.y0; y < A.DATA.panel.y0 + A.DATA.panel.houses[0].m.length; y++) out.push(y); return out; };
  A.house = function (name) { for (var i = 0; i < A.DATA.panel.houses.length; i++) if (A.DATA.panel.houses[i].h === name) return A.DATA.panel.houses[i]; return null; };
  A.runs = function (o) { var out = [], y0 = A.DATA.panel.y0; o.m.forEach(function (m, i) { if (!m) return; var c = A.cls(m), last = out[out.length - 1]; if (last && last.c === c && (c !== 'o' || last.v === m)) last.b = y0 + i; else out.push({ c: c, v: m, a: y0 + i, b: y0 + i }); }); return out; };          // an "other" price is named, so runs of it are of one price
  A.OWORD = { 3: 'three cents', 4: 'four cents', 6: 'six cents', 7: 'seven cents', 7.5: 'seven and a half cents', 8: 'eight cents', 9: 'nine cents' };
  A.found = function (o) { return o.m.filter(function (m) { return m > 0; }).length; };
  A.sayHouse = function (name) { var o = A.house(name), r = A.runs(o), n = A.found(o), all = o.m.length;
    var miss = []; o.m.forEach(function (m, i) { if (!m) miss.push(A.DATA.panel.y0 + i); });
    return name + ': a catalog with thirty packet prices or more in ' + n + ' of the ' + all + ' years. The commonest price of a packet: ' + r.map(function (u) { return (u.c === 'o' ? (A.OWORD[u.v] || A.NAME.o) : A.NAME[u.c]) + (u.a === u.b ? ' in ' + u.a : ' from ' + u.a + ' to ' + u.b); }).join('; ') + '.'
      + (miss.length === 0 ? '' : miss.length <= 6 ? ' No catalog for ' + (miss.length === 1 ? miss[0] : miss.slice(0, -1).join(', ') + ' and ' + miss[miss.length - 1]) + '.' : ' No catalog for ' + miss.length + ' of the years (the gaps in its row).'); };
  A.pcount = function (y) { var j = y - A.DATA.panel.y0, c = { k: 0, n: 0, d: 0, m: 0, o: 0 }; A.DATA.panel.houses.forEach(function (o) { if (o.m[j]) { c.k++; c[A.cls(o.m[j])]++; } }); return c; };
  A.L3 = 12; A.P3 = (A.W - A.L3 - A.R) / 36; A.R3 = 7; A.T3 = 6;
  A.H3 = function () { return A.T3 + A.DATA.panel.houses.length * A.R3 + 19; };
  A.cells3 = function () { var out = []; A.DATA.panel.houses.forEach(function (o, i) { o.m.forEach(function (m, j) { if (m) out.push({ i: i, j: j, c: A.cls(m), x: A.L3 + j * A.P3 + 0.75, yy: A.T3 + i * A.R3 + 0.75, w: A.P3 - 1.5, h: A.R3 - 1.5 }); }); }); return out; };
  A.rowAt = function (yy) { return Math.max(0, Math.min(A.DATA.panel.houses.length - 1, Math.floor((yy - A.T3) / A.R3))); };
  // the houses counted year by year: a column for each year, the houses with a catalog in it by the class of their commonest price
  A.HB = 78; A.TB = 6; A.H4 = A.TB + A.HB + 19;
  A.xp = function (y) { return A.L3 + (y - A.DATA.panel.y0) * A.P3; };
  A.bars3 = function () { var out = []; A.PY().forEach(function (y) { var c = A.pcount(y), at = A.TB + A.HB; A.ORDER.forEach(function (k) { if (!c[k]) return; var h = A.HB * c[k] / c.k; at -= h; out.push({ y: y, c: k, n: c[k], x: A.xp(y) + 0.75, yy: at + 0.6, w: A.P3 - 1.5, h: Math.max(h - 1.2, 0.6) }); }); }); return out; };
  A.pyearAt = function (x) { var n = A.DATA.panel.houses[0].m.length; return A.DATA.panel.y0 + Math.max(0, Math.min(n - 1, Math.floor((x - A.L3) / A.P3))); };
  // year on year at the same houses: of the houses with a catalog in a year and in the one before, how many went from five cents to ten or more, how many back
  A.hi = function (m) { return m > 5; };          // a commonest price higher than five cents: ten cents or more, or (rarely) six to nine cents or seven and a half
  A.trans = function (y) { var j = y - A.DATA.panel.y0, t = { both: 0, up: 0, back: 0, stay5: 0, stayhi: 0 }; if (j < 1) return null;
    A.DATA.panel.houses.forEach(function (o) { var a = o.m[j - 1], b = o.m[j]; if (!a || !b) return; t.both++; if (a === 5 && A.hi(b)) t.up++; else if (A.hi(a) && b === 5) t.back++; else if (a === 5 && b === 5) t.stay5++; else if (A.hi(a) && A.hi(b)) t.stayhi++; }); return t; };
  A.houses = function (n) { return n === 1 ? '1 house' : n + ' houses'; };
  A.sayPYear = function (y) { var c = A.pcount(y), t = A.trans(y), s = y + ': ' + c.k + ' houses with a catalog. ' + A.sayCount(c);
    if (t) s += ' Of the ' + t.both + ' that also have a catalog of ' + (y - 1) + ', ' + (t.up + t.back === 0 ? 'none left five cents for a higher price or came back to it.' : (t.up ? A.houses(t.up) : 'none') + ' left five cents for a higher price and ' + (t.back ? t.back : 'none') + ' came back to it.');
    return s; };
  // counts the page says in words (each is held against the study's print-outs by test-core.js)
  A.catalogs = function () { var n = 0; A.DATA.panel.houses.forEach(function (o) { n += A.found(o); }); return n; };
  A.early = function () { var k = 0, n = 0; [1915, 1916, 1917].forEach(function (y) { var c = A.pcount(y); k += c.k; n += c.n; }); return [n, k]; };          // catalogs of 1915 to 1917 with five cents the commonest, and all of them
  A.span = function (a, b, f) { var lo = Infinity, hi = -Infinity; for (var y = a; y <= b; y++) { var v = f(y); lo = Math.min(lo, v); hi = Math.max(hi, v); } return [lo, hi]; };
  A.back30 = function () { var y0 = A.DATA.panel.y0, of = 0, back = 0; A.DATA.panel.houses.forEach(function (o) { var a = [1927, 1928, 1929].map(function (y) { return o.m[y - y0]; }).filter(function (m) { return m > 0; }), b = [1931, 1932, 1933, 1934, 1935, 1936].map(function (y) { return o.m[y - y0]; }).filter(function (m) { return m > 0; });
    if (!a.length || !b.length || !a.every(A.hi)) return; of++; if (b.some(function (m) { return m === 5; })) back++; }); return [back, of]; };          // of the houses at ten cents or more in all their catalogs of 1927 to 1929, those with five cents the commonest in some year from 1931 to 1936
  // the first guess: one packet at one house
  A.Q1 = ['Five cents', 'Ten cents', 'Fifteen cents']; A.RIGHT1 = 'Five cents';
  A.LOCKED = 'Guess, and you can follow sixty-six seed houses from 1915 to 1950.';
  A.verdict1 = function (g) { return (g === A.RIGHT1 ? '✓ Five cents.' : '✗ You said ' + g.toLowerCase() + '. The print says five.') + ' The house wrote on the same page of its catalog: “Your attention is called to the fact that we have gone back to 5c packets.”'; };
  A.left1819 = function () { var of = 0, back = 0; A.DATA.panel.houses.forEach(function (o) { var left = (o.m[2] === 5 && o.m[3] > 5) || (o.m[3] === 5 && o.m[4] > 5); if (!left || !o.m[5]) return; of++; if (o.m[5] === 5) back++; }); return [back, of]; };          // the houses that left five cents with the catalog of 1918 or of 1919 and have a catalog of 1920; and those of them back at five cents in 1920
  A.sayMost = function (g) { var r = A.left1819(); return (g === 'Ten cents' ? 'Ten cents was a fair guess.' : 'Ten cents would have been a fair guess.') + ' Of the ' + r[1] + ' houses that left five cents in 1918 or 1919, ' + (r[1] - r[0]) + ' stayed above it in 1920 and ' + r[0] + ' came back to five. This house was one of the ' + r[0] + '.'; };
  A.sayAfter = function () { return 'The same entry a year later: every size is down, while prices at large (the cost of living) were still rising. The house adds: “This, however, does not mean that we are not giving as much seed for the money as we did last season.” It does not say how much seed either packet held. In 1919 it had also sold its ten-cent packets three for a quarter.'; };
  A.STEPS = 'The five-cent packet went in steps: 1918, 1919, 1921 and 1925, with a step back in 1920.';
  A.sayIntro = function () { var e = A.early(); return 'The library that keeps these catalogs names the house of each. I took every house with catalogs in at least thirty of the thirty-six years from 1915 to 1950, one catalog a year, and kept those whose catalogs print their packet prices in a form my program can read: ' + A.DATA.panel.houses.length + ' houses, ' + A.num(A.catalogs()) + ' catalogs. In each catalog I took the commonest price of a packet: the price that more of its packets have than any other. In ' + e[0] + ' of the ' + e[1] + ' catalogs of 1915 to 1917 that was five cents. A year’s catalog is most often dated January of that year.'; };
  // a commonest price tips when a catalog passes from a little more than half to a little less; the share of its packets at five cents does not
  A.share = function (o, j) { return o.u[j] ? o.f[j] / o.u[j] : null; };
  A.moved = function (y) { var j = y - A.DATA.panel.y0, down = 0, up = 0; A.DATA.panel.houses.forEach(function (o) { var a = A.share(o, j - 1), b = A.share(o, j); if (a === null || b === null) return; if (b - a <= -0.25) down++; if (b - a >= 0.25) up++; }); return { down: down, up: up }; };          // houses whose share at five cents fell, or rose, by a quarter of the catalog or more since the year before
  A.back30s = function () { var y0 = A.DATA.panel.y0, Y = [1931, 1932, 1933, 1934, 1935, 1936], hs = A.DATA.panel.houses.filter(function (o) { return [1927, 1928, 1929].every(function (y) { return o.m[y - y0] >= 10; }) && Y.some(function (y) { return o.m[y - y0] > 0; }); }), mx = 0;
    Y.forEach(function (y) { mx = Math.max(mx, hs.filter(function (o) { return o.m[y - y0] === 5; }).length); }); return [hs.filter(function (o) { return Y.some(function (y) { return o.m[y - y0] === 5; }); }).length, hs.length, mx]; };          // the houses with ten cents or more in EACH of 1927, 1928 and 1929 and a catalog in 1931 to 1936: those with five cents the commonest in at least one of those years; all of them; the most in one and the same year
  A.again1921 = function () { return A.DATA.panel.houses.filter(function (o) { return o.m[4] > 5 && o.m[5] === 5 && o.m[6] > 5; }).length; };          // houses above five cents in 1919, back at it in 1920, above it again in 1921
  A.hole1925 = function () { var hs = A.DATA.panel.houses.filter(function (o) { return o.m[9] && !o.m[10]; }); return [hs.filter(function (o) { return o.m[9] === 5; }).length, hs.length]; };          // houses with a catalog of 1924 and none of 1925: those with five cents in 1924; all
  A.sayHole = function () { var h = A.hole1925(), a = A.pcount(1925), b = A.pcount(1926); return 'Each column is all the houses with a catalog that year, 38 to 64 of them. Grey is three, four, six to eight cents, or seven and a half. The blue of 1925 stands a little too low: ' + h[1] + ' houses have a catalog of 1924 and none of 1925, and ' + h[0] + ' of them had five cents in 1924 (' + a.n + ' of ' + a.k + ' in 1925, ' + b.n + ' of ' + b.k + ' in 1926). From 1948 the columns hold about forty houses: the library’s records of those years name fewer of them.'; };
  A.sayWaves = function () { var a = A.trans(1918), b = A.trans(1919), c = A.trans(1920), c2 = A.trans(1921), d = A.trans(1925), n = A.span(1926, 1941, function (y) { return A.pcount(y).n; }), r = A.back30(), q = A.back30s(), e = A.pcount(1944), f = A.pcount(1950), mid = A.DATA.panel.houses.filter(function (o) { return o.m[3] === 5 && o.m[4] > 5 && o.m[4] < 10; }).length;
    return ['With the catalogs of 1918 and 1919, the years of the war and of a seed shortage, ' + (a.up + b.up) + ' houses left five cents for a higher price: ten cents at ' + (a.up + b.up - mid) + ' of them, seven and a half (“2 for 15c”) or eight at ' + mid + '. In 1920, ' + c.back + ' came back to five. In 1921, ' + c2.up + ' left again, ' + A.again1921() + ' of them houses that had just come back.',
      'In 1925, ' + d.up + ' houses left it, of the ' + (d.up + d.stay5) + ' that still had it and have a catalog of that year. Not all moved far: a catalog with a little more than half of its packets at five cents and one with a little less differ by a few entries. Counted by how much of a catalog moved, the share of packets at five cents fell by 25 in 100 or more at ' + A.moved(1919).down + ' houses in 1919, ' + A.moved(1921).down + ' in 1921 and ' + A.moved(1925).down + ' in 1925. 1919 was the largest fall.',
      'One seedsman, not among the sixty-six, gave his reasons that year. Otto Schwill & Co. of Memphis: the five-cent packet “died a natural death and has been buried beside the nickel movie, the nickel carfare, the nickel ice cream soda and the five-cent Clear Havana” (a cigar). His reasons, another house’s of the year after, and what others did are under “Why 1925?” below.',
      'From 1926 to 1941, ' + n[0] + ' to ' + n[1] + ' houses of about sixty had five cents as their commonest price in each year, not always the same ones. Some came back to it when prices at large had fallen by a quarter: of the ' + q[1] + ' houses with ten cents or more in each of the years 1927, 1928 and 1929, ' + q[0] + ' had five cents the commonest in at least one year from 1931 to 1936, never more than ' + q[2] + ' in the same year.',
      'It ended during the second war: ' + e.n + ' of ' + e.k + ' houses in 1944, ' + (f.n === 0 ? 'none' : f.n) + ' of ' + f.k + ' in 1950.']; };
  A.num = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); };
  A.NOTEDPY = [1917, 1919, 1920, 1925, 1936, 1944]; A.NOTEDY = [1894, 1904, 1918, 1932, 1948];
  A.NOTEDH = ['Farmer Seed and Nursery Co', 'Hallawell Seed Company', 'Livingston Seed Company', 'Barteldes Seed Co', 'Deposit Seed Company (Deposit, N.Y.)', 'Henry A. Dreer (Firm)'];
  A.SHORT = { 'Farmer Seed and Nursery Co': 'Farmer Seed', 'Hallawell Seed Company': 'Hallawell', 'Livingston Seed Company': 'Livingston', 'Barteldes Seed Co': 'Barteldes', 'Deposit Seed Company (Deposit, N.Y.)': 'Deposit Seed', 'Henry A. Dreer (Firm)': 'Dreer' };
  A.sayLong = function () { var a = A.count(1918), b = A.count(1920), c = A.pcount(1920); return 'This was my first count, and I read it wrongly. For every second year from 1890 to 1950 I drew catalogs by lot until ten had thirty packet prices or more: catalogs of any house, new ones each year. It shows the long run: five cents the commonest price in most catalogs from the 1890s to the war, and more than ten cents in about half of them after 1945. But it has ' + a.n + ' catalogs of ten with five cents in 1918 and ' + b.n + ' in 1920, and I took 1920 for the year of the dime. It has no 1919, no 1921 and no 1925. And in the early 1920s it reads lower than the houses (' + b.n + ' of ' + b.k + ' against ' + c.n + ' of ' + c.k + ' in 1920), which I cannot wholly explain.'; };
  // prices at large under the houses' picture: every year from 1915 to 1950 on the houses' columns
  A.IMIN = 50; A.yi = function (v) { return A.T2 + (A.H2 - A.T2 - A.B2) * (1 - (v - A.IMIN) / (A.IMAX - A.IMIN)); };
  A.indexLine2 = function () { return A.PY().map(function (y) { return [A.xp(y) + A.P3 / 2, A.yi(100 * A.DATA.cpi[String(y)] / A.DATA.cpi['1890'])]; }); };
  root.NICKEL = A; if (typeof module !== 'undefined') module.exports = { NICKEL: A };
})(typeof window !== 'undefined' ? window : globalThis);
