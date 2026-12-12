// page-script.js : the page's working parts.  The curves and stations come from data.js (DATA), the reckoning from core.js (HotCore).
(function () {
  var C = window.HotCore, D = window.DATA, NS = 'http://www.w3.org/2000/svg';
  var st = { curve: null, how: 'r31', view: 'year', probe: null, dot: null };
  var WAYNAME = { w2: 'a curve of two waves', w3: 'a curve of three waves', r31: 'a month’s running mean (31 days)', r5: 'a running mean of 5 days' };
  var GROUPNAME = { i: 'a small island', s: 'a summit', l: 'inland and low', n: 'north of 53 degrees', h: 'inland, 300 m or higher' };
  function $(id) { return document.getElementById(id); }
  function el(name, attrs, text) { var e = document.createElementNS(NS, name), k; for (k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  function byKey(key) { for (var i = 0; i < D.curves.length; i++) if (D.curves[i].key === key) return D.curves[i]; return null; }
  function deg(h) { return (h / 100).toFixed(1); }
  // whole days between a solstice and the day the page names (the date is rounded first, so that the two always fit)
  function days(lagv, start) { var n = C.roundHalfEven(start + lagv) - start; return n + (n === 1 ? ' day' : ' days'); }

  // ---- the chart of one year
  var X0 = 34, X1 = 384, Y0 = 12, Y1 = 196, HVIEW = 232;
  function span() {          // the days the view shows, as [first day, how many]; the winter view runs over the year's end
    if (st.view === 'summer') return [151, 122];          // 1 June to 30 September
    if (st.view === 'winter') return [304, 135];          // 1 November to 15 March
    return [0, 365];
  }
  function xOf(day) { var s = span(), d = (((day - s[0]) % 365) + 365) % 365; return X0 + (X1 - X0) * d / (s[1] - 1); }
  function inView(day) { var s = span(), d = (((day - s[0]) % 365) + 365) % 365; return d <= s[1] - 1; }
  function draw() {
    var svg = $('chart'), cv = st.curve, raw = cv.curve, sm = C.smooth(raw, st.how), s = span(), i, d, lo = Infinity, hi = -Infinity, y;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    for (i = 0; i < s[1]; i++) { d = (s[0] + i) % 365; lo = Math.min(lo, raw[d], sm[d]); hi = Math.max(hi, raw[d], sm[d]); }
    var step = (hi - lo) > 1500 ? 500 : (hi - lo) > 600 ? 200 : 100; lo = Math.floor(lo / step) * step; hi = Math.ceil(hi / step) * step;
    function yOf(v) { return Y1 - (Y1 - Y0) * (v - lo) / (hi - lo); }
    st.yOf = yOf; st.sm = sm;
    for (y = lo; y <= hi; y += step) { svg.appendChild(el('line', { x1: X0, x2: X1, y1: yOf(y), y2: yOf(y), 'class': 'grid' })); svg.appendChild(el('text', { x: X0 - 3, y: yOf(y) + 3.5, 'text-anchor': 'end' }, String(y / 100) + '°C')); }
    var m, acc = 0, lab = st.view === 'year' ? ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'] : ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    // (a month that the view cuts keeps its name inside the chart)
    for (m = 0; m < 12; m++) { if (inView(acc)) { svg.appendChild(el('line', { x1: xOf(acc), x2: xOf(acc), y1: Y1, y2: Y1 + 4, 'class': 'tick' })); if (inView(acc + 14)) svg.appendChild(el('text', { x: Math.min(xOf(acc + 14), X1 - 9), y: Y1 + 14, 'text-anchor': 'middle' }, lab[m])); } acc += C.LEN[m]; }
    // the top (or, in the winter view, the bottom): the days within half a degree of the extreme of the smoothed curve
    var winter = st.view === 'winter', ext = winter ? C.coldest(raw, st.how) : C.warmest(raw, st.how), start = winter ? C.DEC21 : C.JUN21, extDay = start + ext;
    var t = C.top(raw, st.how, 50, winter ? -1 : 1), a = start + t[1], b = start + t[2];
    st.ext = ext; st.band = t;
    if (inView(a) && inView(b)) svg.appendChild(el('rect', { x: xOf(a), y: Y0, width: Math.max(1, xOf(b) - xOf(a)), height: Y1 - Y0, 'class': 'band' }));
    var pr = '', ps = '';
    for (i = 0; i < s[1]; i++) { d = (s[0] + i) % 365; pr += (i ? 'L' : 'M') + xOf(d).toFixed(1) + ' ' + yOf(raw[d]).toFixed(1); ps += (i ? 'L' : 'M') + xOf(d).toFixed(1) + ' ' + yOf(sm[d]).toFixed(1); }
    svg.appendChild(el('path', { d: pr, 'class': 'raw' })); svg.appendChild(el('path', { d: ps, 'class': 'smooth' }));
    if (inView(start)) { svg.appendChild(el('line', { x1: xOf(start), x2: xOf(start), y1: Y0, y2: Y1, 'class': 'sun' })); var leftOk = xOf(start) > X0 + 62; svg.appendChild(el('text', { x: xOf(start) + (leftOk ? -4 : 4), y: Y0 + 9, 'text-anchor': leftOk ? 'end' : 'start', 'class': 'sunlab' }, winter ? 'shortest day' : 'longest day')); }
    if (inView(extDay)) { svg.appendChild(el('line', { x1: xOf(extDay), x2: xOf(extDay), y1: Y0, y2: Y1, 'class': 'ext', id: 'extline' })); var right = xOf(extDay) < X1 - 60; svg.appendChild(el('text', { x: xOf(extDay) + (right ? 5 : -5), y: winter ? Y0 + 21 : Y1 - 6, 'text-anchor': right ? 'start' : 'end', 'class': 'extlab', id: 'extlab' }, C.dateOf(extDay))); }          // the date stands where the curve is not: low for a top, high for a bottom
    // with another smoothing chosen, the day a month's running mean names stays on the chart as a faint mark, so that the gap shows at one look
    if (st.how !== 'r31') { var e31 = start + (winter ? C.coldest(raw, 'r31') : C.warmest(raw, 'r31')); if (inView(e31)) { var rr = xOf(e31) < X1 - 130; svg.appendChild(el('line', { x1: xOf(e31), x2: xOf(e31), y1: Y0, y2: Y1, 'class': 'ref', id: 'refline' })); var rl = el('text', { x: xOf(e31) + (rr ? 4 : -4), y: winter ? Y0 + 33 : Y1 - 19, 'text-anchor': rr ? 'start' : 'end', 'class': 'reflab', id: 'reflab' }, 'month’s mean: ' + C.dateOf(e31)); svg.appendChild(rl);
      // a name never stands on a line: the label takes the first place whose box is clear of both curves, of the upright lines and of the other labels
      var ys = winter ? [Y0 + 33, Y0 + 45, Y1 - 19, Y1 - 32, (Y0 + Y1) / 2 + 20, (Y0 + Y1) / 2 - 20, Y0 - 2] : [Y1 - 19, Y1 - 32, Y0 + 21, Y0 + 33, (Y0 + Y1) / 2 + 20, (Y0 + Y1) / 2 - 20, Y0 - 2], sides = rr ? [1, -1] : [-1, 1], offs = [4, 10, 18], found = false, ci, cj, ck;
      var clearBox = function (b) {
        if (b.x < X0 + 1 || b.x + b.width > X1 - 1) return false;
        var k, d0, d1, xa, xb, j, arr, ya, yb, q, o = svg.querySelectorAll('text.extlab, text.sunlab'), up = svg.querySelectorAll('line.ext, line.sun');
        for (k = 0; k + 1 < s[1]; k++) { d0 = (s[0] + k) % 365; d1 = (s[0] + k + 1) % 365; xa = xOf(d0); xb = xOf(d1); if (xb < b.x - 1 || xa > b.x + b.width + 1) continue;
          for (j = 0; j < 2; j++) { arr = j ? sm : raw; ya = yOf(arr[d0]); yb = yOf(arr[d1]); if (Math.max(ya, yb) > b.y - 1 && Math.min(ya, yb) < b.y + b.height + 1) return false; } }
        // (the last place is above the frame, where no upright line reaches)
        if (b.y + b.height > Y0 + 0.5) for (k = 0; k < up.length; k++) { q = +up[k].getAttribute('x1'); if (q > b.x - 1 && q < b.x + b.width + 1) return false; }
        for (k = 0; k < o.length; k++) { q = o[k].getBBox(); if (q.x < b.x + b.width + 2 && q.x + q.width > b.x - 2 && q.y < b.y + b.height + 1 && q.y + q.height > b.y - 1) return false; }
        return true;
      };
      // (a little further from its own line where the day's line stands close beside it)
      for (ci = 0; ci < ys.length && !found; ci++) for (cj = 0; cj < 2 && !found; cj++) for (ck = 0; ck < offs.length && !found; ck++) { rl.setAttribute('x', xOf(e31) + offs[ck] * sides[cj]); rl.setAttribute('text-anchor', sides[cj] > 0 ? 'start' : 'end'); rl.setAttribute('y', ys[ci]); found = clearBox(rl.getBBox()); }
      if (!found) { rl.setAttribute('x', xOf(e31) + 4 * sides[0]); rl.setAttribute('text-anchor', sides[0] > 0 ? 'start' : 'end'); rl.setAttribute('y', ys[0]); }
    } }
    svg.appendChild(el('line', { x1: 0, x2: 0, y1: Y0, y2: Y1, 'class': 'cross', id: 'cross', visibility: 'hidden' }));
    svg.appendChild(el('rect', { x: X0, y: Y0, width: X1 - X0, height: Y1 - Y0, 'class': 'hit', id: 'hit' }));
    say();
  }
  function who() { return st.curve.mean ? st.curve.name + ' (their mean curve)' : st.curve.name; }
  function say() {
    var winter = st.view === 'winter', ext = st.ext, start = winter ? C.DEC21 : C.JUN21, t = st.band;
    $('say').textContent = who() + ', smoothed by ' + WAYNAME[st.how] + ': the ' + (winter ? 'coldest' : 'warmest') + ' day is ' + C.dateOf(start + ext) + ', ' + days(ext, start) + ' after the ' + (winter ? 'shortest' : 'longest') +
      ' day. The smoothed curve stays within half a degree of its ' + (winter ? 'lowest' : 'highest') + ' for ' + t[0] + (t[0] === 1 ? ' day, ' : ' days, from ') + C.dateOf(start + t[1]) + (t[0] === 1 ? '' : ' to ' + C.dateOf(start + t[2])) + ' (the shaded band).';
  }
  function probe(clientX) {
    var svg = $('chart'), r = svg.getBoundingClientRect(), x = (clientX - r.left) * 390 / r.width, s = span(), i = Math.round((x - X0) / (X1 - X0) * (s[1] - 1));
    i = Math.max(0, Math.min(s[1] - 1, i)); var d = (s[0] + i) % 365, c = $('cross');
    c.setAttribute('x1', xOf(d)); c.setAttribute('x2', xOf(d)); c.setAttribute('visibility', 'visible'); st.probe = d;
    $('probe').textContent = C.dateOf(d) + ': ' + deg(st.curve.curve[d]) + ' degrees on that day, averaged over 1991 to 2020; the smoothed curve has ' + deg(st.sm[d]) + '.';
  }
  function pick(key) {
    st.curve = byKey(key); var bs = $('places').querySelectorAll('button'), i; for (i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', bs[i].getAttribute('data-key') === key ? 'true' : 'false');
    $('more').value = key; $('probe').textContent = 'Tap or move over the chart to read a day.'; draw();
  }
  function press(groupId, attr, value) { var bs = $(groupId).querySelectorAll('button'), i; for (i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', bs[i].getAttribute(attr) === value ? 'true' : 'false'); }

  // ---- the row of dots: every station by its warmest day (the fixed measure)
  var ROWS = [['i', 'Small islands'], ['n', 'Other stations north of 53° N'], ['l', 'Inland, under 300 m'], ['h', 'Inland, 300 m or higher'], ['s', 'Summits (over 1,100 m)']];
  var DX0 = 8, DX1 = 382, LAG0 = 25, LAG1 = 47, DTOP = 4, STEP = 5, BIN = 6;
  function dx(l) { return DX0 + (DX1 - DX0) * (l - LAG0) / (LAG1 - LAG0); }
  function drawDots() {
    var svg = $('dots'), r, i, s, bin, k, pts = [], y = DTOP, rows = [];
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    for (r = 0; r < ROWS.length; r++) {          // first how high each row's tallest pile of dots is, then the rows one under the other
      var placed = {}, mine = [], tall = 1;
      for (i = 0; i < D.stations.length; i++) { s = D.stations[i]; if (s[4] !== ROWS[r][0]) continue; bin = Math.round(dx(s[5]) / BIN); k = placed[bin] || 0; placed[bin] = k + 1; tall = Math.max(tall, k + 1); mine.push([bin * BIN, k, i]); }
      var h = 18 + tall * STEP + 6, base = y + h - 6; rows.push([y, base]);
      svg.appendChild(el('text', { x: DX0, y: y + 12, 'class': 'rowlab' }, ROWS[r][1] + ': ' + mine.length));
      svg.appendChild(el('line', { x1: DX0, x2: DX1, y1: base + 3.5, y2: base + 3.5, 'class': 'grid' }));
      for (i = 0; i < mine.length; i++) pts.push([mine[i][0], base - 1 - mine[i][1] * STEP, mine[i][2]]);
      y += h;
    }
    for (i = 0; i < pts.length; i++) svg.appendChild(el('circle', { cx: pts[i][0], cy: pts[i][1], r: 2.3, 'class': 'dot', 'data-i': pts[i][2] }));
    // two stations are named on the row, each above its own dot, where no other dot stands
    for (i = 0; i < pts.length; i++) { s = D.stations[pts[i][2]]; if (s[0] === 'Helgoland' || s[0] === 'Zugspitze') svg.appendChild(el('text', { x: pts[i][0] > 330 ? pts[i][0] + 6 : pts[i][0], y: pts[i][1] - 9, 'text-anchor': pts[i][0] > 330 ? 'end' : 'middle', 'class': 'dotlab' }, s[0])); }
    var ay = y + 8, l;
    for (l = 26; l <= 46; l += 5) { svg.appendChild(el('line', { x1: dx(l), x2: dx(l), y1: ay - 6, y2: ay - 2, 'class': 'tick' })); svg.appendChild(el('text', { x: dx(l), y: ay + 8, 'text-anchor': 'middle' }, C.dateOf(C.JUN21 + l))); }
    svg.appendChild(el('text', { x: DX0, y: ay + 22 }, 'where the hump of the year tops, by a curve of two waves'));
    svg.setAttribute('viewBox', '0 0 390 ' + (ay + 28));
    svg.appendChild(el('circle', { cx: -20, cy: -20, r: 5.5, 'class': 'ring', id: 'ring' })); st.pts = pts;
    svg.appendChild(el('rect', { x: 0, y: 0, width: 390, height: ay + 28, 'class': 'hit', id: 'dothit' }));
  }
  function nearest(clientX, clientY) {
    var svg = $('dots'), r = svg.getBoundingClientRect(), x = (clientX - r.left) * 390 / r.width, y = (clientY - r.top) * 390 / r.width, best = -1, bd = 1e9, i, d;
    for (i = 0; i < st.pts.length; i++) { d = (st.pts[i][0] - x) * (st.pts[i][0] - x) + (st.pts[i][1] - y) * (st.pts[i][1] - y); if (d < bd) { bd = d; best = i; } }
    return bd <= 18 * 18 ? best : -1;
  }
  function selectDot(pi) {
    var p = st.pts[pi], s = D.stations[p[2]], ring = $('ring'); ring.setAttribute('cx', p[0]); ring.setAttribute('cy', p[1]); st.dot = p[2];
    var has = s[8] === 1, key = null, i; if (has) for (i = 0; i < D.curves.length; i++) if (D.curves[i].name === s[0]) key = D.curves[i].key;
    $('dotsay').textContent = s[0] + ' (' + s[1].toLocaleString('en-US') + ' m, ' + GROUPNAME[s[4]] + '): by a curve of two waves its year tops on ' + C.dateOf(C.JUN21 + s[5]) + ', ' + days(s[5], C.JUN21) + ' after the longest day, and is lowest on ' + C.dateOf(C.DEC21 + s[6]) + ', ' + days(s[6], C.DEC21) + ' after the shortest.' + (key ? ' Its year is now drawn in the chart above, where another smoothing may name another day.' : '');
    if (key) pick(key);
  }
  function selectByName(name) { for (var i = 0; i < st.pts.length; i++) if (D.stations[st.pts[i][2]][0] === name) { selectDot(i); return true; } return false; }

  // ---- wiring
  function init() {
    var more = $('more'), groups = [['The means', function (c) { return c.mean; }], ['Islands and coasts', function (c) { return !c.mean && (c.group === 'i' || c.group === 'n'); }], ['Summits and mountains', function (c) { return !c.mean && (c.group === 's' || (c.group === 'h' && c.height >= 800)); }], ['Inland', function (c) { return !c.mean && (c.group === 'l' || (c.group === 'h' && c.height < 800)); }]], g, i, og, o;
    for (g = 0; g < groups.length; g++) { og = document.createElement('optgroup'); og.label = groups[g][0]; for (i = 0; i < D.curves.length; i++) if (groups[g][1](D.curves[i])) { o = document.createElement('option'); o.value = D.curves[i].key; o.textContent = D.curves[i].name + (D.curves[i].mean ? '' : ' (' + D.curves[i].height.toLocaleString('en-US') + ' m)'); og.appendChild(o); } more.appendChild(og); }
    more.addEventListener('change', function () { pick(more.value); });
    $('places').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) pick(b.getAttribute('data-key')); });
    $('ways').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; st.how = b.getAttribute('data-how'); press('ways', 'data-how', st.how); draw(); });
    $('views').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; st.view = b.getAttribute('data-view'); press('views', 'data-view', st.view); draw(); });
    var chart = $('chart');
    // a mouse reads a day as it moves; a finger reads it with a tap (a click), so that a thumb that scrolls past changes nothing
    chart.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse' && e.target.id === 'hit') probe(e.clientX); });
    chart.addEventListener('click', function (e) { if (e.target.id === 'hit') probe(e.clientX); });
    $('dots').addEventListener('click', function (e) { var k = nearest(e.clientX, e.clientY); if (k >= 0) selectDot(k); });
    drawDots(); pick('all');
  }
  window.HotPage = { st: st, pick: pick, selectByName: selectByName, draw: draw };
  init();
})();
