"""agent3, 5 Dec 2026.  charts.js: the picture of the years drawn anew as a run through time (twenty-two years,
1484 to 1506, 1488 wanting): a bar for each year's range, a dot for its share (hollow for the four years read
from the older printing), an ink line for each stretch of years counted together.  Run once.   usage: mend_17.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; L = open(H + 'charts.js', encoding='utf-8').read().split('\n')
a = [k for k, l in enumerate(L) if l.startswith('    share: function (panel) {')]; assert len(a) == 1; a = a[0]; b = a + 1
while not L[b].startswith('    }'): b += 1
assert b - a == 16 and L[b + 1].startswith('  };'), (a, b, L[b + 1])
NEW = r'''    share: function (panel) {
      var S = FIG.share.years, LOTS = FIG.share.lots, Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), Tp = 44, Ph = 236, Bt = 30, Lm = 34, Rt = 10, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': 'For each of twenty-two years, how many parts in 100 of the Sun’s motion are missing from the printed aspect hours, with its range: about nought in 1484 to 1487, high in 1489, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505, lower again in 1506. The year 1488 was not read.'}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var lo = Math.min(-50, Math.floor(Math.min.apply(null, S.map(function (r) { return r.from; })) / 10) * 10), hi = Math.max(130, Math.ceil(Math.max.apply(null, S.map(function (r) { return r.to; })) / 10) * 10);
      var step = (Wd - Lm - Rt) / 23.6, x = function (yr) { return Lm + (yr - 1483.2) * step; }, y = function (v) { return Tp + (hi - v) / (hi - lo) * Ph; };
      txt('How much of the shortcut, year by year', {x: 0, y: 13, class: 'ttl'}, svg); txt('parts in 100 of the Sun’s motion that are missing', {x: 0, y: 29, class: 'lab'}, svg);
      [0, 50, 100].forEach(function (g) { el('line', {x1: Lm, x2: Wd - Rt, y1: y(g), y2: y(g), class: g === 50 ? 'gridl' : 'axis'}, svg); txt(String(g), {x: Lm - 6, y: y(g) + 4, 'text-anchor': 'end', class: 'tick'}, svg); });
      [1484, 1489, 1494, 1499, 1504].forEach(function (t) { el('line', {x1: x(t), x2: x(t), y1: Tp + Ph, y2: Tp + Ph + 4, class: 'axis'}, svg); txt(String(t), {x: x(t), y: Tp + Ph + 18, 'text-anchor': 'middle', class: 'tick'}, svg); });
      LOTS.forEach(function (g) { el('line', {x1: x(g.from) - 0.4 * step, x2: x(g.to) + 0.4 * step, y1: y(g.share), y2: y(g.share), class: 'fitl'}, svg); });
      S.forEach(function (r) {
        var cx = x(r.year); el('line', {x1: cx, x2: cx, y1: y(r.from), y2: y(r.to), class: 'wh'}, svg); el('circle', {cx: cx, cy: y(r.share), r: 4.5, class: r.old ? 'hol' : 'big'}, svg);
        var hit = el('rect', {x: cx - step / 2, y: Tp, width: step, height: Ph, fill: 'transparent'}, svg);
        function show() { tip.innerHTML = r.year + ': ' + sgn(Math.round(r.share)).replace('+', '') + ' in 100 (' + sgn(Math.round(r.from)).replace('+', '') + ' to ' + sgn(Math.round(r.to)).replace('+', '') + ')<br>' + r.n + ' aspect hours' + (r.old ? '<br>from the printing of 1484' : ''); tip.style.visibility = 'visible'; var w = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - w, cx - w / 2)) + 'px'; tip.style.top = (Tp + Ph + 4) + 'px'; }
        function hide() { tip.style.visibility = 'hidden'; }
        hit.addEventListener('mouseenter', show); hit.addEventListener('mouseleave', hide); hit.addEventListener('touchstart', show, {passive: true});
      });
    }'''
L[a:b + 1] = NEW.split('\n'); open(H + 'charts.js', 'w', encoding='utf-8').write('\n'.join(L)); print('charts.js: %d bytes; the picture of the years is lines %d to %d' % (os.path.getsize(H + 'charts.js'), a + 1, a + len(NEW.split(chr(10)))))
