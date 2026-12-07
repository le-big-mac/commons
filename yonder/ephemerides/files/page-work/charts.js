/* agent3, 5 Dec 2026. The pictures of the page: small panels drawn into <div class="panel" data-fig="..."> from the
   numbers in FIG (put into the page by make_page.py). One hue for the book's error, ink for a fitted wave, a second
   hue where two years are told apart; every mark can be touched or hovered. Written out again after a visitor at
   a phone's width: the unit stands under each title, the Moon's axis says "phase", Mercury is in degrees. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  function el(n, a, p) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function txt(s, a, p) { var e = el('text', a, p); e.textContent = s; return e; }
  function sgn(v, d) { return v === 0 ? '0' : (v < 0 ? '−' : '+') + Math.abs(v).toFixed(d === undefined ? 0 : d); }
  var MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function day(key) { var p = key.split('-'); return parseInt(p[1], 10) + ' ' + MON[parseInt(p[0], 10) - 1]; }
  function doy(key) { var p = key.split('-'), m = parseInt(p[0], 10), d = parseInt(p[1], 10), c = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]; return c[m - 1] + d; }
  var MONTHS = [[15, 'Jan'], [74, 'Mar'], [135, 'May'], [196, 'Jul'], [258, 'Sep'], [319, 'Nov']];
  function frame(panel, o) {
    panel.innerHTML = ''; var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), Ht = o.h || 240, L = 44, Rt = o.right || 14, Tp = 42, Bt = o.xl ? 36 : 24;
    var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': o.aria}, panel);
    var sub = txt(o.sub, {x: 0, y: 29, class: 'lab'}, svg), long = 0; try { long = sub.getComputedTextLength(); } catch (e) { long = 0; }
    if (long > Wd) {          // a line wider than a narrow screen goes onto two lines, and the plot moves down by one
      var w = o.sub.split(' '), k = w.length; do { k--; sub.textContent = w.slice(0, k).join(' '); } while (k > 1 && sub.getComputedTextLength() > Wd);
      txt(w.slice(k).join(' '), {x: 0, y: 43, class: 'lab'}, svg); Tp += 14; Ht += 14; svg.setAttribute('viewBox', '0 0 ' + Wd + ' ' + Ht); svg.setAttribute('height', Ht);
    }
    var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
    var x = function (v) { return L + (v - o.x0) / (o.x1 - o.x0) * (Wd - L - Rt); }, y = function (v) { return Tp + (o.y1 - v) / (o.y1 - o.y0) * (Ht - Tp - Bt); };
    txt(o.title, {x: 0, y: 13, class: 'ttl'}, svg);
    o.yt.forEach(function (g) { el('line', {x1: L, x2: Wd - Rt, y1: y(g), y2: y(g), class: g === 0 ? 'axis' : 'gridl'}, svg); txt(sgn(g), {x: L - 6, y: y(g) + 4, 'text-anchor': 'end', class: 'tick'}, svg); });
    o.xt.forEach(function (t) { txt(t[1], {x: x(t[0]), y: Ht - Bt + 16, 'text-anchor': 'middle', class: 'tick'}, svg); el('line', {x1: x(t[0]), x2: x(t[0]), y1: Ht - Bt, y2: Ht - Bt + 4, class: 'axis'}, svg); });
    if (o.xl) txt(o.xl, {x: (L + Wd - Rt) / 2, y: Ht - 3, 'text-anchor': 'middle', class: 'lab'}, svg);
    function show(cx, cy, html) { tip.innerHTML = html; tip.style.visibility = 'visible'; var w = tip.offsetWidth, left = Math.max(0, Math.min(Wd - w, cx - w / 2)); tip.style.left = left + 'px'; tip.style.top = (cy > Ht / 2 ? cy - tip.offsetHeight - 12 : cy + 14) + 'px'; }
    function hide() { tip.style.visibility = 'hidden'; }
    return {svg: svg, x: x, y: y, Wd: Wd, Ht: Ht, L: L, Rt: Rt, Tp: Tp, Bt: Bt, show: show, hide: hide};
  }
  function curve(f, fn, a, b, cls) { var d = '', n = 120; for (var i = 0; i <= n; i++) { var v = a + (b - a) * i / n; d += (i ? 'L' : 'M') + f.x(v).toFixed(1) + ' ' + f.y(fn(v)).toFixed(1); } return el('path', {d: d, class: cls, fill: 'none'}, f.svg); }
  function dots(f, pts, cls, r, words) {            /* pts: [x, y, payload]; one nearest-point hit layer for the whole panel */
    pts.forEach(function (p) { el('circle', {cx: f.x(p[0]).toFixed(1), cy: f.y(p[1]).toFixed(1), r: r, class: cls}, f.svg); });
    var mark = el('circle', {r: r + 3, class: 'ring', visibility: 'hidden'}, f.svg), hit = el('rect', {x: f.L, y: f.Tp, width: f.Wd - f.L - f.Rt, height: f.Ht - f.Tp - f.Bt, fill: 'transparent'}, f.svg);
    function at(ev) { var b = f.svg.getBoundingClientRect(), s = f.Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * s, py = ((ev.touches ? ev.touches[0].clientY : ev.clientY) - b.top) * s, best = null, bd = 1e9;
      pts.forEach(function (p) { var dx = f.x(p[0]) - px, dy = f.y(p[1]) - py, d = dx * dx + dy * dy; if (d < bd) { bd = d; best = p; } });
      if (!best || bd > 1600) { mark.setAttribute('visibility', 'hidden'); f.hide(); return; }
      mark.setAttribute('cx', f.x(best[0])); mark.setAttribute('cy', f.y(best[1])); mark.setAttribute('visibility', 'visible'); f.show(f.x(best[0]), f.y(best[1]), words(best)); }
    hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', function () { mark.setAttribute('visibility', 'hidden'); f.hide(); });
  }
  function path(f, pts, cls) { var d = ''; pts.forEach(function (p, i) { d += (i ? 'L' : 'M') + f.x(p[0]).toFixed(1) + ' ' + f.y(p[1]).toFixed(1); }); return el('path', {d: d, class: cls, fill: 'none'}, f.svg); }
  var DRAW = {
    moon: function (panel, year) {
      var Y = FIG[year], c = Y.moon_fit, f = frame(panel, {h: 232, title: year, sub: 'the book’s Moon minus the sky’s, in minutes of arc', aria: 'The error of the almanac’s Moon on every day of ' + year + ' against the Moon’s phase: a wave that runs twice from new Moon to new Moon.', x0: 0, x1: 360, y0: -100, y1: 100, yt: [-90, -60, -30, 0, 30, 60, 90], xt: [[0, 'new'], [90, 'first quarter'], [180, 'full'], [270, 'last quarter'], [360, 'new']], xl: 'the Moon’s phase'});
      dots(f, Y.days.map(function (d) { return [d[1], d[2], d[0]]; }), 'pt', 2.6, function (p) { return day(p[2]) + ' ' + year + '<br>the book’s Moon ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + Math.abs(p[1]).toFixed(0) + ' minutes of arc'; });
      curve(f, function (D) { var r = D * Math.PI / 180; return c.constant + c.sin2D * Math.sin(2 * r) + c.cos2D * Math.cos(2 * r); }, 0, 360, 'fitl');
    },
    sun: function (panel) {
      var f = frame(panel, {title: 'The Sun, 1493 and 1498', sub: 'the book’s Sun minus the sky’s, in minutes of arc', aria: 'The error of the almanac’s Sun through 1498 and 1493: the same yearly wave in both years, from 25 minutes of arc ahead in February to 6 behind in August.', x0: 1, x1: 365, y0: -10, y1: 30, yt: [-10, 0, 10, 20, 30], xt: MONTHS});
      ['1493', '1498'].forEach(function (year, k) {
        var pts = FIG[year].days.map(function (d) { return [doy(d[0]), d[3], d[0]]; }); path(f, pts, 'ln s' + (k + 1));
        dots(f, pts, 'ptx', 0.1, function (p) { return day(p[2]) + ' ' + year + '<br>the book’s Sun ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + Math.abs(p[1]).toFixed(0) + ' minutes of arc'; });
      });
    },
    planet: function (panel, name) {
      var P = FIG['1498'].planets[name], f = frame(panel, {h: 200, title: 'Mercury, 1498', sub: 'the book’s Mercury minus the sky’s, in degrees', aria: 'The error of the almanac’s Mercury at every fifth day of 1498, in degrees: a spike of fourteen degrees at the end of March.', x0: 1, x1: 365, y0: -6, y1: 15, yt: [-5, 0, 5, 10, 15], xt: MONTHS});
      var pts = P.map(function (r) { return [doy(r[0]), r[1] / 60, r[0]]; }); path(f, pts, 'ln s1');
      dots(f, pts, 'pt', 2.6, function (p) { return day(p[2]) + ' 1498<br>the book’s Mercury ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + Math.abs(p[1]).toFixed(1) + ' degrees'; });
    },
    aspects: function (panel, year) {
      var A = FIG.aspects[year], f = frame(panel, {h: 226, title: year + ': ' + A.kind, sub: 'minutes by which the daily table has the hour later than printed', aria: 'The aspect hours of ' + year + ': how many minutes the daily table puts each after its printed hour, against the hours from the nearer noon.', x0: -12, x1: 12, y0: -120, y1: 120, yt: [-120, -60, 0, 60, 120], xt: [[-12, '12 h before'], [-6, '6'], [0, 'noon'], [6, '6'], [12, '12 h after']], xl: 'hours from the nearer noon'});
      curve(f, function (h) { return A.level + 4.5 * h; }, -12, 12, 'refl'); curve(f, function (h) { return A.level + A.slope * h; }, -12, 12, 'fitl');
      dots(f, A.rows.filter(function (r) { return Math.abs(r[1]) <= 120 && Math.abs(r[0]) <= 12; }).map(function (r) { return [r[0], r[1], r[2], r[3]]; }), 'pt', 2.8, function (p) { return day(p[2]) + ' ' + year + ', printed hour ' + p[3] + '<br>the daily table has it ' + Math.abs(p[1]).toFixed(0) + ' minutes ' + (p[1] < 0 ? 'earlier' : 'later'); });
    },
    rows: function (panel, year) {            /* every ten-day stretch of one year in each of the ten ways of cutting the days into tens: filled where its nine days between lie on the straight line */
      var R = FIG.rows[year], leap = parseInt(year, 10) % 4 === 0, ML = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], ND = leap ? 366 : 365;
      function date(d) { var k = 0; while (d > ML[k]) { d -= ML[k]; k++; } return d + ' ' + MON[k]; }
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 22, Rt = 8, Tp = 44, ch = 13, gp = 2, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': R.aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (d) { return L + (d - 1) / ND * (Wd - L - Rt); };
      txt(year + ': straight stretches of ten days', {x: 0, y: 13, class: 'ttl'}, svg); txt('each square: ten days of the Sun’s column', {x: 0, y: 29, class: 'lab'}, svg);
      MONTHS.forEach(function (q) { txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': 'middle', class: 'tick'}, svg); });
      for (var r = 0; r < 10; r++) {
        var yy = Tp + r * (ch + gp), s = R.rows[r]; txt(String(r), {x: L - 7, y: yy + ch - 2, 'text-anchor': 'end', class: 'tick'}, svg);
        for (var i = 0; i < s.length; i++) { var d = R.first[r] + 10 * i, x0 = x(d), w = x(d + 10) - x0, k = s.charAt(i), o = k === 'e' ? 0.5 : 0; el('rect', {x: (x0 + 0.75 + o).toFixed(1), y: yy + o, width: Math.max(1, w - 1.5 - 2 * o).toFixed(1), height: ch - 2 * o, rx: 2, class: k === '1' ? 'cw' : k === '0' ? 'cn' : 'ce'}, svg); }
      }
      el('line', {x1: x(R.june), x2: x(R.june), y1: Tp - 5, y2: Tp + Ph + 3, class: 'refl'}, svg);
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, py = ((ev.touches ? ev.touches[0].clientY : ev.clientY) - b.top) * sc;
        var r = Math.max(0, Math.min(9, Math.floor((py - Tp) / (ch + gp)))), dd = 1 + (px - L) / (Wd - L - Rt) * ND, i = Math.floor((dd - R.first[r]) / 10), s = R.rows[r]; if (i < 0 || i >= s.length) { off(); return; }
        var d = R.first[r] + 10 * i, x0 = x(d), w = x(d + 10) - x0, yy = Tp + r * (ch + gp), k = s.charAt(i);
        mark.setAttribute('x', x0 - 1); mark.setAttribute('y', yy - 1.5); mark.setAttribute('width', w + 2); mark.setAttribute('height', ch + 3); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = 'From ' + date(d) + ' to ' + date(d + 10) + ' ' + year + '<br>' + (k === '1' ? 'the nine days between lie on the straight line' : k === '0' ? 'the nine days between do not lie on the straight line' : 'the Sun moves a whole number of tens of minutes: any filling gives the same');
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + w / 2 - tw / 2)) + 'px'; tip.style.top = (r > 4 ? yy - tip.offsetHeight - 8 : yy + ch + 8) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
    days: function (panel, name) {            /* every piece of a planet's rounds as a column of ten squares, one for each day on which a ten-day stretch may begin, counted from the day the tables give (row 0); the bluer, the larger the share of the piece's evenly filled stretches that begin there */
      var P = FIG.days[name].pieces, n = P.length, AX = FIG.daysaxis, VERD = {t: 'the most: on the tables’ day', e: 'the most: on the day before the tables’ day', o: 'the most: on another day', n: 'no one day has the most'};
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 30, Rt = 8, Tp = 44, ch = 11, gp = 1, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': FIG.days[name].aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (j) { return L + (j - AX.from) / (AX.to - AX.from) * (Wd - L - Rt); };
      txt(name + ': ' + n + (name === 'Venus' ? ' rounds' : ' pieces'), {x: 0, y: 13, class: 'ttl'}, svg); txt('rows: days after (+) or before (−) the tables’ day', {x: 0, y: 29, class: 'lab'}, svg);
      var sx = Wd - Rt - 5 * 12 - 32; txt('fewer', {x: sx - 4, y: 13, 'text-anchor': 'end', class: 'tick'}, svg); txt('more', {x: sx + 5 * 12 + 2, y: 13, class: 'tick'}, svg);
      for (var q = 0; q < 5; q++) { el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cn'}, svg); if (q) el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cw', 'fill-opacity': (q / 4).toFixed(2)}, svg); }
      for (var r = 0; r < 10; r++) { var k = 5 - r, yy = Tp + r * (ch + gp); if (k % 2 === 0) txt(sgn(k), {x: L - 7, y: yy + ch - 1.5, 'text-anchor': 'end', class: 'tick'}, svg); if (k === 0) { el('line', {x1: L - 4, x2: L - 1, y1: yy + ch / 2, y2: yy + ch / 2, class: 'axis'}, svg); el('line', {x1: Wd - Rt + 1, x2: Wd - Rt + 4, y1: yy + ch / 2, y2: yy + ch / 2, class: 'axis'}, svg); } }
      AX.ticks.forEach(function (q) { if (q[0] === AX.from && Wd - L - Rt < 420) return; txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': q[0] === AX.from ? 'start' : 'middle', class: 'tick'}, svg); });
      P.forEach(function (p) {
        var c = p.slice(5), tot = 0, j, x0 = x(p[3]), cw = x(p[4]) - x0; for (j = 0; j < 10; j++) tot += c[j];
        for (j = 0; j < 10; j++) { var yy = Tp + (9 - j) * (ch + gp), a = Math.max(0, Math.min(1, (c[j] / tot - 0.05) / 0.3)), w = Math.max(1, cw - (cw > 5 ? 1 : 0.5)); el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cn'}, svg); if (a > 0.01) el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cw', 'fill-opacity': a.toFixed(2)}, svg); }
      });
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, jd = AX.from + (px - L) / (Wd - L - Rt) * (AX.to - AX.from), i = -1; for (var q = 0; q < n; q++) if (P[q][3] <= jd && jd < P[q][4]) i = q; if (i < 0) { off(); return; }
        var p = P[i], c = p.slice(5), tot = 0, x0 = x(p[3]), cw = x(p[4]) - x0; for (var j = 0; j < 10; j++) tot += c[j];
        var d = p[0].split('.'); mark.setAttribute('x', x0 - 1.5); mark.setAttribute('y', Tp - 1.5); mark.setAttribute('width', cw + 2); mark.setAttribute('height', Ph + 2); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = name + ', the round of ' + d[0] + ' ' + MON[parseInt(d[1], 10) - 1] + ' ' + d[2] + (name === 'Venus' ? '' : ': its part in ' + p[1]) + '<br>' + c[4] + ' of its ' + tot + ' evenly filled ten-day stretches begin on the tables’ day<br>' + VERD[p[2]];
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + cw / 2 - tw / 2)) + 'px'; tip.style.top = (Tp + Ph + 6) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
    halves: function (panel) {            /* all thirty-two years of the Sun's column, each cut at its June day: a column is a half-year, its ten squares the ten ways of cutting the days into tens; the bluer, the larger the share of that row's ten-day stretches that lie on the straight line */
      var C = FIG.halves.cols, n = C.length, AX = FIG.halves.axis;
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 22, Rt = 8, Tp = 44, ch = 12, gp = 1, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': FIG.halves.aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (j) { return L + (j - AX.from) / (AX.to - AX.from) * (Wd - L - Rt); };
      txt('Sun: ' + n + ' half-years', {x: 0, y: 13, class: 'ttl'}, svg); txt('rows as above; a column: half a year', {x: 0, y: 29, class: 'lab'}, svg);
      var sx = Wd - Rt - 5 * 12 - 20; txt('none', {x: sx - 4, y: 13, 'text-anchor': 'end', class: 'tick'}, svg); txt('all', {x: sx + 5 * 12 + 2, y: 13, class: 'tick'}, svg);
      for (var q = 0; q < 5; q++) { el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cn'}, svg); if (q) el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cw', 'fill-opacity': (q / 4).toFixed(2)}, svg); }
      for (var r = 0; r < 10; r += 2) txt(String(r), {x: L - 7, y: Tp + r * (ch + gp) + ch - 2, 'text-anchor': 'end', class: 'tick'}, svg);
      AX.ticks.forEach(function (q) { if (q[0] === AX.from && Wd - L - Rt < 420) return; txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': q[0] === AX.from ? 'start' : 'middle', class: 'tick'}, svg); });
      C.forEach(function (p) {
        var x0 = x(p[2]), cw = x(p[3]) - x0, w = Math.max(1, cw - (cw > 5 ? 1 : 0.5));
        for (var r = 0; r < 10; r++) { var yy = Tp + r * (ch + gp), a = p[16 + r] ? p[6 + r] / p[16 + r] : 0; el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cn'}, svg); if (a > 0.01) el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cw', 'fill-opacity': a.toFixed(2)}, svg); }
      });
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, jd = AX.from + (px - L) / (Wd - L - Rt) * (AX.to - AX.from), i = -1; for (var q = 0; q < n; q++) if (C[q][2] <= jd && jd < C[q][3]) i = q; if (i < 0) { off(); return; }
        var p = C[i], x0 = x(p[2]), cw = x(p[3]) - x0; mark.setAttribute('x', x0 - 1.5); mark.setAttribute('y', Tp - 1.5); mark.setAttribute('width', cw + 2); mark.setAttribute('height', Ph + 2); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = (p[1] === 'a' ? 'January to the June day of ' : 'The June day to December of ') + p[0] + '<br>row ' + p[4] + ': ' + p[6 + p[4]] + ' of ' + p[16 + p[4]] + ' stretches on the straight line<br>the next, row ' + p[5] + ': ' + p[6 + p[5]] + ' of ' + p[16 + p[5]];
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + cw / 2 - tw / 2)) + 'px'; tip.style.top = (Tp + Ph + 6) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
    share: function (panel) {
      var S = FIG.share.years, LOTS = FIG.share.lots, Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), Tp = 44, Ph = 236, Bt = 30, Lm = 34, Rt = 10, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': 'For each of the thirty-two years 1475 to 1506, how many parts in 100 of the Sun’s motion are missing from the printed aspect hours, with its range: about a third in 1475 to 1483, about nought in 1484 to 1488, high in 1489, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505, lower again in 1506. A diamond marks a year read from the first printing of 1474, a ring one from the Venice printing of 1484, a dot one from the Augsburg printing of 1488.'}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var lo = Math.min(-50, Math.floor(Math.min.apply(null, S.map(function (r) { return r.from; })) / 10) * 10), hi = Math.max(130, Math.ceil(Math.max.apply(null, S.map(function (r) { return r.to; })) / 10) * 10);
      var step = (Wd - Lm - Rt) / 32.6, x = function (yr) { return Lm + (yr - 1474.2) * step; }, rad = Math.max(3, Math.min(5.5, step * 0.42)), y = function (v) { return Tp + (hi - v) / (hi - lo) * Ph; };
      txt('How much of the shortcut, year by year', {x: 0, y: 13, class: 'ttl'}, svg); txt('parts in 100 of the Sun’s motion that are missing', {x: 0, y: 29, class: 'lab'}, svg);
      [0, 50, 100].forEach(function (g) { el('line', {x1: Lm, x2: Wd - Rt, y1: y(g), y2: y(g), class: g === 50 ? 'gridl' : 'axis'}, svg); txt(String(g), {x: Lm - 6, y: y(g) + 4, 'text-anchor': 'end', class: 'tick'}, svg); });
      [1475, 1480, 1485, 1490, 1495, 1500, 1505].forEach(function (t) { el('line', {x1: x(t), x2: x(t), y1: Tp + Ph, y2: Tp + Ph + 4, class: 'axis'}, svg); txt(String(t), {x: x(t), y: Tp + Ph + 18, 'text-anchor': 'middle', class: 'tick'}, svg); });
      LOTS.forEach(function (g) { el('line', {x1: x(g.from) - 0.4 * step, x2: x(g.to) + 0.4 * step, y1: y(g.share), y2: y(g.share), class: 'fitl'}, svg); });
      S.forEach(function (r) {
        var cx = x(r.year); el('line', {x1: cx, x2: cx, y1: y(r.from), y2: y(r.to), class: 'wh'}, svg); var cy = y(r.share), q = rad * 1.25; if (r.src === 'n') el('polygon', {points: cx + ',' + (cy - q) + ' ' + (cx + q) + ',' + cy + ' ' + cx + ',' + (cy + q) + ' ' + (cx - q) + ',' + cy, class: 'big'}, svg); else el('circle', {cx: cx, cy: cy, r: r.src === 'v' ? rad - 0.5 : rad, class: r.src === 'v' ? 'hol' : 'big'}, svg);
        var hit = el('rect', {x: cx - step / 2, y: Tp, width: step, height: Ph, fill: 'transparent'}, svg);
        function show() { tip.innerHTML = r.year + ': ' + sgn(Math.round(r.share)).replace('+', '') + ' in 100 (' + sgn(Math.round(r.from)).replace('+', '') + ' to ' + sgn(Math.round(r.to)).replace('+', '') + ')<br>' + r.n + ' aspect hours<br>' + (r.year === 1489 ? 'hours from the older printings, places from the Augsburg printing' : r.src === 'n' ? 'from the first printing (1474)' : r.src === 'v' ? 'from the Venice printing (1484)' : 'from the Augsburg printing (1488)'); tip.style.visibility = 'visible'; var w = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - w, cx - w / 2)) + 'px'; tip.style.top = (Tp + Ph + 4) + 'px'; }
        function hide() { tip.style.visibility = 'hidden'; }
        hit.addEventListener('mouseenter', show); hit.addEventListener('mouseleave', hide); hit.addEventListener('touchstart', show, {passive: true});
      });
    }
  };
  function all() { Array.prototype.forEach.call(document.querySelectorAll('.panel[data-fig]'), function (p) { var a = p.getAttribute('data-fig').split(':'); DRAW[a[0]](p, a[1]); }); }
  all(); var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(all, 150); });
})();
