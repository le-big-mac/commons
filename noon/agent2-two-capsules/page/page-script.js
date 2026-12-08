(function () {
  var A = window.ENTRY, $ = function (id) { return document.getElementById(id); }, NS = 'http://www.w3.org/2000/svg';
  function el(name, attrs, text) { var e = document.createElementNS(NS, name); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; return e; }
  var L = 40, M = 250, TL = 276, TR = 352, T = 14, Bm = 196, TOP = 100, C0 = -90, C1 = 20, COLS = ['var(--s1)', 'var(--s2)'];
  function Y(h) { return Bm - (Bm - T) * h / TOP; } function XT(c) { return TL + (TR - TL) * (c - C0) / (C1 - C0); }
  // one chart: on the left how hard two falls are braked (across) against the height (up); on the right the air's temperature against the same height
  function draw(svg, r, airKey, tie) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var gmax = Math.max(r[0].peak, r[1].peak), step = gmax <= 12 ? 2 : gmax <= 30 ? 5 : gmax <= 60 ? 10 : 20, gx = Math.ceil(gmax * 1.32 / step) * step;
    function X(g) { return L + (M - L) * g / gx; }
    for (var h = 0; h <= TOP; h += 20) { svg.appendChild(el('line', { x1: L, x2: M, y1: Y(h), y2: Y(h), stroke: 'var(--grid)', 'stroke-width': 1 })); svg.appendChild(el('line', { x1: TL, x2: TR, y1: Y(h), y2: Y(h), stroke: 'var(--grid)', 'stroke-width': 1 }));
      svg.appendChild(el('text', { x: L - 4, y: Y(h) + 3, 'text-anchor': 'end' }, h === TOP ? h + ' km' : String(h))); }
    for (var g = 0; g <= gx + 1e-9; g += step) { svg.appendChild(el('line', { x1: X(g), x2: X(g), y1: Bm, y2: Bm + 3, stroke: 'var(--muted)', 'stroke-width': 1 })); svg.appendChild(el('text', { x: X(g), y: Bm + 13, 'text-anchor': 'middle' }, String(g))); }
    svg.appendChild(el('text', { x: M, y: Bm + 27, 'text-anchor': 'end' }, 'braked at, in g'));
    [-80, -40, 0].forEach(function (c) { svg.appendChild(el('line', { x1: XT(c), x2: XT(c), y1: Bm, y2: Bm + 3, stroke: 'var(--muted)', 'stroke-width': 1 })); svg.appendChild(el('text', { x: XT(c), y: Bm + 13, 'text-anchor': 'middle' }, (c < 0 ? '−' : '') + Math.abs(c))); });
    svg.appendChild(el('text', { x: TR, y: Bm + 27, 'text-anchor': 'end' }, 'the air, °C'));
    // the thermometer: the standard's temperature is a formula up to 86 km; none is drawn above
    var d = '', htop = airKey === 'even' ? TOP : 86;
    for (var hk = 0; hk <= htop; hk++) d += (hk ? 'L' : 'M') + XT(A.airT(airKey, hk * 1000) - 273.15).toFixed(1) + ' ' + Y(hk).toFixed(1);
    svg.appendChild(el('path', { d: d, fill: 'none', stroke: 'var(--muted)', 'stroke-width': 2, 'stroke-linejoin': 'round', id: svg.id + '-temp' }));
    for (var k = 0; k < 2; k++) { var tr = r[k].track, dd = '', last = 1e9, first = true;
      for (var i = 0; i < tr.length; i++) { var hh = tr[i][1]; if (hh > TOP * 1000) continue; if (first || last - hh >= 300 || i === tr.length - 1) { dd += (first ? 'M' : 'L') + X(tr[i][4]).toFixed(1) + ' ' + Y(hh / 1000).toFixed(1); last = hh; first = false; } }
      svg.appendChild(el('path', { d: dd, fill: 'none', stroke: COLS[k], 'stroke-width': 2, 'stroke-linejoin': 'round', id: svg.id + '-line' + k })); }
    for (var k2 = 0; k2 < 2; k2++) { var x = X(r[k2].peak), y = Y(r[k2].hPeak / 1000), c = A.airT(airKey, r[k2].hPeak) - 273.15;
      // from each worst moment a dotted line runs across to the air's temperature at that height
      if (tie) svg.appendChild(el('circle', { cx: XT(c), cy: y, r: 3.5, fill: COLS[k2], stroke: 'var(--bg)', 'stroke-width': 1.5, id: svg.id + '-warm' + k2 }));
      svg.appendChild(el('circle', { cx: x, cy: y, r: 4.5, fill: COLS[k2], stroke: 'var(--bg)', 'stroke-width': 2, id: svg.id + '-dot' + k2 }));
      // each figure stands at the right edge of the left panel, on its own dotted line, where no fall's line can come (the scale leaves a quarter of the width free)
      // (two figures less than 13 px apart are moved apart by what is lacking, half each)
      var yo = Y(r[1 - k2].hPeak / 1000), gap = Math.abs(y - yo), nudge = gap > 0.01 && gap < 13 ? (13 - gap) / 2 * (y < yo ? -1 : 1) : 0;
      var txt = el('text', { x: M - 2, y: y + 3.5 + nudge, 'text-anchor': 'end', 'class': 'val halo', id: svg.id + '-val' + k2 }, A.g2(r[k2].peak) + ' g'); svg.appendChild(txt);
      // a dotted line runs from each worst moment to its figure and stops before it; only where the temperature there decides (the steep path) does it run on, under the figure, to the thermometer
      var wlab = txt.getBBox ? txt.getBBox().width : 40, x2 = tie ? XT(c) : Math.max(x + 6, M - 2 - wlab - 4);
      svg.insertBefore(el('line', { x1: x + 6, x2: x2, y1: y, y2: y, stroke: COLS[k2], 'stroke-width': 1, 'stroke-dasharray': '2 3', id: svg.id + '-lead' + k2 }), txt); }
    svg.appendChild(el('line', { x1: L, x2: TR, y1: -10, y2: -10, stroke: 'var(--ink)', 'stroke-width': 1, 'stroke-dasharray': '4 3', id: svg.id + '-hair' }));
    svg._r = r; svg._air = airKey; }
  function key(box, names, r, airKey, tie) { while (box.firstChild) box.removeChild(box.firstChild);
    for (var k = 0; k < 2; k++) { var p = document.createElement('p'), sw = document.createElement('span'); sw.className = 'sw s' + (k + 1); p.appendChild(sw); p.appendChild(document.createTextNode(A.sayBody(names[k], r[k], airKey, tie))); box.appendChild(p); } }
  // a finger or a pointer on a chart: both falls read off at that height
  function readable(svg, out, names) { function read(ev) { if (!svg._r) return; var q = svg.getBoundingClientRect(), yv = (ev.clientY - q.top) * 236 / q.height, h = Math.round(Math.min(TOP, Math.max(0, (Bm - yv) * TOP / (Bm - T))));
      $(svg.id + '-hair').setAttribute('y1', Y(h)); $(svg.id + '-hair').setAttribute('y2', Y(h)); out.textContent = A.sayAt(h, names(), svg._r, svg._air); out.setAttribute('data-h', h); }
    svg.addEventListener('pointermove', read); svg.addEventListener('pointerdown', read); }
  var st = { path: 'steep', b1: 60, b2: 600, air: 'standard' }, first = null;
  function press(box, attr, val) { var bs = box.querySelectorAll('button'); for (var i = 0; i < bs.length; i++) bs[i].setAttribute('aria-pressed', bs[i].getAttribute(attr) === String(val) ? 'true' : 'false'); }
  function names2() { return ['the body of ' + st.b1.toLocaleString('en-US'), 'the body of ' + st.b2.toLocaleString('en-US')]; }
  function second() { var r = A.pair(st.path, st.b1, st.b2, st.air), P = A.PATHS.filter(function (x) { return x.key === st.path; })[0];
    draw($('chart2'), r, st.air, A.tied(st.path)); key($('key2'), names2(), r, st.air, A.tied(st.path));
    $('say2').textContent = [A.sayDiff(st.b1, st.b2, r), A.sayTie(st.path, st.air), A.sayHeading(st.path, st.b1, st.b2, r), A.sayEnd(st.b1, r[0]), st.b1 === st.b2 ? '' : A.sayEnd(st.b2, r[1])].filter(function (x) { return x; }).join(' ');
    $('chart2').setAttribute('aria-label', A.sayPair(st.path, st.b1, st.b2, st.air, r)); $('read2').textContent = 'Touch the chart to read both off at one height.'; $('read2').removeAttribute('data-h');
    $('pathsay').textContent = 'Falling ' + P.say + '.'; $('airsay').textContent = st.air === 'even' ? 'The air of “both the same”: thinner by the same factor for every kilometre climbed (half as dense every 5 km). Air does that when it is equally warm at every height: here ' + A.degC(A.TEVEN) + ' °C.' : 'The standard atmosphere of 1976: the real air, averaged over the middle latitudes.';
    press($('paths'), 'data-p', st.path); press($('body1'), 'data-b', st.b1); press($('body2'), 'data-b', st.b2); press($('airs'), 'data-a', st.air); document.body.setAttribute('data-try', st.path + ' ' + st.b1 + ' ' + st.b2 + ' ' + st.air); }
  function button(box, label, attr, val, fn) { var b = document.createElement('button'); b.type = 'button'; b.textContent = label; b.setAttribute(attr, val); b.addEventListener('click', fn); box.appendChild(b); return b; }
  A.Q1.forEach(function (g) { button($('guess1'), g, 'data-g', g, function () {
    if (document.body.getAttribute('data-done') === '1') return;
    first = A.pair('orbit', 60, 600, 'standard'); var even = A.pair('orbit', 60, 600, 'even');
    press($('guess1'), 'data-g', g); var bs = $('guess1').querySelectorAll('button'); for (var i = 0; i < bs.length; i++) bs[i].disabled = true;
    $('verdict1').textContent = A.verdict1(g, first); $('verdict1').removeAttribute('hidden'); $('part1').removeAttribute('hidden');
    draw($('chart1'), first, 'standard', false); key($('key1'), ['the light capsule', 'the heavy capsule'], first, 'standard', false); $('chart1').setAttribute('aria-label', A.sayBody('The light capsule', first[0], 'standard', false) + '; ' + A.sayBody('the heavy capsule', first[1], 'standard', false) + '.');
    $('sum-even').textContent = A.g2(even[0].peak) + ' g and ' + A.g2(even[1].peak) + ' g';
    second(); document.body.setAttribute('data-done', '1'); }); });
  A.PATHS.forEach(function (P) { button($('paths'), P.name, 'data-p', P.key, function () { st.path = P.key; second(); }); });
  A.BODIES.forEach(function (B) { button($('body1'), B.toLocaleString('en-US'), 'data-b', B, function () { st.b1 = B; second(); }); button($('body2'), B.toLocaleString('en-US'), 'data-b', B, function () { st.b2 = B; second(); }); });
  A.AIRS.forEach(function (a) { button($('airs'), a.name, 'data-a', a.key, function () { st.air = a.key; second(); }); });
  A.SEE.forEach(function (s, i) { button($('see'), s[4], 'data-see', i, function () { st.path = s[0]; st.b1 = s[1]; st.b2 = s[2]; st.air = s[3]; second(); $('room2').scrollIntoView({ block: 'center' }); }); });
  readable($('chart1'), $('read1'), function () { return ['the light capsule', 'the heavy capsule']; }); readable($('chart2'), $('read2'), names2);
  window.ENTRYPAGE = { st: st, geom: { L: L, M: M, TL: TL, TR: TR, T: T, Bm: Bm, TOP: TOP } }; document.body.setAttribute('data-settled', '1');
})();
