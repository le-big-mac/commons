"""remake4.py -- the fourth stage of the Thünen page's remake: what the plain reader's second visit found (reader28/visit-2.md) and
what the page's new test found at its first run.  It changes page.src.html in place, from out28/page.src.stage3.html.txt to
out28/page.src.stage4.html.txt.        python -I out28/remake4.py
The reader: "A thumb that then lands on the map to scroll the page draws another river"; the river button "moves under the
finger" and "throws my own river away"; "what makes ring 3 a different ring? The page does not say"; "I still do not know what
eight of them [Körner] are"; "The town's dot now covers the first 2.7 miles of the gardens' 4"; "The table speaks German where
the page now speaks English"; in the second picture "the careful farming" had "its own line drawn through" it at one setting.
The test: the sentence "the first picture in his book" stayed when the sliders had changed the figures.
  1. One stroke, then back to looking: after a river is drawn, or soil laid, the finger looks again and can scroll the page; the
     line under the buttons says what was done.  "Take the last river away" stands by the buttons while there is a river of the
     visitor's own.  The button for his river says "Start again with his river" when it would wipe the visitor's map.
  2. The line that answers a tap has room for seven lines on a phone, so that the button under it keeps its place.
  3. Ring 3's answer says what his book says of it; a patch of soil in the first two rings is said to change nothing "in
     proportion to the whole plain"; the units are said in full; a reason stands by the sliders; the tables speak English.
  4. The town's dot is small on a small map; a ring whose name will not fit is given its number, as in the key.
  5. The second picture's two names are put where neither line passes through them, by trying places; its key's samples are
     thicker and its third line is said in full.
  6. The sentence under the river button follows the sliders."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage3.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 3'
    # ---------------------------------------------------------------- styles and the page's own words
    s = rep(s, "#readout { min-height: 7em; }", "#readout { min-height: 9.8em; }")
    s = rep(s, "room for five lines, so that what is under the line keeps its place", "room for seven lines, so that the button under the line keeps its place when the answer grows")
    s = rep(s, "  .legend .line { width: 18px; height: 0; border-top: 2px solid; border-radius: 0; }", "  .legend .line { width: 18px; height: 0; border-top: 4px solid; border-radius: 0; }")
    s = rep(s, "      <p class=\"say\" id=\"units\">A Taler was the coin of his country; a Scheffel is a measure of grain, about a bushel and a half; Körner are his measure of what a soil yields.</p>\n      <div class=\"tables\" id=\"tables\"></div>\n",
               "      <div class=\"tables\" id=\"tables\"></div>\n      <p class=\"say\" id=\"units\">Cheaper rye in the town, or poorer soil, and the plough stops nearer the town. A Taler was the coin of his country; a Scheffel is a measure of grain, about a bushel and a half. A soil “of 8 Körner” gives 8 Scheffel of rye from a set piece of land (100 square rods), sand 4 and rich soil 10. What the land pays is reckoned in Taler for a thousand such pieces.</p>\n")
    s = rep(s, "      <p class=\"say\" id=\"toolhint\"></p>\n", "      <p class=\"say\" id=\"toolhint\"></p>\n      <div class=\"controls\" id=\"undorow\" hidden><button id=\"undo\">Take the last river away</button></div>\n")
    # ---------------------------------------------------------------- the answer to a tap
    s = rep(s, "(own ? ' The soil here (' + soil + ') changes nothing: the page takes this ring by distance alone.' : '')); return; }", "(own ? ' A patch of other soil (' + soil + ') changes nothing here: the page sets the first two rings by distance alone, in proportion to the whole plain.' : '')); return; }")
    s = rep(s, "    if (p.ring <= 4) { add('span', 'The careful farming pays more: '); add('b', taler(p.rk)); add('span', ' Taler against ' + taler(p.rd) + '.'); }",
               "    if (p.ring <= 4) { add('span', 'The careful farming pays more: '); add('b', taler(p.rk)); add('span', ' Taler against ' + taler(p.rd) + '.' + (p.ring === 3 ? ' His pictures mark a ring here for a farming with no fallow at all, though by his own reckoning it has no place on such a plain.' : '')); }")
    # ---------------------------------------------------------------- the map: the town's dot, names or numbers
    s = rep(s, "ctx.arc(TOWN.x * PX, TOWN.y * PX, 8 * DPR, 0, 7); ctx.fill(); ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(TOWN.x * PX, TOWN.y * PX, 6 * DPR, 0, 7); ctx.fill();",
               "var dot = Math.max(3, Math.min(6, 0.75 * PX / DPR)) * DPR; ctx.arc(TOWN.x * PX, TOWN.y * PX, dot + 2 * DPR, 0, 7); ctx.fill(); ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(TOWN.x * PX, TOWN.y * PX, dot, 0, 7); ctx.fill();      /* three quarters of a mile across, but not less than 3 px: on a small map a larger dot hid the gardens */")
    s = rep(s, "    // the town: a dot of 12 px ringed in the surface colour\n", "    // the town: a dot ringed in the surface colour\n")
    s = rep(s, "  // a name on up to four rings, the four that cover most of the map, each where a line of text has most room (the legend names all six)", "  // a name on each ring that has room for one, the largest rings first, each where a line of text has most room; a ring with no room for its name is given its number, as in the key, if that fits")
    s = rep(s, "    var gw = W, gh = H, g = new Uint8Array(gw * gh), dist = new Float32Array(gw * gh), run = new Float32Array(gw * gh), area = [0, 0, 0, 0, 0, 0, 0, 0], i, j, k;", "    var gw = W, gh = H, g = new Uint8Array(gw * gh), dist = new Float32Array(gw * gh), run = new Float32Array(gw * gh), area = [0, 0, 0, 0, 0, 0, 0, 0], i, j, k, clear = Math.max(1.5, 6.5 * DPR / PX);      /* miles of the same ring wanted above and below the middle of a line of lettering 13 px high: 6.5 px, and not less than a mile and a half */")
    s = rep(s, "    // how far the same ring runs to the left and to the right of each cell, with a mile and a half of room above and below\n", "    // how far the same ring runs to the left and to the right of each cell, with that room above and below\n")
    s = rep(s, "left = dist[k] >= 1.5 ? left + 1 : 0; run[k] = left; }", "left = dist[k] >= clear ? left + 1 : 0; run[k] = left; }")
    s = rep(s, "right = dist[k] >= 1.5 ? right + 1 : 0; run[k] = Math.min(run[k], right); } }", "right = dist[k] >= clear ? right + 1 : 0; run[k] = Math.min(run[k], right); } }")
    i = s.index("    [1, 2, 3, 4, 5, 6].sort(function (p, s2) { return area[s2] - area[p]; }).slice(0, 4).forEach(function (r) {"); j = s.index("  function redraw(fine) {", i)
    s = s[:i] + """    [1, 2, 3, 4, 5, 6].sort(function (p, s2) { return area[s2] - area[p]; }).forEach(function (r) { if (!area[r]) return;
      [SHORT[r - 1], String(r)].some(function (text, digit) { var need = (ctx.measureText(text).width / 2 + 6 * DPR) / PX, b = -1, bs = -1;      /* a name wants a run of its ring as long as itself; a digit wants 7 px of its ring all round */
        for (k = 0; k < gw * gh; k++) if (g[k] === r && (digit ? dist[k] >= 7 * DPR / PX : run[k] >= need)) { var sc = Math.min(run[k], need + 4) + 0.3 * Math.min(dist[k], 6) - 0.03 * Math.abs((k % gw) - TOWN.x) - 0.01 * Math.floor(k / gw); if (sc > bs) { bs = sc; b = k; } }
        if (b < 0) return false;
        ctx.fillStyle = r <= 3 ? '#0b0b0b' : '#ffffff'; ctx.fillText(text, (b % gw + 0.5) * PX, (Math.floor(b / gw) + 0.5) * PX); state.labelled.push(text); return true; }); });
  }
""" + s[j:]
    # ---------------------------------------------------------------- one stroke, then back to looking; the last river undone
    s = rep(s, "      if (pts.length > 1) { state.rivers.push(pts); state.drawing = null; own(); all(false); return; }                 /* dragged: a river */",
               "      if (pts.length > 1) { state.rivers.push(pts); state.drawing = null; own(); all(false); done('That is a river, and the rings run out along it.'); return; }                 /* dragged: a river */")
    s = rep(s, "    if (down) { down = false; redraw(true); return; }\n    if (state.tool === 'look' && still)", "    if (down) { down = false; redraw(true); done(state.tool === 'sand' ? 'Sand laid. Press \\u201cLay sand\\u201d again to lay more.' : state.tool === 'rich' ? 'Rich soil laid. Press \\u201cLay rich soil\\u201d again to lay more.' : 'Soil put back where you rubbed. Press the button again for more.'); return; }\n    if (state.tool === 'look' && still)")
    s = rep(s, "if (r.length > 1) { state.rivers.push(r); own(); } } state.drawing = null; all(false); hint(); }", "if (r.length > 1) { state.rivers.push(r); own(); state.drawing = null; all(false); if (quiet) hint(); else done('That is a river, and the rings run out along it.'); return; } } state.drawing = null; all(false); hint(); }")
    s = rep(s, "  function endRiver() { if (state.drawing && state.drawing.length > 1)", "  function endRiver(quiet) { if (state.drawing && state.drawing.length > 1)")
    s = rep(s, "  var HINT = { look: function () { return ''; },", "  // One stroke of a finger, and it looks again: a thumb that lands on the map to scroll the page must not draw a second river or lay a streak of sand.\n  function done(said) { state.said = said; setTool('look', true); }\n  var HINT = { look: function () { return state.said || ''; },")
    s = rep(s, "  function setTool(name) { if (state.tool === 'river' && name !== 'river' && state.drawing) endRiver(); state.tool = name; tip.style.display = 'none';", "  function setTool(name, keep) { if (!keep) state.said = ''; if (state.tool === 'river' && name !== 'river' && state.drawing) endRiver(true); state.tool = name; tip.style.display = 'none';")      # a course left unfinished when another button is pressed is finished without a word
    s = rep(s, "  function story() { var his = state.preset === 'river', std = state.a === T.STANDARD.a && state.y === T.STANDARD.y, h = '', btn = document.getElementById('hisriver'), label = his ? 'Take his river away' : 'Put his river through the town';",
               "  function story() { var his = state.preset === 'river', std = state.a === T.STANDARD.a && state.y === T.STANDARD.y, h = '', btn = document.getElementById('hisriver'), label = his ? 'Take his river away' : state.preset === 'own' ? 'Start again with his river' : 'Put his river through the town';\n    document.getElementById('undorow').hidden = !(state.preset === 'own' && state.rivers.length > 0);")
    s = rep(s, "  document.getElementById('hisriver').onclick = function () { preset(state.preset === 'river' ? 'plain' : 'river'); };", "  document.getElementById('hisriver').onclick = function () { state.said = ''; preset(state.preset === 'river' ? 'plain' : 'river'); };\n  document.getElementById('undo').onclick = function () { var soil = false, k; for (k = 0; k < state.soil.length && !soil; k++) soil = state.soil[k] !== 0; state.rivers.pop(); state.drawing = null; state.said = ''; state.preset = state.rivers.length || soil ? 'own' : 'plain'; menu(); all(false); hint(); };")
    # ---------------------------------------------------------------- the sliders, the tables
    s = rep(s, "document.getElementById('a').oninput = function () { state.a = +this.value; redraw(false); chart(); tables(); outputs(); tell(); };", "document.getElementById('a').oninput = function () { state.a = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); };")
    s = rep(s, "document.getElementById('y').oninput = function () { state.y = +this.value; redraw(false); chart(); tables(); outputs(); tell(); };", "document.getElementById('y').oninput = function () { state.y = +this.value; redraw(false); chart(); tables(); outputs(); tell(); story(); };")
    s = rep(s, "rows.push([(k + 1) + ' ' + T.NAMES[k], r > x0 + 1e-9 ? x0.toFixed(1) : 'none', r > x0 + 1e-9 ? r.toFixed(1) : '']); x0 = r; });", "rows.push([(k + 1) + ' ' + PLAIN[k], r > x0 + 1e-9 ? x0.toFixed(1) : 'none', r > x0 + 1e-9 ? r.toFixed(1) : '']); x0 = r; });")
    s = rep(s, "table('By miles of carting: what rye is worth on the farm, and the rent of 100,000 square rods under each system, in Taler', ['miles', 'rye', 'Koppel', 'three fields'], rows2);", "table('By miles of carting: what a Scheffel of rye is worth on the farm, and what the land would pay under the careful farming and under the cheap, in Taler', ['miles', 'rye', 'careful', 'cheap'], rows2);")
    # ---------------------------------------------------------------- the second picture: names where no line passes
    i = s.index("    // A name on each line, clear of both lines."); j = s.index("    // the rings as a thin bar under the plot", i)
    s = s[:i] + r"""    // A name on each line, where neither line passes through it.  The lines fall to the right, so the room above a point of a line is to its right and the
    // room below it to its left.  Places are tried in turn for each name (above its line from several starting points; below it ending at several; beside its
    // lower end) and the first is taken through which no line runs, which lies inside the plot, and which is clear of the name already placed.
    var meas = document.createElement('canvas').getContext('2d'); meas.font = '12px system-ui, -apple-system, "Segoe UI", sans-serif';
    var R = { k: T.rentKoppel, d: T.rentDrei }, NAME = { k: 'the careful farming', d: 'the cheap farming' }, placed = [], perMile = (CH.w - CH.l - CH.r) / CH.xmax, raw = function (w, dd) { return R[w](T.price(dd, a), y); };
    function free(x0, x1, y0, y1) { var w, dd, v; if (x0 < CH.l || x1 > CH.w - 2 || y0 < 2 || y1 > CH.h - CH.b) return false;
      for (w in R) for (dd = Math.max(0, (x0 - 2 - CH.l) / perMile); dd <= Math.min(end, (x1 + 2 - CH.l) / perMile); dd += 0.25) { v = raw(w, dd); if (v >= bot && v <= top && Y(v) > y0 - 3 && Y(v) < y1 + 3) return false; }
      return !placed.some(function (q) { return x0 < q[1] + 6 && x1 > q[0] - 6 && y0 < q[3] + 2 && y1 > q[2] - 2; }); }
    function put(w) { var wl = meas.measureText(NAME[w]).width, tries = [], dd, v;
      [1.2, 6, 12, 18, 24, 30, 36].forEach(function (d0) { v = raw(w, d0); if (v >= bot && v <= top) tries.push([X(d0), Y(v) - 8, 'start']); });                    /* above its line, beginning there */
      [26, 20, 14, 32, 38, 44].forEach(function (d1) { v = raw(w, d1); if (v >= bot && v <= top) tries.push([X(d1), Y(v) + 16, 'end']); });                          /* below its line, ending there */
      for (dd = 0; dd <= end; dd += 0.25) if (raw(w, dd) < bot) { tries.push([X(dd) + 6, CH.h - CH.b - 6, 'start']); break; }                                           /* beside the place where it leaves the plot */
      tries.push([X(1.2), w === 'k' ? 14 : 30, 'start']);
      var pick = tries.filter(function (t) { var x0 = t[2] === 'start' ? t[0] : t[0] - wl; return free(x0, x0 + wl, t[1] - 11, t[1] + 3); })[0] || tries[tries.length - 1], px0 = pick[2] === 'start' ? pick[0] : pick[0] - wl;      /* if no place is free the last is taken all the same: a name is not left out */
      placed.push([px0, px0 + wl, pick[1] - 11, pick[1] + 3]); el('text', { x: pick[0], y: pick[1], 'text-anchor': pick[2], class: 'lab nm' }, NAME[w]); }
    put(raw('k', 1.2) >= raw('d', 1.2) ? 'k' : 'd'); put(raw('k', 1.2) >= raw('d', 1.2) ? 'd' : 'k');
""" + s[j:]
    s = rep(s, "    var ek = path(T.rentKoppel, 0, end, MUTED), ed = path(T.rentDrei, 0, end, MUTED);", "    path(T.rentKoppel, 0, end, MUTED); path(T.rentDrei, 0, end, MUTED);")
    s = rep(s, "[MUTED, 'either of them elsewhere']]", "[MUTED, 'either line where the other pays more, or where neither pays']]")
    s = rep(s, "  var state = { a: 1.5, y: 8, w: 0.1, rivers: [], soil: new Float32Array(W * H), drawing: null, stroke: null, probe: null, tool: 'look', preset: 'plain' };", "  var state = { a: 1.5, y: 8, w: 0.1, rivers: [], soil: new Float32Array(W * H), drawing: null, stroke: null, probe: null, tool: 'look', preset: 'plain', said: '' };")
    s = rep(s, "  function preset(name) { var p = PRESETS[name]; if (!p) return;", "  function preset(name) { var p = PRESETS[name]; if (!p) return; state.said = '';")
    s = rep(s, "chartBox: function () { return { w: CH.w, h: CH.h, l: CH.l, r: CH.r, narrow: CNARROW,", "chartBox: function () { return { w: CH.w, h: CH.h, l: CH.l, r: CH.r, t: CH.t, b: CH.b, narrow: CNARROW,")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage4.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 4,', len(s), 'characters')
if __name__ == '__main__':
    main()
