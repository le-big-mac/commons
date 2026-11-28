"""remake6.py -- the sixth stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage5.html.txt
to out28/page.src.stage6.html.txt.        python -I out28/remake6.py
From the reader's fourth visit (reader28/visit-4.md) and the referee's reading (referee28/reading-report.md).
 A. Sentences the referee would not sign, and the reader's questions.
  1. "his first two rings go by distance alone" is the page's rule, not his (his forest ends where its rent meets the plough's):
     the answer says "the page sets the first two rings by distance alone" again, and the note at the foot says that for richer
     soil his own figures make them wider than the page does.
  2. Ring 3 (a visitor: "something besides his pictures decides it, and the page does not say what"): the answer says "on his
     plain"; the note says what the page does between his figures, and that the joining is the page's.
  3. "Lay sand near the town and it falls to the cattle; lay rich soil far down a river and it rises to the third ring" did not
     describe his two examples nor what the page does (sand within seven miles changes nothing).  The note says ten miles, and says
     that the page's sand is his soil at 4 Körner, where of sandy soil as such he says his book does not go into it.
  4. The second picture's caption and key said the land goes to whichever pays more; not so inside the first seven miles.
  5. "That is a river, and the rings run out along it" was said of a river that moved no ring: it says what a mile along it costs.
  6. "No rings" was said over a country where a visitor had laid rich soil and got rings: the line says only that the country's
     soil pays for no grain; the answer on bare ground there is headed "Wilderness" (a visitor: "'Beyond the rings' at the town
     itself, when there are no rings to be beyond").
  7. Figures: "−0" (a payment that rounds to nothing is written 0, in the answers, the second picture's line and the tables, which
     now write a true minus too); "0.00 Taler" is "nothing"; two payments that print alike are said to differ "by less than a Taler".
  8. Far down a river the answer gave the gardens' and the forest's reasons (dung, firewood) as fact where his own picture ends the
     gardens after nine or ten miles: it now says that by the river the place is as near as those beside the town.
  9. "Tap" at a desk is "Click" (the opening, and the line about a course); the opening says "first published in 1826"; the mile
     is "a little over four and a half"; the quotations are said to be my translation; the price sentence is nearer the book's.
 B. Things under a finger.
  10. "Show the table" changed width with its word and, at 360 px, jumped to the row above: it keeps the width of its wider word.
  11. "Take the rivers away" dropped a line at 320 px when the water slider's note grew: the note is "(no river yet)".
  12. The answer could outgrow its room while a slider below it was moved; Chromium then scrolls the page to keep the slider under
      the finger, and a browser without that would not.  The page now does it itself (and tells the browser not to): when the
      answer grows because of a control that stands below it, the page is scrolled by as much.
 C. Speed (the referee: "a slow phone with many rivers").  Measured before: with one river across the map the fine drawing took a
  second on this machine and five with the processor slowed fourfold; with ten rivers 9 and 44 seconds; and every step of the rye
  or soil slider reckoned every place's carting afresh.  Now the miles of carting of every cell are found once for each set of
  rivers and price of water and kept; and they are found by halving the picture, at each halving dropping the river nodes that
  cannot be the cheapest anywhere in that piece (a node is kept if its cost at the piece's middle is within the piece's width of
  the best).  The numbers are the same to the last bit: the test compares them with core.js at 900 places.
 D. Small: a ring's number wants 6 px of its ring all round (ring 5 had none at 320 px); settings in the address are kept within
  the sliders' ends.
The arithmetic (core.js) is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage5.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 5'
    # ---- 9. the opening, the mile
    s = rep(s, "J. H. von Thünen's book of 1826 works out what would be grown where. Tap his map.</p>", "J. H. von Thünen's book, first published in 1826, works out what would be grown where. <span id=\"tapword\">Tap</span> his map.</p>")
    s = rep(s, "each about four and a half English miles. The town is the white dot.</p>", "each a little over four and a half English miles. The town is the white dot.</p>")
    # ---- 12. the page keeps what is under a finger where it is; 10. the table's button
    s = rep(s, "  html, body { margin: 0; background: #0d0d0d;", "  html { overflow-anchor: none; }      /* the script itself keeps a control under the finger when the answer above it grows: see tell() */\n  html, body { margin: 0; background: #0d0d0d;")
    s = rep(s, "  function tell() { if (!state.probe) { readout.textContent = (NARROW ? 'Tap' : 'Click') + ' a place on the map, and this line says what is grown there.'; return; }\n"
               "    words(at(state.probe.x, state.probe.y), readout); readout.className = 'asked'; var h = readout.offsetHeight; if (h > room) { room = h; readout.style.minHeight = h + 'px'; } }\n",
               "  // The answer keeps the room of the tallest answer yet.  When it must grow because of a control that stands below it (a slider, a button, the menu:\n"
               "  // `held` is set while their handlers run), the page is scrolled by as much, so that the control stays under the finger that is on it.\n"
               "  var held = false;\n"
               "  function below(fn) { return function () { held = true; try { return fn.apply(this, arguments); } finally { held = false; } }; }\n"
               "  function tell() { if (!state.probe) { readout.textContent = (NARROW ? 'Tap' : 'Click') + ' a place on the map, and this line says what is grown there.'; return; }\n"
               "    var h0 = readout.getBoundingClientRect().height; words(at(state.probe.x, state.probe.y), readout); readout.className = 'asked'; var h = readout.getBoundingClientRect().height; if (h > room) { room = h; readout.style.minHeight = h + 'px'; }      /* the true height, with its fraction: a rounded one would let the box shrink by part of a pixel later */\n"
               "    var grew = readout.getBoundingClientRect().height - h0; if (held && grew) window.scrollBy(0, grew); }\n")
    s = rep(s, "  document.getElementById('hisriver').onclick = function () { state.said = ''; preset(state.preset === 'river' ? 'plain' : 'river'); };", "  document.getElementById('hisriver').onclick = below(function () { state.said = ''; preset(state.preset === 'river' ? 'plain' : 'river'); });")
    s = rep(s, "  document.getElementById('undo').onclick = function () { var soil = false, k;", "  document.getElementById('undo').onclick = below(function () { var soil = false, k;")
    s = rep(s, "state.preset = state.rivers.length || soil ? 'own' : 'plain'; menu(); all(false); hint(); };", "state.preset = state.rivers.length || soil ? 'own' : 'plain'; menu(); all(false); hint(); });")
    s = rep(s, "  document.getElementById('a').oninput = function () { state.a = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); };", "  document.getElementById('a').oninput = below(function () { state.a = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); });")
    s = rep(s, "  document.getElementById('y').oninput = function () { state.y = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); };", "  document.getElementById('y').oninput = below(function () { state.y = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); });")
    s = rep(s, "  document.getElementById('w').oninput = function () { state.w = +this.value; all(false); };", "  document.getElementById('w').oninput = below(function () { state.w = +this.value; state.said = ''; all(false); });")
    s = rep(s, "  document.getElementById('clear').onclick = function () { var soil = false, k;", "  document.getElementById('clear').onclick = below(function () { var soil = false, k;")
    s = rep(s, "state.said = ''; state.preset = soil ? 'own' : 'plain'; menu(); all(false); hint(); };", "state.said = ''; state.preset = soil ? 'own' : 'plain'; menu(); all(false); hint(); });")
    s = rep(s, "  document.getElementById('preset').onchange = function () { preset(this.value); };", "  document.getElementById('preset').onchange = below(function () { preset(this.value); });\n"
               "  (function () { var tb = document.getElementById('tab'), w1 = tb.offsetWidth; tb.textContent = 'Hide the table'; tb.style.minWidth = Math.ceil(Math.max(w1, tb.offsetWidth)) + 'px'; tb.textContent = 'Show the table'; })();      /* the button is as wide as its wider word, so that it does not change rows when its word changes */")
    # ---- 11. the water slider's note
    s = rep(s, "(state.rivers.length ? '' : ' (there is no river yet)'); }", "(state.rivers.length ? '' : ' (no river yet)'); }")
    # ---- 7. figures
    s = rep(s, "  function taler(v) { return (v < 0 ? '−' : '') + Math.abs(Math.round(v)).toLocaleString('en'); }", "  function taler(v) { var r = Math.round(v); return (r < 0 ? '−' : '') + Math.abs(r).toLocaleString('en'); }      /* by the rounded figure: a payment of −0.3 is written 0, not −0 */\n  function worth(b) { return b >= 0.005; }      /* what would print as 0.00 Taler is said to be nothing */")
    # ---- the answer: 1, 2, 6, 7, 8
    i = s.index("  function words(p, el) {"); j = s.index("  // The answer keeps the room of the tallest answer yet.", i)
    s = s[:i] + r"""  function words(p, el) {
    function add(tag, text) { var n = document.createElement(tag); n.textContent = text; el.appendChild(n); return n; }
    var own = p.yield !== state.y, soil = p.yield.toFixed(1).replace('.0', '') + ' Körner', bare = T.plain(state.a, state.y) === 0;      /* bare: the plough pays nowhere on the country's own soil */
    var far = p.water && T.ring(p.crow, p.yield, state.a, state.y) !== p.ring, tie = taler(p.rk) === taler(p.rd) ? ', by less than a Taler' : '';      /* far: in this ring by the river only */
    el.textContent = '';
    add('b', p.ring <= 6 ? 'Ring ' + p.ring + ': ' + PLAIN[p.ring - 1] : bare ? 'Wilderness' : 'Beyond the rings: wilderness'); add('span', '. ');
    add('b', p.eq.toFixed(1) + ' miles'); add('span', ' of carting from the town' + (p.water ? ' by way of the water (' + p.land.toFixed(1) + ' by land to reach it); ' + p.crow.toFixed(1) + ' as the crow flies. ' : '. '));
    if (p.ring <= 2) { add('span', (far ? (p.ring === 1 ? 'By the river this is as near as the gardens beside the town; his own picture ends the gardens nine or ten miles down the river, and the page lets them run on.' : 'By the river this is as near as the forest beside the town.') : p.ring === 1 ? 'Dung is bought from the town.' : 'Firewood is too heavy to cart far.')
      + (own ? ' Soil laid here (' + soil + ') changes nothing: the page sets the first two rings by distance alone, at his 4 and 7 miles on his plain.' : '')); return; }
    add('span', 'Rye is worth '); add('b', worth(p.price) ? p.price.toFixed(2) + ' Taler' : 'nothing'); add('span', (worth(p.price) ? ' a Scheffel here (' + state.a.toFixed(2) + ' in the town)' : ' here') + (own ? ', and the soil is of ' + soil : '') + '. ');
    if (p.ring <= 4) { add('span', 'The careful farming pays more' + tie + ': '); add('b', taler(p.rk)); add('span', ' Taler against ' + taler(p.rd) + '.' + (p.ring === 3 ? ' His pictures give this band to a third farming, with no fallow: 2.9 miles wide on his plain.' : '')); }
    else if (p.ring === 5) { add('span', 'The cheap farming pays more' + tie + ': '); add('b', taler(p.rd)); add('span', ' Taler against ' + taler(p.rk) + '.'); }
    else if (p.ring === 6) add('span', 'Grain pays nothing here (' + taler(p.rk) + ' and ' + taler(p.rd) + ' Taler), and butter can bear the journey.');
    else add('span', bare ? 'At this price the soil of this country pays for no grain, even beside the town.' : 'Grain pays nothing here, and it is further out than the town needs cattle.');
  }
""" + s[j:]
    # ---- 5, 6, 9. the one line
    s = rep(s, "own(); all(false); done('That is a river, and the rings run out along it.'); return; }                 /* dragged: a river */", "own(); all(false); done(RIVER()); return; }                 /* dragged: a river */")
    s = rep(s, "own(); state.drawing = null; all(false); if (quiet) hint(); else done('That is a river, and the rings run out along it.'); return; } }", "own(); state.drawing = null; all(false); if (quiet) hint(); else done(RIVER()); return; } }")
    s = rep(s, "  function done(said) { state.said = said; setTool('look', true); }", "  function done(said) { state.said = said; setTool('look', true); }\n  function RIVER() { return 'That is a river: a mile along it costs ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + ' of a mile by cart.'; }")
    s = rep(s, "', not yet a river. Tap on, and tap the last point again to finish.' :", "', not yet a river. ' + (NARROW ? 'Tap on, and tap' : 'Click on, and click') + ' the last point again to finish.' :")
    s = rep(s, "state.story = T.plain(state.a, state.y) === 0 ? 'No rings: at this price this soil pays for no grain, even beside the town.' :", "state.story = T.plain(state.a, state.y) === 0 ? 'At this price the soil of this country pays for no grain, even beside the town.' :")
    s = rep(s, "  function all(fine) { fit(); build(); redraw(fine); chart(); tables(); outputs(); tell(); story(); }", "  function all(fine) { fit(); document.getElementById('tapword').textContent = NARROW ? 'Tap' : 'Click'; build(); redraw(fine); chart(); tables(); outputs(); tell(); story(); }")
    # ---- 4, 7. the second picture
    s = rep(s, "on the soil chosen above. The land goes to whichever pays more, and out of grain where neither pays.</figcaption>", "on the soil chosen above. Beyond the forest the land goes to whichever pays more, and out of grain where neither pays.</figcaption>")
    s = rep(s, "[MUTED, 'either line where the other pays more, or where neither pays']", "[MUTED, 'either line where its farming does not have the land: in the first two rings, where the other pays more, or where neither pays']")
    s = rep(s, "[b > 0 ? b.toFixed(2) + ' Taler' : 'nothing', 'rye, the Scheffel']", "[worth(b) ? b.toFixed(2) + ' Taler' : 'nothing', 'rye, the Scheffel']")
    s = rep(s, "add('b', b > 0 ? b.toFixed(2) + ' Taler' : 'nothing'); add('span', (b > 0 ? ' a Scheffel' : '') + '. The careful farming would pay '", "add('b', worth(b) ? b.toFixed(2) + ' Taler' : 'nothing'); add('span', (worth(b) ? ' a Scheffel' : '') + '. The careful farming would pay '")
    s = rep(s, "ring <= 4 ? ', where the careful farming pays more.' : ring === 5 ? ', where the cheap farming pays more.' : ', where neither pays.'); }", "ring <= 4 ? ', where the careful farming pays more' + (taler(rk) === taler(rd) ? ', by less than a Taler.' : '.') : ring === 5 ? ', where the cheap farming pays more' + (taler(rk) === taler(rd) ? ', by less than a Taler.' : '.') : ', where neither pays.'); }")
    s = rep(s, "rows2.push([String(d), b > 0 ? b.toFixed(3) : '0', Math.round(T.rentKoppel(b, y)).toLocaleString('en'), Math.round(T.rentDrei(b, y)).toLocaleString('en')]); }", "rows2.push([String(d), b > 0 ? b.toFixed(3) : '0', taler(T.rentKoppel(b, y)), taler(T.rentDrei(b, y))]); }")
    s = rep(s, "add('b', ring <= 6 ? 'ring ' + ring + ', ' + PLAIN[ring - 1] : 'beyond the rings'); add('span', ring <= 2 ?", "add('b', ring <= 6 ? 'ring ' + ring + ', ' + PLAIN[ring - 1] : T.plain(a, y) === 0 ? 'no ring' : 'beyond the rings'); add('span', ring <= 2 ?")
    # ---- C. the second picture's names: where each line is at every quarter mile is found once, not asked again for every place tried
    s = rep(s, "    function free(x0, x1, y0, y1) { var w, dd, v; if (x0 < CH.l || x1 > CH.w - 2 || y0 < 2 || y1 > CH.h - CH.b) return false;\n"
               "      for (w in R) for (dd = Math.max(0, (x0 - 2 - CH.l) / perMile); dd <= Math.min(end, (x1 + 2 - CH.l) / perMile); dd += 0.25) { v = raw(w, dd); if (v >= bot && v <= top && Y(v) > y0 - 3 && Y(v) < y1 + 3) return false; }\n",
               "    var LY = { k: [], d: [] }; (function () { var w, dd, v; for (w in R) for (dd = 0; dd <= end + 1e-9; dd += 0.25) { v = raw(w, dd); LY[w].push(v >= bot && v <= top ? Y(v) : NaN); } })();      /* each line's height in the picture at every quarter mile; NaN where it is off the plot */\n"
               "    function free(x0, x1, y0, y1) { var w, k, yv, k0, k1; if (x0 < CH.l || x1 > CH.w - 2 || y0 < 2 || y1 > CH.h - CH.b) return false;\n"
               "      k0 = Math.max(0, Math.floor((x0 - 2 - CH.l) / perMile * 4)); k1 = Math.min(LY.k.length - 1, Math.ceil((x1 + 2 - CH.l) / perMile * 4));\n"
               "      for (w in LY) for (k = k0; k <= k1; k++) { yv = LY[w][k]; if (yv > y0 - 3 && yv < y1 + 3) return false; }\n")
    # ---- C. the miles of carting of every cell, found once and kept
    s = rep(s, "  function build() { net = new T.Net(TOWN, state.rivers.map(function (r) { return { pts: r, ratio: state.w }; }), 0.5); }\n", r"""  function build() { net = new T.Net(TOWN, state.rivers.map(function (r) { return { pts: r, ratio: state.w }; }), 0.5); fields = {}; }
  // The miles of carting from every cell of the picture to the town: net.eq at the cell's middle, for cells of `c` dots.  It is the same for every price of rye
  // and every soil, so it is found once for each set of rivers and price of water, and kept.  net.eq tries every node and every stretch of every river for
  // every place; here the picture is halved again and again, and at each halving a node is dropped if it cannot be the cheapest anywhere in the piece: its cost
  // at the piece's middle is more than the best node's there by over the piece's width (a place's cost by any one node changes by no more than the miles the
  // place moves).  A stretch between two nodes is kept if either end is, with half its length to spare.  What is left is tried exactly as net.eq tries it.
  var fields = {}, made = 0;      /* made: how many times the miles were found afresh (the test asks) */
  function field(c) { if (fields[c] && fields[c].w === map.width / c) return fields[c].v;
    var w = map.width / c, h = map.height / c, out = new Float64Array(w * h), xs = net.xs, ys = net.ys, gs = net.gs, n = xs.length, m = net.sl.length, k, mile = c / PX;
    var nodes = new Int32Array(n), segs = new Int32Array(m); for (k = 0; k < n; k++) nodes[k] = k; for (k = 0; k < m; k++) segs[k] = k;
    function piece(i0, j0, i1, j1, nd, nn, sg, ns) {
      var cx = (i0 + i1) / 2 * mile, cy = (j0 + j1) / 2 * mile, R = Math.hypot(i1 - i0, j1 - j0) * mile / 2, best = Infinity, q, v, i, j, t;
      var vals = new Float64Array(nn); for (q = 0; q < nn; q++) { k = nd[q]; v = gs[k] + Math.hypot(cx - xs[k], cy - ys[k]); vals[q] = v; if (v < best) best = v; }
      var lim = best + 2 * R + 1e-9, keep = new Int32Array(nn), kn = 0, keeps = new Int32Array(ns), ks = 0; for (q = 0; q < nn; q++) if (vals[q] <= lim) keep[kn++] = nd[q];
      for (q = 0; q < ns; q++) { k = sg[q]; var ex = net.sx[k] + net.ux[k] * net.sl[k], ey = net.sy[k] + net.uy[k] * net.sl[k];
        v = Math.min(net.sg[k] + Math.hypot(cx - net.sx[k], cy - net.sy[k]), net.sg[k] + net.sr[k] * net.sl[k] + Math.hypot(cx - ex, cy - ey)) - (1 + Math.abs(net.sr[k])) * net.sl[k] / 2; if (v <= lim) keeps[ks++] = k; }
      if ((i1 - i0) * (j1 - j0) <= 16 || kn + ks <= 6) {
        for (j = j0; j < j1; j++) for (i = i0; i < i1; i++) { var x = (i + 0.5) * c / PX, y = (j + 0.5) * c / PX, b = Infinity;      /* the cell's middle, by the same expression as in classify() */
          for (q = 0; q < kn; q++) { k = keep[q]; v = gs[k] + Math.hypot(x - xs[k], y - ys[k]); if (v < b) b = v; }
          for (q = 0; q < ks; q++) { t = net.join(keeps[q], x, y); if (t && t[0] < b) b = t[0]; }
          out[j * w + i] = b; }
        return; }
      if (i1 - i0 >= j1 - j0) { t = (i0 + i1) >> 1; piece(i0, j0, t, j1, keep, kn, keeps, ks); piece(t, j0, i1, j1, keep, kn, keeps, ks); }
      else { t = (j0 + j1) >> 1; piece(i0, j0, i1, t, keep, kn, keeps, ks); piece(i0, t, i1, j1, keep, kn, keeps, ks); }
    }
    piece(0, 0, w, h, nodes, n, segs, m); fields[c] = { w: w, v: out }; made++; return out; }
""")
    s = rep(s, "    for (var j = 0; j < ch; j++) for (var i = 0; i < cw; i++) { var x = (i + 0.5) * c / PX, y = (j + 0.5) * c / PX; cls[j * cw + i] = T.ring(net.eq(x, y), yieldAt(x, y), state.a, state.y); }\n",
               "    var f = field(c); for (var j = 0; j < ch; j++) for (var i = 0; i < cw; i++) { var x = (i + 0.5) * c / PX, y = (j + 0.5) * c / PX; cls[j * cw + i] = T.ring(f[j * cw + i], yieldAt(x, y), state.a, state.y); }\n")
    s = rep(s, "chartAt: chartAt, chartSay: chartSay, tell: tell };", "chartAt: chartAt, chartSay: chartSay, tell: tell, milesAt: function (x, y) { var f = field(cell); return f[Math.min(ch - 1, Math.floor(y * PX / cell)) * cw + Math.min(cw - 1, Math.floor(x * PX / cell))]; }, net: function () { return net; }, made: function () { return made; } };")
    s = rep(s, 'aria-label="Land rent under Koppelwirtschaft and under three-field farming against distance from the town"', 'aria-label="What the land would pay under the careful farming and under the cheap, by miles of carting from the town"')
    # ---- 3, 1, 2, 9. the units and the notes at the foot
    s = rep(s, "gives 8 Scheffel of rye from a set piece of land, sand 4 and rich soil 10.", "gives 8 Scheffel of rye from a set piece of land; the page's sand gives 4 and its rich soil 10.")
    i = s.index('  <p class="note">Every place is coloured by the ring it would belong to.'); j = s.index('</main>', i)
    s = s[:i] + """  <p class="note">What decides a place's ring is how many miles of carting stand between it and the town, and
  what its soil yields.</p>
  <p class="note">Thünen took the cost of carting from five years of his own estate's accounts, five miles from Rostock: a wagon of rye
  eats part of its load on the road, and at {{zero}} miles would eat all of it. From that he reckoned what a Scheffel of rye is worth on a farm at any
  distance, and from that the rent of the land under a careful system of farming (Koppelwirtschaft) and under a cheap one (three fields).</p>
  <p class="note">The careful one pays best near the town and gives way to the cheap one at {{r4}} miles; at {{r5}} miles grain pays nothing, and there is only cattle,
  whose butter can bear the journey, as far out as the town needs it, which he takes to be 50 miles; beyond that, he says, a few hunters.</p>
  <p class="note">Nearest the town are gardens and milk, and then, which surprises at first, a ring of forest: firewood is too heavy to cart far.
  These two he does not reckon as he does the grain: he supposes the town's dung to reach 4 miles, and takes 7 miles for the forest by way of example.
  The page keeps the two in that proportion to the ploughed plain when a slider changes it. For a change of price that is his own rule;
  for richer soil his figures make them wider than the page does (8.8 miles at 10 Körner, where the page has 7.7).</p>
  <p class="note">The third ring is for a farming with no fallow. By his own reckoning it has no place on a plain of such soil;
  he marks it all the same, to show where it would come under other suppositions, richer soil above all.
  His pictures make it 2.9 miles wide on his plain. For soil of 10 Körner he gives it 9.4 miles, shrinking as rye gets cheaper
  and gone at 0.90 Taler; on soil poorer than about 7⅓ Körner his pictures show none. Between those figures the page draws
  straight lines, and that joining is the page's, not his.</p>
  <p class="note">The price of rye in the town is not his to choose: the town must pay the farthest grower whose grain it still needs
  at least what it costs him to grow it and cart it. The slider for it does what the third picture in his book does, and supposes it changed.</p>
  <p class="note">Draw a river and a mile by water costs a tenth of a mile by land, so the rings run out along it, as in his second picture.</p>
  <p class="note">Lay sand ten miles from the town and it falls to the cattle; lay rich soil far from the town but near a river and it can rise to the third ring. Those
  are his own two examples (a sandy farm ten miles out, a rich one a hundred miles down a river) of what a real country's map would look like:
  "a most interesting and instructive survey", in which the rings "would not follow one another in order, but be mingled in motley" (my translation).</p>
  <p class="note">The page's sand is simply his soil at 4 Körner. Of sandy soil as such he says in passing that it might yield only 6, and that
  his book does not go into kinds of soil; at 6 Körner the farm ten miles out would keep its grain by the page's sums.</p>
  <p class="note">The book's numbers that this page reproduces, the places where it goes beyond the book, and the things in his
  pictures that it does not draw, are in <a href="README.md">the notes that go with this page</a>.</p>
""" + s[j:]
    # ---- D. a number's room; the address
    s = rep(s, "(digit ? dist[k] >= 7 * DPR / PX : run[k] >= need)", "(digit ? dist[k] >= 6 * DPR / PX : run[k] >= need)")
    s = rep(s, "/* a name wants a run of its ring as long as itself; a digit wants 7 px of its ring all round */", "/* a name wants a run of its ring as long as itself; a digit wants 6 px of its ring all round */")
    s = rep(s, "  if (q.a) { state.a = +q.a; document.getElementById('a').value = q.a; } if (q.y) { state.y = +q.y; document.getElementById('y').value = q.y; }",
               "  ['a', 'y'].forEach(function (id) { var e = document.getElementById(id), v = +q[id]; if (q[id] === undefined || !isFinite(v)) return; e.value = v; state[id] = +e.value; });      /* settings in the address, kept within the slider's ends and on its steps by the slider itself */")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage6.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 6,', len(s), 'characters')
if __name__ == '__main__':
    main()
