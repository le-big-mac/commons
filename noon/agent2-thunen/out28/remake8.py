"""remake8.py -- the eighth stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage7.html.txt
to out28/page.src.stage8.html.txt.        python -I out28/remake8.py
From the reader's sixth visit (reader28/visit-6.md) and the referee's fourth report (referee28/last-report.md).
(With this stage go two more parts of the change to core.js made by out28/core-crossings.py: a load that leaves one river for
another lands on it where that pays, not on a node, which the referee's fourth step asked for; and the net remembers how many miles
of each way are by water and how many by land.)
  1. The whole sum of a way by water.  A visitor worked out five places on two crossing rivers by hand and the page agreed, but
     "the bracket names only the land at the far end; the 2.5 miles of land at the town's end are in the total but not in the
     words".  The answer now gives all three parts: the miles by land to reach the water, the miles by water and their price, and
     the miles by land after; a visitor can add them up.
  2. A tapped course that becomes a river because another button was pressed did so "without a word" (a visitor): the line says
     "Your course is now a river." before what it says of the thing chosen; if the thing chosen is Look, it says what it says of
     any river made.
  3. The folded notes.  Closing them made the page shorter than where the screen stood in it, and the line just pressed slid down
     the screen by 209, 108 and 47 px at the three widths (the referee): the page keeps the length it had with them open.  Their
     line looks like something to press (a visitor: without the triangle "I would have taken it for a sub-heading").  A fourth
     place is said: the cattle's 50 miles are scaled with the plain too (the referee: "every visitor who moves a slider meets it").
     And the clause that the first two rings keep their proportion is in the open again (a visitor).
The arithmetic of the rings is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage7.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 7'
    # ---- 1. the whole sum
    s = rep(s, "return { x: x, y: y, crow: wy.crow, eq: wy.eq, land: wy.land, water: wy.node !== 0 && wy.eq < wy.crow - 1e-9,", "return { x: x, y: y, crow: wy.crow, eq: wy.eq, land: wy.land, more: wy.more, wmiles: wy.water, water: wy.node !== 0 && wy.eq < wy.crow - 1e-9,")
    s = rep(s, "(p.water ? ' by way of the water (' + p.land.toFixed(1) + ' by land to reach it); ' + p.crow.toFixed(1) + ' as the crow flies. ' : '. '));",
               "(p.water ? ' by way of the water: ' + p.land.toFixed(1) + ' by land to reach it, ' + p.wmiles.toFixed(1) + ' by water at ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + (p.more >= 0.05 ? ', ' + p.more.toFixed(1) + ' more by land' : '') + '; ' + p.crow.toFixed(1) + ' as the crow flies. ' : '. '));")
    # ---- 2. a course made a river by another button
    s = rep(s, "own(); state.drawing = null; all(false); if (quiet) hint(); else done(RIVER()); return; } } state.drawing = null; all(false); hint(); }", "own(); state.drawing = null; all(false); if (quiet) hint(); else done(RIVER()); return true; } } state.drawing = null; all(false); hint(); return false; }")
    s = rep(s, "  function hint() { var h = HINT[state.tool](), el = document.getElementById('toolhint'); if (el.textContent !== h) el.textContent = h; }", "  var once = '';      /* said once, before what the line says of the thing chosen: that a course became a river when that thing was chosen */\n  function hint() { var h = once + HINT[state.tool](), el = document.getElementById('toolhint'); if (el.textContent !== h) el.textContent = h; }")
    s = rep(s, "  function setTool(name, keep) { if (!keep) state.said = ''; if (state.tool === 'river' && name !== 'river' && state.drawing) endRiver(true); state.tool = name; tip.style.display = 'none';",
               "  function setTool(name, keep) { var made = false; if (!keep) state.said = ''; if (state.tool === 'river' && name !== 'river' && state.drawing) made = endRiver(true);\n    once = made && name !== 'look' ? 'Your course is now a river. ' : ''; if (made && name === 'look') state.said = RIVER(); state.tool = name; tip.style.display = 'none';")
    # ---- 3. the folded notes
    s = rep(s, "and takes 7 miles for the forest by way of example.</p>", "and takes 7 miles for the forest by way of example.\n  The page keeps the two in that proportion to the ploughed plain when a slider changes it.</p>")
    s = rep(s, "    <summary>Three places where the page goes beyond his book</summary>\n    <p>The first two rings. The page keeps his 4 and 7 miles in the same proportion to the ploughed plain when a slider changes it. For a change of price that is his own rule;\n",
               "    <summary>Four places where the page goes beyond his book</summary>\n    <p>The first two rings. Keeping his 4 and 7 miles in proportion to the ploughed plain is his own rule for a change of price;\n")
    s = rep(s, "    <p>Sand. The page's sand is simply his soil at 4 Körner,", "    <p>The cattle. He takes the town to need cattle as far as 50 miles on his plain. The page keeps that too in proportion to the ploughed plain\n    when a slider changes it, which his book does not say.</p>\n    <p>Sand. The page's sand is simply his soil at 4 Körner,")
    s = rep(s, "details.note summary { cursor: pointer; color: #f0efec; padding: 4px 0; }", "details.note summary { cursor: pointer; color: #f0efec; padding: 6px 10px; border: 1px solid #45453f; border-radius: 5px; background: #1a1a19; width: fit-content; max-width: 100%; box-sizing: border-box; font: 14px/1.4 system-ui, -apple-system, 'Segoe UI', sans-serif; }")
    s = rep(s, "  window.addEventListener('resize', function () { if (fit()) { room = 0; readout.style.minHeight = ''; all(true); } });\n",
               "  window.addEventListener('resize', function () { if (fit()) { room = 0; readout.style.minHeight = ''; all(true); } });\n"
               "  // The notes that are folded away at the foot: when they are shut again the page keeps the length it had with them open, so that the line just\n"
               "  // pressed does not slide down the screen (a page shorter than where the screen stands in it is pulled down by the browser).\n"
               "  (function () { var d = document.querySelector('main details'), m = document.querySelector('main'); if (!d) return;\n"
               "    function keep() { m.style.minHeight = ''; if (d.open) m.style.minHeight = getComputedStyle(m).height; }\n"
               "    d.addEventListener('toggle', function () { if (d.open) keep(); }); window.addEventListener('resize', keep); })();\n")
    s = rep(s, "  <p class=\"note\">The book's numbers that this page reproduces, the other places where it goes beyond the book, and the things in his", "  <p class=\"note\">The book's numbers that this page reproduces, the other places where it goes beyond the book, and the things in his")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage8.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 8,', len(s), 'characters')
if __name__ == '__main__':
    main()
