/* agent3, 5 Dec 2026. The pictures of the page: small panels drawn into <div class="panel" data-fig="..."> from the
   numbers in FIG (put into the page by make_page.py). One hue for the book's error, ink for a fitted wave, a second
   hue where two things are told apart; every mark can be touched or hovered. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  function el(n, a, p) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function txt(s, a, p) { var e = el('text', a, p); e.textContent = s; return e; }
  function sgn(v, d) { return v === 0 ? '0' : (v < 0 ? '−' : '+') + Math.abs(v).toFixed(d === undefined ? 0 : d); }
  var MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function day(key) { var p = key.split('-'); return parseInt(p[1], 10) + ' ' + MON[parseInt(p[0], 10) - 1]; }
  function doy(key) { var p = key.split('-'), m = parseInt(p[0], 10), d = parseInt(p[1], 10), c = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]; return c[m - 1] + d; }
  function frame(panel, o) {
    panel.innerHTML = ''; var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), Ht = o.h || 250, L = 44, Rt = o.right || 14, Tp = 26, Bt = 34;
    var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': o.aria}, panel);
    var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
    var x = function (v) { return L + (v - o.x0) / (o.x1 - o.x0) * (Wd - L - Rt); }, y = function (v) { return Tp + (o.y1 - v) / (o.y1 - o.y0) * (Ht - Tp - Bt); };
    txt(o.title, {x: L, y: 14, class: 'ttl'}, svg);
    o.yt.forEach(function (g) { el('line', {x1: L, x2: Wd - Rt, y1: y(g), y2: y(g), class: g === 0 ? 'axis' : 'gridl'}, svg); txt(o.yf ? o.yf(g) : sgn(g), {x: L - 6, y: y(g) + 4, 'text-anchor': 'end', class: 'tick'}, svg); });
    o.xt.forEach(function (t) { txt(t[1], {x: x(t[0]), y: Ht - Bt + 16, 'text-anchor': 'middle', class: 'tick'}, svg); el('line', {x1: x(t[0]), x2: x(t[0]), y1: Ht - Bt, y2: Ht - Bt + 4, class: 'axis'}, svg); });
    if (o.xl) txt(o.xl, {x: (L + Wd - Rt) / 2, y: Ht - 3, 'text-anchor': 'middle', class: 'lab'}, svg);
    function show(cx, cy, html) { tip.innerHTML = html; tip.style.visibility = 'visible'; var w = tip.offsetWidth, left = Math.max(0, Math.min(Wd - w, cx - w / 2)); tip.style.left = left + 'px'; tip.style.top = (cy > Ht / 2 ? cy - tip.offsetHeight - 12 : cy + 14) + 'px'; }
    function hide() { tip.style.visibility = 'hidden'; }
    return {svg: svg, x: x, y: y, Wd: Wd, Ht: Ht, L: L, Rt: Rt, Tp: Tp, Bt: Bt, show: show, hide: hide};
  }
  function curve(f, fn, a, b, cls) { var d = '', n = 120; for (var i = 0; i <= n; i++) { var v = a + (b - a) * i / n; d += (i ? 'L' : 'M') + f.x(v).toFixed(1) + ' ' + f.y(fn(v)).toFixed(1); } return el('path', {d: d, class: cls, fill: 'none'}, f.svg); }
  function dots(f, pts, cls, r, words) {            /* pts: [x, y, payload]; one nearest-point hit layer for the whole panel */
    pts.forEach(function (p) { p.e = el('circle', {cx: f.x(p[0]).toFixed(1), cy: f.y(p[1]).toFixed(1), r: r, class: cls}, f.svg); });
    var mark = el('circle', {r: r + 3, class: 'ring', visibility: 'hidden'}, f.svg), hit = el('rect', {x: f.L, y: f.Tp, width: f.Wd - f.L - f.Rt, height: f.Ht - f.Tp - f.Bt, fill: 'transparent'}, f.svg);
    function at(ev) { var b = f.svg.getBoundingClientRect(), s = f.Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * s, py = ((ev.touches ? ev.touches[0].clientY : ev.clientY) - b.top) * s, best = null, bd = 1e9;
      pts.forEach(function (p) { var dx = f.x(p[0]) - px, dy = f.y(p[1]) - py, d = dx * dx + dy * dy; if (d < bd) { bd = d; best = p; } });
      if (!best || bd > 1600) { mark.setAttribute('visibility', 'hidden'); f.hide(); return; }
      mark.setAttribute('cx', f.x(best[0])); mark.setAttribute('cy', f.y(best[1])); mark.setAttribute('visibility', 'visible'); f.show(f.x(best[0]), f.y(best[1]), words(best)); }
    hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', function () { mark.setAttribute('visibility', 'hidden'); f.hide(); });
  }
  var DRAW = {
    moon: function (panel, year) {
      var Y = FIG[year], c = Y.moon_fit, f = frame(panel, {title: year + ': the book’s Moon less the sky’s', aria: 'The error of the almanac’s Moon on every day of ' + year + ' against the Moon’s distance from the Sun: a wave that runs twice from new Moon to new Moon.', x0: 0, x1: 360, y0: -100, y1: 100, yt: [-90, -60, -30, 0, 30, 60, 90], xt: [[0, 'new'], [90, 'first quarter'], [180, 'full'], [270, 'last quarter'], [360, 'new']], xl: 'the Moon’s distance from the Sun'});
      dots(f, Y.days.map(function (d) { return [d[1], d[2], d[0]]; }), 'pt', 2.6, function (p) { return day(p[2]) + ' ' + year + '<br>the book’s Moon ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + Math.abs(p[1]).toFixed(0) + '′'; });
      curve(f, function (D) { var r = D * Math.PI / 180; return c.constant + c.sin2D * Math.sin(2 * r) + c.cos2D * Math.cos(2 * r); }, 0, 360, 'fitl');
      txt('the wave: ' + c.twice_a_month.toFixed(1) + '′ each way', {x: f.x(352), y: f.y(-92), 'text-anchor': 'end', class: 'lab'}, f.svg);
    },
    sun: function (panel) {
      var f = frame(panel, {title: 'The book’s Sun less the sky’s', aria: 'The error of the almanac’s Sun through 1498 and 1493: the same yearly wave in both years, from 25 minutes of arc ahead in February to 6 behind in August.', x0: 1, x1: 365, y0: -10, y1: 30, yt: [-10, 0, 10, 20, 30], xt: [[15, 'Jan'], [74, 'Mar'], [135, 'May'], [196, 'Jul'], [258, 'Sep'], [319, 'Nov']], right: 44});
      ['1493', '1498'].forEach(function (year, k) {
        var pts = FIG[year].days.map(function (d) { return [doy(d[0]), d[3], d[0]]; }), d = ''; pts.forEach(function (p, i) { d += (i ? 'L' : 'M') + f.x(p[0]).toFixed(1) + ' ' + f.y(p[1]).toFixed(1); });
        el('path', {d: d, class: 'ln s' + (k + 1), fill: 'none'}, f.svg); var last = pts[pts.length - 1]; txt(year, {x: f.x(last[0]) + 5, y: f.y(last[1]) + (k ? -4 : 12), class: 'lab'}, f.svg);
        dots(f, pts, 'ptx', 0.1, function (p) { return day(p[2]) + ' ' + year + '<br>the book’s Sun ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + Math.abs(p[1]).toFixed(0) + '′'; });
      });
    },
    planet: function (panel, name) {
      var P = FIG['1498'].planets[name], lim = {saturn: [0, 150, [0, 50, 100, 150]], jupiter: [-60, 30, [-60, -30, 0, 30]], mars: [-60, 90, [-60, -30, 0, 30, 60, 90]], venus: [-30, 60, [-30, 0, 30, 60]], mercury: [-400, 900, [-300, 0, 300, 600, 900]]}[name];
      var f = frame(panel, {h: 170, title: name.charAt(0).toUpperCase() + name.slice(1) + ', 1498', aria: 'The error of the almanac’s ' + name + ' at every fifth day of 1498.', x0: 1, x1: 365, y0: lim[0], y1: lim[1], yt: lim[2], xt: [[15, 'Jan'], [74, 'Mar'], [135, 'May'], [196, 'Jul'], [258, 'Sep'], [319, 'Nov']]});
      var pts = P.map(function (r) { return [doy(r[0]), r[1], r[0]]; }), d = ''; pts.forEach(function (p, i) { d += (i ? 'L' : 'M') + f.x(p[0]).toFixed(1) + ' ' + f.y(p[1]).toFixed(1); }); el('path', {d: d, class: 'ln s1', fill: 'none'}, f.svg);
      dots(f, pts, 'pt', 2.6, function (p) { var a = Math.abs(p[1]); return day(p[2]) + ' 1498<br>the book’s ' + name.charAt(0).toUpperCase() + name.slice(1) + ' ' + (p[1] < 0 ? 'behind' : 'ahead') + ' by ' + (a >= 90 ? (a / 60).toFixed(1) + '°' : a.toFixed(0) + '′'); });
    },
    aspects: function (panel, year) {
      var A = FIG.aspects[year], f = frame(panel, {h: 210, title: year + ': ' + A.kind, aria: 'The aspect hours of ' + year + ': how many minutes the daily table puts each after its printed hour, against the hours from the nearer noon.', x0: -12, x1: 12, y0: -120, y1: 120, yt: [-120, -60, 0, 60, 120], xt: [[-12, '12 h before'], [-6, '6'], [0, 'noon'], [6, '6'], [12, '12 h after']], xl: 'hours from the nearer noon'});
      curve(f, function (h) { return A.level + 4.5 * h; }, -12, 12, 'refl'); curve(f, function (h) { return A.level + A.slope * h; }, -12, 12, 'fitl');
      dots(f, A.rows.filter(function (r) { return Math.abs(r[1]) <= 120 && Math.abs(r[0]) <= 12; }).map(function (r) { return [r[0], r[1], r[2], r[3]]; }), 'pt', 2.8, function (p) { return day(p[2]) + ' ' + year + ', printed hour ' + p[3] + '<br>the daily table puts it ' + Math.abs(p[1]).toFixed(0) + ' min ' + (p[1] < 0 ? 'earlier' : 'later'); });
    }
    ,share: function (panel) {
      var S = FIG.share, rows = S.length, Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), rh = 30, Tp = 30, Bt = 40, L = 64, Rt = 16, Ht = Tp + rows * rh + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': 'For each year read, how many parts in 100 of the Sun’s motion are missing from the printed aspect hours, with its range; 1493 lowest, 1498 highest, the other four near a half.'}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (v) { return L + (v + 55) / 190 * (Wd - L - Rt); };
      txt('Parts in 100 of the Sun’s motion that are missing', {x: 0, y: 14, class: 'ttl'}, svg);
      [0, 50, 100].forEach(function (g) { el('line', {x1: x(g), x2: x(g), y1: Tp - 4, y2: Tp + rows * rh, class: g === 50 ? 'gridl' : 'axis'}, svg); txt(String(g), {x: x(g), y: Tp + rows * rh + 15, 'text-anchor': 'middle', class: 'tick'}, svg); });
      txt('the Sun carried along', {x: x(0), y: Ht - 6, 'text-anchor': 'middle', class: 'lab'}, svg); txt('the Sun left standing', {x: x(100), y: Ht - 6, 'text-anchor': 'middle', class: 'lab'}, svg);
      S.forEach(function (r, i) {
        var cy = Tp + i * rh + rh / 2; txt(r.label, {x: L - 10, y: cy + 4, 'text-anchor': 'end', class: r.all ? 'ttl' : 'tick'}, svg);
        el('line', {x1: x(r.from), x2: x(r.to), y1: cy, y2: cy, class: 'wh'}, svg); el('circle', {cx: x(r.share), cy: cy, r: r.all ? 6 : 5, class: 'big'}, svg);
        var hit = el('rect', {x: L, y: cy - rh / 2, width: Wd - L - Rt, height: rh, fill: 'transparent'}, svg);
        function show() { tip.innerHTML = r.label + ': ' + r.share.toFixed(0) + ' in 100 (' + r.from.toFixed(0) + ' to ' + r.to.toFixed(0) + ')<br>' + r.n + ' aspect hours'; tip.style.visibility = 'visible'; var w = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - w, x(r.share) - w / 2)) + 'px'; tip.style.top = (cy + 14) + 'px'; }
        function hide() { tip.style.visibility = 'hidden'; }
        hit.addEventListener('mouseenter', show); hit.addEventListener('mouseleave', hide); hit.addEventListener('touchstart', show, {passive: true});
      });
    }
  };
  function all() { Array.prototype.forEach.call(document.querySelectorAll('.panel[data-fig]'), function (p) { var a = p.getAttribute('data-fig').split(':'); DRAW[a[0]](p, a[1]); }); }
  all(); var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(all, 150); });
})();
