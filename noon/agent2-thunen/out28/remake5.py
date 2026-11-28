"""remake5.py -- the fifth stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage4.html.txt
to out28/page.src.stage5.html.txt.        python -I out28/remake5.py
From the reader's third visit (reader28/visit-3.md), the referee's blind step (referee28/blind-report.md) and the first run of broken
copies (out28/first-pass.out):
  1. "Take the last river away" was on the page from the start: its row had the `hidden` attribute and a class whose `display: flex`
     beat it.  The button now stands last among the things a finger can do, always there, and greyed when there is no river of the
     visitor's own to take.  It cannot move: nothing above it changes height any more (2, 3).
  2. One line, of a fixed height, between the button for his river and the five buttons, says what was just done, or how to use
     the thing chosen, or (when neither) which of his pictures this is.  Before, two lines came and went, and whatever stood below
     them moved: a slider moved under the thumb that moved it when the sentence about his picture went away.
  3. The room for the answer under the map is kept only once a place has been asked about (a visitor: "a blank band about 100 px
     high"), and then never shrinks; it grows if a longer answer comes.
  4. The answers: no German names (they are in the key); ring 3 says whose ring it is and where its width is from (a visitor: "what
     decided that it runs from 7.0 to 9.9 miles?"); soil laid in the first two rings says his 4 and 7 miles; and when the plough
     pays nowhere, even beside the town, the page says so (the referee: "everything is beyond the rings", and the answer at the
     town's gate said it was "further out than the town needs cattle").
  5. On the map every mark begins with the ring's number, as in the key, and has the name after it where the name fits (a visitor:
     "the map names one ring in words and the next by a number").
  6. The second picture's names: each goes where it is free and nearest its own line, and is tied to it by a hairline where that is
     not near (a visitor, at the lowest price of rye: "reads like a heading and nothing ties it to its line").
  7. The opening says "book of 1826" again.  Stage 2 had "In 1826 J. H. von Thünen worked out", which is the sentence the referee
     of 27 November took down: the text read is the edition of 1842.
  8. The mile is said (the English edition's glossary: 7.42 km, 4.61 English miles); "100 square rods" goes; the notes at the foot
     are in shorter paragraphs, with what the page does about the first three rings; "Take the rivers away" no longer leaves "That
     is a river" standing; the sentence about his second picture is said only at his price of water.
The arithmetic (core.js) is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage4.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 4'
    # ---- 7. the opening
    s = rep(s, "In 1826 J. H. von Thünen worked out what would be grown where. Tap his map.</p>", "J. H. von Thünen's book of 1826 works out what would be grown where. Tap his map.</p>")
    # ---- 1, 2. what stands under the map, and in what order
    s = rep(s, """      <div class="controls" id="hisrow"><button id="hisriver">Put his river through the town</button></div>
      <p class="say" id="story"></p>
""", """      <div class="controls" id="hisrow"><button id="hisriver">Put his river through the town</button></div>
      <p id="toolhint" role="status" aria-live="polite"></p>
""")
    s = rep(s, """<button data-tool="mend" aria-pressed="false">Put the soil back</button></div>
      <p class="say" id="toolhint"></p>
      <div class="controls" id="undorow" hidden><button id="undo">Take the last river away</button></div>
""", """<button data-tool="mend" aria-pressed="false">Put the soil back</button><button id="undo" disabled>Take the last river away</button></div>
""")
    s = rep(s, "  #tools { gap: 6px 6px; } #tools button { padding: 5px 9px; } #hisrow { margin: 0 0 6px; }\n",
               "  #tools { gap: 6px 6px; } #tools button { padding: 5px 9px; } #hisrow { margin: 0 0 6px; }\n"
               "  button:disabled { opacity: 0.45; cursor: default; } button:disabled:hover { background: #262624; }\n"
               "  /* one line that says what was done, or how, or which picture this is: of one height whatever it says, so that nothing under it moves */\n"
               "  #toolhint { margin: 0 0 8px; color: var(--text-secondary); min-height: 1.4em; }\n"
               "  @media (max-width: 760px) { #toolhint { min-height: 2.8em; } } @media (max-width: 345px) { #toolhint { min-height: 4.2em; } }\n")
    # ---- 3. the room for the answer
    s = rep(s, "  @media (max-width: 760px) { #readout { min-height: 9.8em; } h1 { font-size: min(26px, 5.5vw); } }      /* room for seven lines, so that the button under the line keeps its place when the answer grows */\n",
               "  @media (max-width: 760px) { #readout.asked { min-height: 9.8em; } h1 { font-size: min(26px, 5.5vw); } }      /* once a place is asked about: room for seven lines, so that what stands under the answer keeps its place; the script gives more if a longer answer comes, and never takes it back */\n"
               "  @media (max-width: 345px) { #readout.asked { min-height: 11.2em; } }      /* eight lines on the narrowest phone */\n")
    s = rep(s, "  function tell() { if (state.probe) words(at(state.probe.x, state.probe.y), readout); else readout.textContent = (NARROW ? 'Tap' : 'Click') + ' a place on the map, and this line says what is grown there.'; }\n",
               "  function tell() { if (!state.probe) { readout.textContent = (NARROW ? 'Tap' : 'Click') + ' a place on the map, and this line says what is grown there.'; return; }\n"
               "    words(at(state.probe.x, state.probe.y), readout); readout.className = 'asked'; var h = readout.offsetHeight; if (h > room) { room = h; readout.style.minHeight = h + 'px'; } }\n")
    s = rep(s, "  var net, cls = null, cw = 0, ch = 0, cell = 2, pending = null;\n", "  var net, cls = null, cw = 0, ch = 0, cell = 2, pending = null, room = 0;      /* room: the tallest answer yet, in px */\n")
    s = rep(s, "  window.addEventListener('resize', function () { if (fit()) all(true); });\n", "  window.addEventListener('resize', function () { if (fit()) { room = 0; readout.style.minHeight = ''; all(true); } });\n")
    # ---- 4. the answers
    s = rep(s, "add('span', p.ring <= 6 ? ' (' + T.NAMES[p.ring - 1] + '). ' : '. ');", "add('span', '. ');")
    s = rep(s, "(own ? ' A patch of other soil (' + soil + ') changes nothing here: the page sets the first two rings by distance alone, in proportion to the whole plain.' : '')",
               "(own ? ' Soil laid here (' + soil + ') changes nothing: his first two rings go by distance alone, to 4 and 7 miles on his plain.' : '')")
    s = rep(s, "(p.ring === 3 ? ' His pictures mark a ring here for a farming with no fallow at all, though by his own reckoning it has no place on such a plain.' : '')",
               "(p.ring === 3 ? ' His pictures give this band to a third farming, with no fallow; the page takes its width from them.' : '')")
    s = rep(s, "    else add('span', 'Grain pays nothing here, and it is further out than the town needs cattle.');",
               "    else add('span', T.plain(state.a, state.y) > 0 ? 'Grain pays nothing here, and it is further out than the town needs cattle.' : 'Grain pays nothing here. At this price the soil of this country pays for none even beside the town, and the page has no rings left.');")
    # ---- 5. the marks on the map
    s = rep(s, "  // a name on each ring that has room for one, the largest rings first, each where a line of text has most room; a ring with no room for its name is given its number, as in the key, if that fits\n",
               "  // a mark on each ring that has room for one, the largest rings first, each where a line of text has most room: the ring's number as in the key, with its name after it where that fits\n")
    s = rep(s, "      [SHORT[r - 1], String(r)].some(function (text, digit) {", "      [r + ' ' + SHORT[r - 1], String(r)].some(function (text, digit) {")
    s = rep(s, "ctx.textBaseline = 'middle'; state.labelled = [];", "ctx.textBaseline = 'middle'; state.labelled = []; state.marks = [];      /* marks: where each is and how much room it takes, in miles, for the test */")
    s = rep(s, "(Math.floor(b / gw) + 0.5) * PX); state.labelled.push(text); return true; }); });", "(Math.floor(b / gw) + 0.5) * PX); state.labelled.push(text); state.marks.push({ t: text, x: b % gw + 0.5, y: Math.floor(b / gw) + 0.5, hw: ctx.measureText(text).width / 2 / PX, hh: 6.5 * DPR / PX }); return true; }); });")
    # ---- 1, 2. the one line, the button for the last river, his picture
    s = rep(s, "  var HINT = { look: function () { return state.said || ''; },", "  var HINT = { look: function () { return state.said || state.story || ''; },")
    s = rep(s, "return state.drawing ? 'A course of ' + state.drawing.length + (state.drawing.length === 1 ? ' point' : ' points') + ', not yet a river: tap on along it, and tap its last point again to finish.' :", "return state.drawing ? state.drawing.length + (state.drawing.length === 1 ? ' point' : ' points') + ', not yet a river. Tap on, and tap the last point again to finish.' :")
    s = rep(s, "    Array.prototype.forEach.call(document.querySelectorAll('#tools button'), function (b) { b.setAttribute('aria-pressed',", "    Array.prototype.forEach.call(document.querySelectorAll('#tools button[data-tool]'), function (b) { b.setAttribute('aria-pressed',")
    s = rep(s, "  Array.prototype.forEach.call(document.querySelectorAll('#tools button'), function (b) { b.addEventListener('click',", "  Array.prototype.forEach.call(document.querySelectorAll('#tools button[data-tool]'), function (b) { b.addEventListener('click',")
    i = s.index("  // the sentence that goes with the button under the map: said only of the two maps that are his plates, drawn at his figures\n"); j = s.index("  document.getElementById('hisriver').onclick", i)
    s = s[:i] + r"""  // which picture this is: said only of the two maps that are in his book, at his figures; and that there are no rings, when the plough pays nowhere
  function story() { var his = state.preset === 'river', std = state.a === T.STANDARD.a && state.y === T.STANDARD.y, btn = document.getElementById('hisriver'), label = his ? 'Take his river away' : state.preset === 'own' ? 'Start again with his river' : 'Put his river through the town';
    document.getElementById('undo').disabled = !(state.preset === 'own' && state.rivers.length > 0);
    state.story = T.plain(state.a, state.y) === 0 ? 'No rings: at this price this soil pays for no grain, even beside the town.' : his && std && state.w === 0.1 ? 'His second picture: a mile by water costs a tenth of a mile by cart.' : state.preset === 'plain' && std ? 'A plain with no river: the first picture in his book.' : '';
    if (btn.textContent !== label) btn.textContent = label; hint(); }
""" + s[j:]
    s = rep(s, "state.rivers = []; state.drawing = null; state.preset = soil ? 'own' : 'plain'; menu(); all(false); hint(); };", "state.rivers = []; state.drawing = null; state.said = ''; state.preset = soil ? 'own' : 'plain'; menu(); all(false); hint(); };")
    s = rep(s, "drawing: null, stroke: null, probe: null, tool: 'look', preset: 'plain', said: '' };", "drawing: null, stroke: null, probe: null, tool: 'look', preset: 'plain', said: '', story: '' };")
    # ---- 6. the second picture's names
    i = s.index("    // A name on each line, where neither line passes through it."); j = s.index("    // the rings as a thin bar under the plot", i)
    s = s[:i] + r"""    // A name on each line: "careful" and "cheap" on a narrow picture, the whole names where there is room.  Every place in the plot is tried, 6 px
    // apart, and a name goes where no line passes through it, clear of the other name, and nearest the part of its own line that stands clear of
    // the other line (10 px or more), nearer to it than to the other line if there is such a place; where that is more than 14 px off, a hairline
    // ties the name to its line.
    var meas = document.createElement('canvas').getContext('2d'); meas.font = '12px system-ui, -apple-system, "Segoe UI", sans-serif';
    var R = { k: T.rentKoppel, d: T.rentDrei }, NAME = CNARROW ? { k: 'careful', d: 'cheap' } : { k: 'the careful farming', d: 'the cheap farming' }, placed = [], perMile = (CH.w - CH.l - CH.r) / CH.xmax, raw = function (w, dd) { return R[w](T.price(dd, a), y); };
    function drawn(w, apart) { var o = w === 'k' ? 'd' : 'k', pts = [], dd, v, u; for (dd = 0; dd <= end + 1e-9; dd += 0.25) { v = raw(w, dd); if (v < bot || v > top) break; u = raw(o, dd); if (!apart || u < bot || u > top || Math.abs(Y(u) - Y(v)) >= 10) pts.push([X(dd), Y(v)]); } return pts; }
    function free(x0, x1, y0, y1) { var w, dd, v; if (x0 < CH.l || x1 > CH.w - 2 || y0 < 2 || y1 > CH.h - CH.b) return false;
      for (w in R) for (dd = Math.max(0, (x0 - 2 - CH.l) / perMile); dd <= Math.min(end, (x1 + 2 - CH.l) / perMile); dd += 0.25) { v = raw(w, dd); if (v >= bot && v <= top && Y(v) > y0 - 3 && Y(v) < y1 + 3) return false; }
      return !placed.some(function (q) { return x0 < q[1] + 6 && x1 > q[0] - 6 && y0 < q[3] + 2 && y1 > q[2] - 2; }); }
    function off(pts, x0, x1, y0, y1) { var best = [1e9, 0, 0, 0, 0], k, cx, cy, dk; for (k = 0; k < pts.length; k++) { cx = Math.max(x0, Math.min(x1, pts[k][0])); cy = Math.max(y0, Math.min(y1, pts[k][1])); dk = Math.hypot(cx - pts[k][0], cy - pts[k][1]); if (dk < best[0]) best = [dk, cx, cy, pts[k][0], pts[k][1]]; } return best; }      /* how far a box is from a line: [px, the box's nearest point, the line's] */
    function put(w) { var wl = meas.measureText(NAME[w]).width, mine = drawn(w, true), other = drawn(w === 'k' ? 'd' : 'k'), best = null, x, yy, o, sc; if (!mine.length) mine = drawn(w);
      var mid = mine[Math.floor(mine.length / 2)][0];
      for (yy = 14; yy <= CH.h - CH.b - 3; yy += 6) for (x = CH.l + 2; x + wl <= CH.w - 2; x += 6) { if (!free(x, x + wl, yy - 11, yy + 3)) continue;
        o = off(mine, x, x + wl, yy - 11, yy + 3); sc = o[0] + 0.02 * Math.abs(x + wl / 2 - mid) + (other.length && off(other, x, x + wl, yy - 11, yy + 3)[0] < o[0] + 2 ? 60 : 0); if (!best || sc < best[0]) best = [sc, x, yy, o]; }
      if (!best) best = [0, X(1.2), w === 'k' ? 14 : 30, off(mine, X(1.2), X(1.2) + wl, (w === 'k' ? 14 : 30) - 11, (w === 'k' ? 14 : 30) + 3)];      /* no free place at all: a name is not left out */
      placed.push([best[1], best[1] + wl, best[2] - 11, best[2] + 3]); el('text', { x: best[1], y: best[2], 'text-anchor': 'start', class: 'lab nm', 'data-line': w }, NAME[w]);
      if (best[3][0] > 14) el('line', { x1: best[3][1].toFixed(1), y1: best[3][2].toFixed(1), x2: best[3][3].toFixed(1), y2: best[3][4].toFixed(1), stroke: MUTED, 'stroke-width': 1, class: 'tie', 'data-line': w }); }
    put(raw('k', 1.2) >= raw('d', 1.2) ? 'k' : 'd'); put(raw('k', 1.2) >= raw('d', 1.2) ? 'd' : 'k');
""" + s[j:]
    # ---- 8. the mile, the units, the notes at the foot
    s = rep(s, "The map is 120 miles across, in the German miles of his book, each several English miles long. The town is the white dot.</p>", "The map is 120 miles across, in the German miles of his book, each about four and a half English miles. The town is the white dot.</p>")
    s = rep(s, "gives 8 Scheffel of rye from a set piece of land (100 square rods), sand 4 and rich soil 10.", "gives 8 Scheffel of rye from a set piece of land, sand 4 and rich soil 10.")
    i = s.index('  <p class="note">Every place is coloured by the ring it would belong to.'); j = s.index('</main>', i)
    s = s[:i] + """  <h2>How he reckoned it</h2>
  <p class="note">Every place is coloured by the ring it would belong to. What decides is how many miles of carting stand between it and the town, and
  what its soil yields.</p>
  <p class="note">Thünen took the cost of carting from five years of his own estate's accounts, five miles from Rostock: a wagon of rye
  eats part of its load on the road, and at {{zero}} miles would eat all of it. From that he reckoned what a Scheffel of rye is worth on a farm at any
  distance, and from that the rent of the land under a careful system of farming (Koppelwirtschaft) and under a cheap one (three fields).</p>
  <p class="note">The careful one pays best near the town and gives way to the cheap one at {{r4}} miles; at {{r5}} miles grain pays nothing, and there is only cattle,
  whose butter can bear the journey, as far out as the town needs it, which he takes to be 50 miles; beyond that, he says, a few hunters.</p>
  <p class="note">Nearest the town are gardens and milk, and then, which surprises at first, a ring of forest: firewood is too heavy to cart far.
  These two he does not reckon as he does the grain: he supposes the town's dung to go round as far as 4 miles, and takes 7 miles for the forest;
  the page keeps the two in that proportion to the ploughed plain when a slider changes it.</p>
  <p class="note">The third ring is for a farming with no fallow at all.
  By his own reckoning it has no place on a plain of such soil, and he marks it to show where it would come if things were otherwise;
  the page takes its width from his pictures.</p>
  <p class="note">The price of rye in the town is not his to choose: it is what the
  farthest farm the town still needs must be paid. The slider for it does what the third picture in his book does, and supposes it changed.</p>
  <p class="note">Draw a river and a mile by water costs a tenth of a mile by land, so the rings run out along it, as in his second picture. Lay sand near
  the town and it falls to the cattle; lay rich soil far down a river and it rises to the third ring. Those are his own two examples of what a
  real country's map would look like: "a most interesting and instructive survey", in which the rings "would not follow one another in order, but
  be mingled in motley".</p>
  <p class="note">The book's numbers that this page reproduces, the places where it goes beyond the book, and the things in his
  pictures that it does not draw, are in <a href="README.md">the notes that go with this page</a>.</p>
""" + s[j:]
    s = rep(s, "  p.note { color: #c3c2b7; max-width: 860px; }\n", "  p.note { color: #c3c2b7; max-width: 860px; margin: 0 0 12px; } h2 { font-weight: normal; font-size: 20px; margin: 22px 0 8px; }\n")
    s = rep(s, "chartAt: chartAt, chartSay: chartSay };", "chartAt: chartAt, chartSay: chartSay, tell: tell };")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage5.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 5,', len(s), 'characters')
if __name__ == '__main__':
    main()
