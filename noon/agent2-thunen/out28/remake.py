"""remake.py -- the first stage of the Thünen page's remake for a visitor with a phone, after the plain reader's first full visit
(reader28/visit-1.md): the map on the first screen and under a thumb.  It makes page.src.html afresh from
out28/page.src.stage0.html.txt (the page as it stood) and keeps the result as out28/page.src.stage1.html.txt.
        python -I out28/remake.py
What a visitor met: controls in words nobody had explained, then the map; "A drag, quick or slow, or after a long press, leaves one
white dot"; "A thumb that lands on the map cannot scroll the page"; the answer to a tap 240 px below the map, under the legend.
  1. Order: two sentences, the map, the line that answers a tap, a button that puts his river through the town (with a sentence),
     the five things a finger can do as buttons (with a line that says how), the key, and only then the menu and the sliders.
  2. The map is drawn at the screen's own width and sharpness on a narrow screen (960 by 640 where there is room, as before).
  3. Looking: a tap is answered in the line directly under the map, and a finger moving up or down scrolls the page.
  4. A river is drawn by dragging, and is a river when the finger lifts.  Tapping its course point by point still works; the
     unfinished course is drawn broken, and a tap on its last point (or Enter) finishes it.
  5. "Take the rivers away" no longer leaves the menu naming a plate that is not shown; the table opens under its button, which
     says whether it shows or hides; the slider for water says when there is no river for it to act on.
The arithmetic (core.js) is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def cut(s, a, b):
    i = s.index(a); j = s.index(b, i); assert s.count(a) == 1, a[:60]; return i, j
def main():
    s = open(os.path.join(HERE, 'out28', 'page.src.stage0.html.txt'), encoding='utf-8').read()
    # ---------------------------------------------------------------- styles
    s = rep(s, "  canvas#map { display: block; width: 100%; height: auto; border-radius: 4px; touch-action: none; cursor: crosshair; }",
               "  canvas#map { display: block; width: 100%; height: auto; border-radius: 4px; touch-action: pan-y; cursor: crosshair; }      /* a finger that looks may scroll the page; one that draws may not (set by the script with the tool) */")
    s = rep(s, "  #readout { margin: 8px 0 0; min-height: 2.8em; color: var(--text-secondary); font-variant-numeric: tabular-nums; }",
               "  #readout { margin: 8px 0 10px; min-height: 2.8em; color: var(--text-secondary); font-variant-numeric: tabular-nums; }\n"
               "  @media (max-width: 760px) { #readout { min-height: 7em; } h1 { font-size: min(26px, 5.5vw); } }      /* room for five lines, so that what is under the line keeps its place */\n"
               "  .say { margin: 0 0 10px; color: var(--text-secondary); } .say:empty { display: none; }\n"
               "  #tools { gap: 6px 6px; } #tools button { padding: 5px 9px; } #hisrow { margin: 0 0 6px; }\n"
               "  @media (max-width: 480px) { .legend li { display: block; } .legend i { margin-right: 6px; vertical-align: -2px; } }")
    s = rep(s, "  .tables { display: none; } .tables.on { display: block; }", "  .tables { display: none; overflow-x: auto; } .tables.on { display: block; }")
    # ---------------------------------------------------------------- the page's order
    i, j = cut(s, '  <p class="sub">One great town in the middle of a level plain', '    <figure>\n      <figcaption><b>Why the rings fall where they do.</b>')
    s = s[:i] + """  <p class="sub" id="lead">One great town in the middle of a level plain, and nothing but carts to bring it its bread. What is grown where? J. H. von Thünen worked it out in a book of 1826, and this is his map: gardens nearest the town, then a ring of forest, then grain, then cattle.</p>
  <div class="viz-root">
    <figure id="mapfig">
      <canvas id="map" width="960" height="640" tabindex="0" role="img" aria-label="A map of the plain round the town, coloured by which of Thünen's six rings each place belongs to. Arrow keys move a pointer over it; what is at the pointer is read out below."></canvas>
      <div id="tip"></div>
      <p id="readout" role="status" aria-live="polite"></p>
      <div class="controls" id="hisrow"><button id="hisriver">Put his river through the town</button></div>
      <p class="say" id="story"></p>
      <div class="controls" id="tools" role="group" aria-label="What a finger or the pointer does on the map"><button data-tool="look" aria-pressed="true">Look</button><button data-tool="river" aria-pressed="false">Draw a river</button><button data-tool="sand" aria-pressed="false">Lay sand</button><button data-tool="rich" aria-pressed="false">Lay rich soil</button><button data-tool="mend" aria-pressed="false">Put the soil back</button></div>
      <p class="say" id="toolhint"></p>
      <ul class="legend" id="legend"></ul>
      <p class="say" id="mapnote">The map is 120 German miles across; the town is the white dot. Each ring is Thünen's, numbered from the town outward.</p>
      <div class="controls">
        <label>Begin from <select id="preset"><option value="plain">his first plate: the plain</option><option value="river">his second plate: a river through the town</option><option value="miss">a river that misses the town</option><option value="motley">a motley country</option></select></label>
        <label>Rye in the town <output id="o-a"></output><input id="a" type="range" min="0.6" max="1.5" step="0.05" value="1.5"></label>
        <label>The soil yields <output id="o-y"></output><input id="y" type="range" min="5" max="10" step="0.5" value="8"></label>
        <label>A mile by water costs <output id="o-w"></output><input id="w" type="range" min="0.05" max="0.5" step="0.05" value="0.1"></label>
        <button id="clear">Take the rivers away</button>
        <button id="tab" aria-pressed="false">Show the table</button>
      </div>
      <div class="tables" id="tables"></div>
    </figure>
""" + s[j:]
    s = rep(s, "      <ul class=\"legend\" id=\"legend2\"></ul>\n    </figure>\n    <div class=\"tables\" id=\"tables\"></div>\n  </div>", "      <ul class=\"legend\" id=\"legend2\"></ul>\n    </figure>\n  </div>")
    # ---------------------------------------------------------------- the map's size
    s = rep(s, "  var T = Thunen, W = 120, H = 80, PX = 8, TOWN = { x: 60, y: 40 };", "  var T = Thunen, W = 120, H = 80, PX = 8, DPR = 1, NARROW = false, TOWN = { x: 60, y: 40 };      /* PX: dots of the picture to a mile; DPR: dots to a pixel of the screen */")
    s = rep(s, "  function rgb(hex) {", """  // The picture's size.  Where the page has room it is 960 by 640, as it always was.  On a narrower screen it is drawn at the screen's own width
  // and sharpness, three wide to two high, in a whole number of blocks of 24 dots, so that the coarse and the fine drawing both divide it evenly.
  function fit() { var box = map.parentNode, cs = getComputedStyle(box), avail = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight), narrow = avail < 700, dpr = narrow ? Math.min(3, window.devicePixelRatio || 1) : 1;
    var wd = narrow ? Math.max(240, Math.floor(avail * dpr / 24) * 24) : 960, hd = wd * 2 / 3;
    if (wd === map.width && hd === map.height && dpr === DPR && narrow === NARROW) return false;
    DPR = dpr; NARROW = narrow; map.width = wd; map.height = hd; PX = wd / W; map.style.width = narrow ? (wd / dpr) + 'px' : ''; map.style.height = narrow ? (hd / dpr) + 'px' : ''; return true; }
  function rgb(hex) {""")
    # ---------------------------------------------------------------- the drawing, in dots
    s = rep(s, "    ctx.strokeStyle = MUTED; ctx.lineWidth = 1; ctx.beginPath();\n    for (j = 0; j < H; j++) for (i = 0; i < W; i++) { var s = state.soil[j * W + i];", "    ctx.strokeStyle = MUTED; ctx.lineWidth = DPR; ctx.beginPath();\n    for (j = 0; j < H; j++) for (i = 0; i < W; i++) { var s = state.soil[j * W + i];")
    s = rep(s, "    function line(pts, width, colour) { if (pts.length < 2) return; ctx.strokeStyle = colour; ctx.lineWidth = width; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath();",
               "    function line(pts, width, colour, broken) { if (pts.length < 2) return; ctx.strokeStyle = colour; ctx.lineWidth = width * DPR; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.setLineDash(broken ? [2 * DPR, 7 * DPR] : []); ctx.beginPath();")
    s = rep(s, "for (var n = 1; n < pts.length; n++) ctx.lineTo(pts[n][0] * PX, pts[n][1] * PX); ctx.stroke(); }\n    state.rivers.concat(state.drawing ? [state.drawing] : []).forEach(function (r) { line(r, 7, SURFACE); line(r, 3, INK); });\n    if (state.drawing) state.drawing.forEach(function (p) { ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(p[0] * PX, p[1] * PX, 4, 0, 7); ctx.fill(); });",
               "for (var n = 1; n < pts.length; n++) ctx.lineTo(pts[n][0] * PX, pts[n][1] * PX); ctx.stroke(); ctx.setLineDash([]); }\n    state.rivers.concat(state.stroke ? [state.stroke] : []).forEach(function (r) { line(r, 7, SURFACE); line(r, 3, INK); });\n    if (state.drawing) { line(state.drawing, 7, SURFACE); line(state.drawing, 3, INK, true); state.drawing.forEach(function (p) { ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(p[0] * PX, p[1] * PX, 4 * DPR, 0, 7); ctx.fill(); }); }      /* a course tapped point by point and not yet finished: a broken line */")
    s = rep(s, "ctx.arc(TOWN.x * PX, TOWN.y * PX, 8, 0, 7); ctx.fill(); ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(TOWN.x * PX, TOWN.y * PX, 6, 0, 7); ctx.fill();", "ctx.arc(TOWN.x * PX, TOWN.y * PX, 8 * DPR, 0, 7); ctx.fill(); ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(TOWN.x * PX, TOWN.y * PX, 6 * DPR, 0, 7); ctx.fill();")
    s = rep(s, "if (state.probe) { var p = state.probe; ctx.strokeStyle = INK; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(p.x * PX - 9, p.y * PX + 0.5); ctx.lineTo(p.x * PX + 9, p.y * PX + 0.5); ctx.moveTo(p.x * PX + 0.5, p.y * PX - 9); ctx.lineTo(p.x * PX + 0.5, p.y * PX + 9); ctx.stroke(); }",
               "if (state.probe) { var p = state.probe, arm = 9 * DPR; ctx.strokeStyle = INK; ctx.lineWidth = DPR; ctx.beginPath(); ctx.moveTo(p.x * PX - arm, p.y * PX + 0.5); ctx.lineTo(p.x * PX + arm, p.y * PX + 0.5); ctx.moveTo(p.x * PX + 0.5, p.y * PX - arm); ctx.lineTo(p.x * PX + 0.5, p.y * PX + arm); ctx.stroke(); }")
    s = rep(s, "    ctx.font = '600 13px system-ui, -apple-system, \"Segoe UI\", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; state.labelled = [];", "    ctx.font = '600 ' + (13 * DPR) + 'px system-ui, -apple-system, \"Segoe UI\", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; state.labelled = [];")
    s = rep(s, "var text = SHORT[r - 1], need = (ctx.measureText(text).width / 2 + 6) / PX, b = -1, bs = -1;", "var text = SHORT[r - 1], need = (ctx.measureText(text).width / 2 + 6 * DPR) / PX, b = -1, bs = -1;")
    s = rep(s, "  function all(fine) { build(); redraw(fine); chart(); tables(); outputs(); tell(); }", "  function all(fine) { fit(); build(); redraw(fine); chart(); tables(); outputs(); tell(); story(); }")
    # ---------------------------------------------------------------- the pointer and the fingers
    i, j = cut(s, "  function tell() { if (state.probe)", "  // ---- the controls ----")
    s = s[:i] + r"""  function tell() { if (state.probe) words(at(state.probe.x, state.probe.y), readout); else readout.textContent = (NARROW ? 'Tap' : 'Click') + ' a place on the map, and this line says what is grown there.'; }
  function place(ev) { var r = map.getBoundingClientRect(); return { x: (ev.clientX - r.left) / r.width * W, y: (ev.clientY - r.top) / r.height * H }; }
  function showTip(ev, p) { words(at(p.x, p.y), tip); tip.style.display = 'block'; var f = map.parentNode.getBoundingClientRect(), x = ev.clientX - f.left + 14, y = ev.clientY - f.top + 14; if (x + 260 > f.width) x -= 280; tip.style.left = x + 'px'; tip.style.top = y + 'px'; }

  // ---- the pointer and the fingers ----
  // Looking: a tap or a click puts the cross there and the line under the map answers; a mouse that only moves is answered as it goes.
  // A river: drag, and it is a river when the finger lifts.  A tap in that mode adds a point to a course (a broken line); a tap on the
  // course's last point, or Enter, finishes it.  Soil: rub.
  var down = false, stroke = null, press = null;
  function snap(p) { return [Math.max(0, Math.min(W, Math.round(p.x * 2) / 2)), Math.max(0, Math.min(H, Math.round(p.y * 2) / 2))]; }
  function brush(p) { var v = state.tool === 'sand' ? 4 : state.tool === 'rich' ? 10 : 0, R = 3.2, i, j, ch2 = false; for (j = Math.floor(p.y - R); j <= p.y + R; j++) for (i = Math.floor(p.x - R); i <= p.x + R; i++) if (i >= 0 && j >= 0 && i < W && j < H && Math.hypot(i + 0.5 - p.x, j + 0.5 - p.y) <= R && state.soil[j * W + i] !== v) { state.soil[j * W + i] = v; ch2 = true; } return ch2; }
  map.addEventListener('pointerdown', function (ev) { var p = place(ev); map.focus({ preventScroll: true }); press = { x: ev.clientX, y: ev.clientY, id: ev.pointerId };
    if (state.tool === 'river') { stroke = { pts: [snap(p)], id: ev.pointerId }; try { map.setPointerCapture(ev.pointerId); } catch (x) {} }
    else if (state.tool !== 'look') { down = true; try { map.setPointerCapture(ev.pointerId); } catch (x) {} if (brush(p)) { own(); redraw(false); } } });
  map.addEventListener('pointermove', function (ev) { var p = place(ev), q, l;
    if (stroke && stroke.id === ev.pointerId) { q = snap(p); l = stroke.pts[stroke.pts.length - 1]; if (Math.hypot(q[0] - l[0], q[1] - l[1]) >= 1.5) { stroke.pts.push(q); state.stroke = stroke.pts; paint(); } return; }
    if (down) { if (brush(p)) { own(); redraw(false); } return; }
    if (ev.pointerType === 'touch') return;                       /* a finger has no hovering: what it taps is answered under the map */
    if (state.tool === 'look' || state.tool === 'river') { showTip(ev, p); if (state.tool === 'look') { state.probe = p; paint(); tell(); } } });
  map.addEventListener('pointerup', function (ev) { var p = place(ev), still = press && press.id === ev.pointerId && Math.abs(ev.clientX - press.x) + Math.abs(ev.clientY - press.y) <= 6, l; press = null;
    if (stroke && stroke.id === ev.pointerId) { var pts = stroke.pts; stroke = null; state.stroke = null;
      if (pts.length > 1) { state.rivers.push(pts); state.drawing = null; own(); all(false); return; }                 /* dragged: a river */
      l = state.drawing && state.drawing[state.drawing.length - 1];                                                       /* tapped: a point of a course, or its end */
      if (l && Math.hypot(pts[0][0] - l[0], pts[0][1] - l[1]) <= 3) endRiver(); else { if (!state.drawing) state.drawing = []; state.drawing.push(pts[0]); paint(); hint(); }
      return; }
    if (down) { down = false; redraw(true); return; }
    if (state.tool === 'look' && still) { state.probe = p; paint(); tell(); } });
  map.addEventListener('pointercancel', function () { press = null; if (stroke) { stroke = null; state.stroke = null; paint(); } if (down) { down = false; redraw(true); } });      /* the browser took the touch for its own, to scroll the page */
  map.addEventListener('pointerleave', function () { tip.style.display = 'none'; });
  map.addEventListener('dblclick', function () { if (state.drawing) endRiver(); });
  function endRiver() { if (state.drawing && state.drawing.length > 1) { var r = state.drawing.filter(function (p, n, a2) { return n === 0 || p[0] !== a2[n - 1][0] || p[1] !== a2[n - 1][1]; }); if (r.length > 1) { state.rivers.push(r); own(); } } state.drawing = null; all(false); hint(); }
  map.addEventListener('keydown', function (ev) { var step = ev.shiftKey ? 5 : 1, p = state.probe || { x: TOWN.x, y: TOWN.y }, k = ev.key;
    tip.style.display = 'none';
    if (k === 'Enter' && state.drawing) { endRiver(); ev.preventDefault(); return; } if (k === 'Escape' && state.drawing) { state.drawing = null; paint(); hint(); return; }
    if (k === 'ArrowLeft') p.x -= step; else if (k === 'ArrowRight') p.x += step; else if (k === 'ArrowUp') p.y -= step; else if (k === 'ArrowDown') p.y += step; else return;
    p.x = Math.max(0, Math.min(W, p.x)); p.y = Math.max(0, Math.min(H, p.y)); state.probe = p; paint(); tell(); ev.preventDefault(); });
  window.addEventListener('resize', function () { if (fit()) all(true); });

  // ---- what a finger does: five buttons, and a line that says how ----
  var HINT = { look: function () { return ''; },
    river: function () { return state.drawing ? 'A course of ' + state.drawing.length + (state.drawing.length === 1 ? ' point' : ' points') + ', not yet a river: tap on along it, and tap its last point again to finish.' : 'Draw a river: drag ' + (NARROW ? 'a finger' : 'the pointer') + ' across the map. It is a river when you let go.'; },
    sand: function () { return 'Lay sand: rub the map. Sand is poor soil (4 Körner).'; }, rich: function () { return 'Lay rich soil: rub the map (10 Körner).'; }, mend: function () { return 'Rub the map to put its own soil back.'; } };
  function hint() { var h = HINT[state.tool](), el = document.getElementById('toolhint'); if (el.textContent !== h) el.textContent = h; }
  function setTool(name) { if (state.tool === 'river' && name !== 'river' && state.drawing) endRiver(); state.tool = name; tip.style.display = 'none';
    Array.prototype.forEach.call(document.querySelectorAll('#tools button'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-tool') === name)); });
    map.style.touchAction = name === 'look' ? 'pan-y' : 'none'; map.style.cursor = name === 'look' ? 'crosshair' : 'cell'; hint(); }
  Array.prototype.forEach.call(document.querySelectorAll('#tools button'), function (b) { b.addEventListener('click', function () { setTool(this.getAttribute('data-tool')); }); });

  // ---- which map is shown: one of the four the menu offers, or the visitor's own ----
  function own() { state.preset = 'own'; menu(); story(); }
  function menu() { var sel = document.getElementById('preset'), o = sel.querySelector('option[value=own]');
    if (state.preset === 'own' && !o) { o = document.createElement('option'); o.value = 'own'; o.textContent = 'a map of your own'; sel.appendChild(o); } else if (state.preset !== 'own' && o) sel.removeChild(o);
    if (sel.value !== state.preset) sel.value = state.preset; }
  // the sentence that goes with the button under the map: said only of the two maps that are his plates, drawn at his figures
  function story() { var his = state.preset === 'river', std = state.a === T.STANDARD.a && state.y === T.STANDARD.y, h = '', btn = document.getElementById('hisriver'), label = his ? 'Take his river away' : 'Put his river through the town';
    if (his && std) h = 'A mile by water costs ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + ' of a mile by cart, so the rings run out along the river. This is the second plate of his book.';
    else if (state.preset === 'plain' && std) h = 'A plain with no river: the first plate of his book.';
    if (document.getElementById('story').textContent !== h) document.getElementById('story').textContent = h; if (btn.textContent !== label) btn.textContent = label; }
  document.getElementById('hisriver').onclick = function () { preset(state.preset === 'river' ? 'plain' : 'river'); };

""" + s[j:]
    # ---------------------------------------------------------------- the controls
    s = rep(s, "document.getElementById('o-w').textContent = (state.w * 100).toFixed(0) + '% of a mile by land'; }", "document.getElementById('o-w').textContent = (state.w * 100).toFixed(0) + '% of a mile by land' + (state.rivers.length ? '' : ' (there is no river yet)'); }")
    s = rep(s, "  document.getElementById('tool').onchange = function () { state.tool = this.value; tip.style.display = 'none'; if (state.tool !== 'river' && state.drawing) endRiver(); map.style.cursor = state.tool === 'look' ? 'crosshair' : 'cell'; };\n", "")
    s = rep(s, "  document.getElementById('clear').onclick = function () { state.rivers = []; state.drawing = null; all(false); };", "  document.getElementById('clear').onclick = function () { var soil = false, k; for (k = 0; k < state.soil.length && !soil; k++) soil = state.soil[k] !== 0; state.rivers = []; state.drawing = null; state.preset = soil ? 'own' : 'plain'; menu(); all(false); hint(); };")
    s = rep(s, "this.setAttribute('aria-pressed', String(on)); document.getElementById('tables').className = 'tables' + (on ? ' on' : ''); };", "this.setAttribute('aria-pressed', String(on)); this.textContent = on ? 'Hide the table' : 'Show the table'; document.getElementById('tables').className = 'tables' + (on ? ' on' : ''); };")
    s = rep(s, "  function preset(name) { var p = PRESETS[name]; state.rivers = p.rivers.map(function (r) { return r.map(function (v) { return v.slice(); }); }); state.soil.fill(0); state.drawing = null;", "  function preset(name) { var p = PRESETS[name]; if (!p) return; state.rivers = p.rivers.map(function (r) { return r.map(function (v) { return v.slice(); }); }); state.soil.fill(0); state.drawing = null; state.preset = name; menu();")
    s = rep(s, "state.soil[j * W + i] = s[3]; }); all(true); }", "state.soil[j * W + i] = s[3]; }); all(true); hint(); }")
    s = rep(s, "  var state = { a: 1.5, y: 8, w: 0.1, rivers: [], soil: new Float32Array(W * H), drawing: null, probe: null, tool: 'look' };", "  var state = { a: 1.5, y: 8, w: 0.1, rivers: [], soil: new Float32Array(W * H), drawing: null, stroke: null, probe: null, tool: 'look', preset: 'plain' };")
    s = rep(s, "  window.__thunen = { state: state, at: at, preset: preset,", "  window.__thunen = { state: state, at: at, preset: preset, size: function () { return { W: map.width, H: map.height, dpr: DPR, narrow: NARROW, px: PX }; }, setTool: setTool,")
    s = rep(s, "  preset(q.preset || 'plain'); if (q.preset) document.getElementById('preset').value = q.preset;", "  setTool('look'); preset(PRESETS[q.preset] ? q.preset : 'plain');")
    open(os.path.join(HERE, 'page.src.html'), 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage1.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 1,', len(s), 'characters')
if __name__ == '__main__':
    main()
