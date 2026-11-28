"""remake3.py -- the third stage of the Thünen page's remake: the second picture for a phone (reader28/visit-1.md).  It changes
page.src.html in place, from out28/page.src.stage2.html.txt to out28/page.src.stage3.html.txt.        python -I out28/remake3.py
What a visitor said of the second picture: "Can I read it? No. It is 336 by 113 px and all its lettering is about 4 px";
"With poor soil its two names print one over the other"; "A tap puts a small box in its corner ... I had tapped the middle,
about 25 miles; the box is for 0.0 miles."
  1. On a narrow screen the picture is drawn at the screen's own width, 250 high, with narrower margins, so that its lettering
     is 12 px as written.
  2. The two lines are named in the page's English ("the careful farming", "the cheap farming"), the higher one above its line
     and the lower one below, whichever is which.
  3. A tap or a click is answered for the place tapped, in a line under the picture: how far, what rye is worth there, what each
     way of farming would pay, and so which ring.  The box that follows a mouse stays for a mouse."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage2.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 2'
    s = rep(s, '      <ul class="legend" id="legend2"></ul>\n', '      <p class="say" id="chartsay" role="status" aria-live="polite"></p>\n      <ul class="legend" id="legend2"></ul>\n')
    s = rep(s, "<figcaption><b>Why the rings fall where they do.</b> Rent of the land under his two ways of growing grain, by miles of carting from the town, on the soil chosen above. The land goes to whichever pays more, and out of grain where neither pays.</figcaption>",
               "<figcaption><b>Why the rings fall where they do.</b> What the land would pay under his two ways of growing grain, by miles of carting from the town, on the soil chosen above. The land goes to whichever pays more, and out of grain where neither pays.</figcaption>")
    s = rep(s, "[[RAMP[3], 'Koppelwirtschaft, where it pays more (ring 4, and ring 3 inside it)'], [RAMP[4], 'three-field farming, where it pays more (ring 5)'], [MUTED, 'either, where the other pays more']]",
               "[[RAMP[3], 'the careful farming (seven fields), where it pays more: rings 3 and 4'], [RAMP[4], 'the cheap farming (three fields), where it pays more: ring 5'], [MUTED, 'either of them elsewhere']]")
    s = rep(s, "  #readout b { color: var(--text-primary); font-weight: 600; }", "  #readout b, #chartsay b { color: var(--text-primary); font-weight: 600; } #chartsay { margin: 8px 0 8px; min-height: 2.8em; font-variant-numeric: tabular-nums; }")
    i = s.index("  // ---- the chart: rent of the two systems by distance, the land's own use picked out ----"); j = s.index("  // ---- the same in tables ----", i)
    new = r"""  // ---- the chart: what the two systems would pay by distance, the land's own use picked out ----
  var svg = document.getElementById('chart'), NS = 'http://www.w3.org/2000/svg', CH = { l: 62, r: 150, t: 30, b: 58, w: 940, h: 316, xmax: 55 }, CNARROW = false, chartPicked = null;
  // where there is room the picture is 940 by 316, as it always was; on a narrow screen it is as wide as the screen and 250 high, with narrower margins
  function cfit() { var box = svg.parentNode, cs = getComputedStyle(box), avail = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight), narrow = avail < 700;
    if (narrow) { CH.w = Math.max(240, Math.round(avail)); CH.h = 250; CH.l = 44; CH.r = 12; CH.t = 26; CH.b = 52; } else { CH.w = 940; CH.h = 316; CH.l = 62; CH.r = 150; CH.t = 30; CH.b = 58; }
    CNARROW = narrow; svg.setAttribute('viewBox', '0 0 ' + CH.w + ' ' + CH.h); }
  function el(tag, attrs, text) { var n = document.createElementNS(NS, tag); for (var k in attrs) n.setAttribute(k, attrs[k]); if (text !== undefined) n.textContent = text; svg.appendChild(n); return n; }
  function chart() {
    cfit(); while (svg.firstChild) svg.removeChild(svg.firstChild);
    var a = state.a, y = state.y, rr = T.rings(a, y), top = Math.max(400, Math.ceil(T.rentKoppel(a, y) / 400) * 400), bot = -400;
    var X = function (d) { return CH.l + d / CH.xmax * (CH.w - CH.l - CH.r); }, Y = function (v) { return CH.t + (top - v) / (top - bot) * (CH.h - CH.t - CH.b); };
    for (var g = bot; g <= top; g += 400) { el('line', { x1: CH.l, x2: CH.w - CH.r, y1: Y(g) + 0.5, y2: Y(g) + 0.5, stroke: g === 0 ? '#383835' : '#2c2c2a', 'stroke-width': 1 }); el('text', { x: CH.l - 8, y: Y(g) + 4, 'text-anchor': 'end' }, (g < 0 ? '−' : '') + Math.abs(g).toLocaleString('en')); }
    el('text', { x: CH.l - 8, y: CH.t - 12, 'text-anchor': 'end' }, 'Taler');
    for (var d = 0; d <= CH.xmax; d += 10) el('text', { x: X(d), y: CH.h - CH.b + 34, 'text-anchor': 'middle' }, String(d));
    el('text', { x: X(CH.xmax), y: CH.h - 6, 'text-anchor': 'end' }, 'miles of carting from the town');
    // a line is drawn as far as it stays on the plot (no lower than the foot of the axis); returns where it ends
    function path(f, from, to, colour) { var s = '', dd, last = null; for (dd = from; dd <= to + 1e-9; dd += 0.25) { var v = f(T.price(dd, a), y); if (v < bot || v > top) break; s += (s ? 'L' : 'M') + X(dd).toFixed(1) + ' ' + Y(v).toFixed(1); last = [dd, v]; } if (s) el('path', { d: s, fill: 'none', stroke: colour, 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }); return last; }
    var end = Math.min(CH.xmax - 3, T.distance(0, a));
    var ek = path(T.rentKoppel, 0, end, MUTED), ed = path(T.rentDrei, 0, end, MUTED);
    if (rr[3] > rr[1]) path(T.rentKoppel, rr[1], rr[3], RAMP[3]); if (rr[4] > rr[3]) path(T.rentDrei, rr[3], rr[4], RAMP[4]);
    // A name on each line, clear of both lines.  The lines fall to the right, so the room above a point of a line is to its right, and the room below it to its left.
    // The line that is higher at the town end is named above its start.  The other is named above itself just past where the two cross, if they cross in
    // time for the name to fit; if not, below itself, the name ending at a point 26 miles out (or where the line leaves the plot).
    var meas = document.createElement('canvas').getContext('2d'); meas.font = '12px system-ui, -apple-system, "Segoe UI", sans-serif';
    var perMile = (CH.w - CH.l - CH.r) / CH.xmax, R = { k: T.rentKoppel, d: T.rentDrei }, NAME = { k: 'the careful farming', d: 'the cheap farming' }, val = function (w, dd) { return Math.max(bot, Math.min(top, R[w](T.price(dd, a), y))); };
    var up = val('k', 1.2) >= val('d', 1.2) ? 'k' : 'd', lo = up === 'k' ? 'd' : 'k', dc = T.distance(T.priceEqual(y), a), wl = meas.measureText(NAME[lo]).width / perMile, lastLo = lo === 'k' ? ek : ed;
    el('text', { x: X(1.2), y: Math.max(12, Y(val(up, 1.2)) - 8), class: 'lab nm' }, NAME[up]);
    if (dc > 3 && dc + 2.5 + wl <= CH.xmax && R[lo](T.price(dc + 2.5, a), y) > bot + 40) el('text', { x: X(dc + 2.5), y: Y(val(lo, dc + 2.5)) - 8, class: 'lab nm' }, NAME[lo]);
    else { var dl = Math.max(wl + 0.5, Math.min(26, lastLo ? lastLo[0] : 26)); el('text', { x: X(dl), y: Math.min(CH.h - CH.b - 2, Y(val(lo, dl)) + 16), 'text-anchor': 'end', class: 'lab nm' }, NAME[lo]); }
    // the rings as a thin bar under the plot, in the map's colours, a gap between them
    var x0 = 0; rr.forEach(function (r, k) { var a0 = X(Math.min(x0, CH.xmax)), a1 = X(Math.min(r, CH.xmax)); if (a1 - a0 > 3) el('rect', { x: a0 + 1, y: CH.h - CH.b + 6, width: a1 - a0 - 2, height: 8, rx: 4, fill: RAMP[k] }); x0 = r; });
    state.chartX = X; state.chartY = Y; state.chartEnd = end; state.chartTop = top; state.chartBot = bot;
    cross = el('line', { x1: 0, x2: 0, y1: CH.t, y2: CH.h - CH.b + 16, stroke: MUTED, 'stroke-width': 1, visibility: 'hidden' });
    tipbox = el('g', { visibility: 'hidden' });
    if (chartPicked !== null) chartSay(chartPicked); else document.getElementById('chartsay').textContent = (CNARROW ? 'Tap' : 'Click') + ' the picture, and this line gives the figures at that distance from the town.';
  }
  var cross, tipbox, chartD = null;
  function chartMiles(ev) { var r = svg.getBoundingClientRect(), xv = (ev.clientX - r.left) / r.width * CH.w; return Math.max(0, Math.min(CH.xmax, Math.round((xv - CH.l) / (CH.w - CH.l - CH.r) * CH.xmax * 2) / 2)); }
  function crossAt(d) { var X = state.chartX; cross.setAttribute('x1', X(d) + 0.5); cross.setAttribute('x2', X(d) + 0.5); cross.setAttribute('visibility', 'visible'); }
  // the box beside a mouse that only points
  function chartAt(dm) {
    var a = state.a, y = state.y, X = state.chartX, d = Math.max(0, Math.min(CH.xmax, Math.round(dm * 2) / 2)), b = T.price(d, a), ring = T.ring(d, y, a, y); chartD = d; crossAt(d);
    while (tipbox.firstChild) tipbox.removeChild(tipbox.firstChild); tipbox.setAttribute('visibility', 'visible');
    var rows = [[d.toFixed(1) + ' miles', (ring <= 6 ? 'ring ' + ring + ', ' + PLAIN[ring - 1] : 'wilderness')], [b > 0 ? b.toFixed(2) + ' Taler' : 'nothing', 'rye, the Scheffel'], [taler(T.rentKoppel(b, y)) + ' Taler', 'the careful farming'], [taler(T.rentDrei(b, y)) + ' Taler', 'the cheap farming']];
    var wbox = 290, bx = X(d) + 12; if (bx + wbox > CH.w - 4) bx = Math.max(4, X(d) - wbox - 12); var by = CH.t + 4;
    function add(tag, attrs, text) { var n = document.createElementNS(NS, tag); for (var k in attrs) n.setAttribute(k, attrs[k]); if (text !== undefined) n.textContent = text; tipbox.appendChild(n); return n; }
    add('rect', { x: bx, y: by, width: wbox, height: 20 * rows.length + 10, rx: 6, fill: '#0d0d0d', stroke: 'rgba(255,255,255,0.18)' });
    rows.forEach(function (r, k) { if (k >= 2) add('line', { x1: bx + 8, x2: bx + 20, y1: by + 16 + 20 * k, y2: by + 16 + 20 * k, stroke: k === 2 ? RAMP[3] : RAMP[4], 'stroke-width': 2 });
      var t1 = add('text', { x: bx + (k >= 2 ? 26 : 8), y: by + 20 + 20 * k }, r[0]); t1.setAttribute('style', 'fill:#f0efec;font-weight:600'); add('text', { x: bx + 122, y: by + 20 + 20 * k, class: 'lab' }, r[1]); });
  }
  // a tap, a click or a key: the answer goes in the line under the picture, for the distance chosen, and stays until another is asked for
  function chartSay(d) { var a = state.a, y = state.y, b = T.price(d, a), ring = T.ring(d, y, a, y), rk = T.rentKoppel(b, y), rd = T.rentDrei(b, y), el2 = document.getElementById('chartsay');
    function add(tag, text) { var n = document.createElement(tag); n.textContent = text; el2.appendChild(n); }
    chartPicked = d; chartD = d; crossAt(d); el2.textContent = '';
    add('b', d.toFixed(1) + ' miles'); add('span', ' of carting from the town: rye is worth '); add('b', b > 0 ? b.toFixed(2) + ' Taler' : 'nothing'); add('span', (b > 0 ? ' a Scheffel' : '') + '. The careful farming would pay ' + taler(rk) + ' Taler and the cheap ' + taler(rd) + ': ');
    add('b', ring <= 6 ? 'ring ' + ring + ', ' + PLAIN[ring - 1] : 'beyond the rings'); add('span', ring <= 2 ? ' (the first two rings go by distance alone).' : ring <= 4 ? ', where the careful farming pays more.' : ring === 5 ? ', where the cheap farming pays more.' : ', where neither pays.'); }
  svg.addEventListener('pointermove', function (ev) { if (ev.pointerType === 'touch') return; chartAt(chartMiles(ev)); });      /* a finger has no hovering */
  svg.addEventListener('pointerdown', function (ev) { chartSay(chartMiles(ev)); });
  svg.addEventListener('pointerleave', function () { tipbox.setAttribute('visibility', 'hidden'); if (chartPicked !== null) crossAt(chartPicked); else cross.setAttribute('visibility', 'hidden'); });
  svg.addEventListener('keydown', function (ev) { var d = chartD === null ? 0 : chartD; if (ev.key === 'ArrowRight') d += ev.shiftKey ? 5 : 0.5; else if (ev.key === 'ArrowLeft') d -= ev.shiftKey ? 5 : 0.5; else return; chartSay(Math.max(0, Math.min(CH.xmax, d))); ev.preventDefault(); });

"""
    s = s[:i] + new + s[j:]
    s = rep(s, "  window.__thunen = { state: state, at: at, preset: preset,", "  window.__thunen = { state: state, at: at, preset: preset, chartBox: function () { return { w: CH.w, h: CH.h, l: CH.l, r: CH.r, narrow: CNARROW, xmax: CH.xmax, picked: chartPicked }; },")
    s = rep(s, "chartAt: chartAt };", "chartAt: chartAt, chartSay: chartSay };")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage3.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 3,', len(s), 'characters')
if __name__ == '__main__':
    main()
