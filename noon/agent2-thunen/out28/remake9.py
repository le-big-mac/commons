"""remake9.py -- the ninth stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage8.html.txt
to out28/page.src.stage9.html.txt.        python -I out28/remake9.py
From the reader's seventh visit (reader28/visit-7.md) and the referee's fifth report (referee28/fifth-report.md).
(With this stage go two more parts of the change to core.js made by out28/core-crossings.py, its parts 7 and 8: a load that changes
river leaves the first one where that pays, at the best point for every end and every bend of the other, which the referee's fifth
step asked for; and the landing is tried within the one settling of the nodes, not in rounds after it.)
  1. The parts of a way by water are given to a hundredth of a mile.  With one decimal each, "the whole sum as printed does not add
     up to the printed miles at one place in five" (the referee: 430 of 2,112 lines by 0.05 or more, 0.14 at the widest; a visitor
     met it at one place of nine).  The referee: "Two decimals on the land parts ... would end it."  The miles by water have two
     decimals as well, since at a half their price would otherwise carry an error of a fortieth of a mile into the sum.  Printed so,
     the parts add up to within 0.0125 mile of the miles of carting, whatever the water's price.
  2. Fewer words in the same answer: "of carting from the town: 2.06 by land to the water, 27.43 by water at a tenth, 10.03 more by
     land" where it said "by way of the water: 2.1 by land to reach it, ..." (a visitor: "drop 'by way of the water', which the parts
     already say"; the answer had outgrown its room by a line at each width).
  3. A last leg by land is named from a hundredth of a mile up (it was from a twentieth; the referee's broken copy that named it only
     from half a mile up passed the test, which had no place with a short last leg).
  4. "his own picture ends the gardens nine or ten miles down the river, and the page lets them run on" is said only on his own river
     (a visitor met it on a river of the visitor's own drawing, where his picture says nothing).
  5. The room kept for the answer on a phone: eight lines under 375 px (it was seven) and nine under 346 (it was eight); seven from
     375 up, as before.  A visitor found the room "a line short at each size" for an answer that gives a way by water in three parts.
     Measured with the new words (out28/room.js, out28/room.stage9.out: every one of the 9,600 cells of six maps, water at a tenth and at
     35%, at twelve widths): these rooms hold the answer at 87 in 100 places or more on every map (87.9 at the least, at 375 px) at 320, 345, 346, 360, 375, 390 and
     412 px; the answers of the third ring, which are two or three lines longer, are still given their room when they come.
  6. The folded notes, shut again, left a blank stretch at the foot of the page as long as the notes themselves (the referee's fifth
     report; the length is kept so that the line just pressed does not slide down the screen).  The blank is now given back as the
     visitor scrolls up again: the page is shortened only below the foot of the screen, so that nothing on the screen moves.
The arithmetic of the rings is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage8.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 8'
    # ---- 1, 2, 3. the parts of a way by water
    s = rep(s, "(p.water ? ' by way of the water: ' + p.land.toFixed(1) + ' by land to reach it, ' + p.wmiles.toFixed(1) + ' by water at ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + (p.more >= 0.05 ? ', ' + p.more.toFixed(1) + ' more by land' : '') + '; '",
               "(p.water ? ': ' + p.land.toFixed(2) + ' by land to the water, ' + p.wmiles.toFixed(2) + ' by water at ' + (state.w === 0.1 ? 'a tenth' : (state.w * 100).toFixed(0) + '%') + (p.more >= 0.005 ? ', ' + p.more.toFixed(2) + ' more by land' : '') + '; '")
    # ---- 4. the gardens' clause only on his river
    s = rep(s, "'By the river this is as near as the gardens beside the town' + (p.crow > 10 ? '; his own picture ends the gardens", "'By the river this is as near as the gardens beside the town' + (p.crow > 10 && state.preset === 'river' ? '; his own picture ends the gardens")
    # ---- 5. the room for the answer
    s = rep(s, "  @media (max-width: 345px) { #readout.asked { min-height: 11.2em; } }      /* eight lines on the narrowest phone */",
               "  @media (max-width: 374px) { #readout.asked { min-height: 11.2em; } }      /* eight lines on a phone narrower than 375 px: a way by water in three parts needs them there */\n"
               "  @media (max-width: 345px) { #readout.asked { min-height: 12.6em; } }      /* nine on the narrowest */")
    # ---- 6. the room kept when the folded notes are shut is given back as the visitor scrolls up
    s = rep(s, "    d.addEventListener('toggle', function () { if (d.open) keep(); }); window.addEventListener('resize', keep); })();\n",
               "    // The room so kept is given back as the visitor scrolls up again: the page is never made shorter than the foot of the screen, so nothing on the screen moves.\n"
               "    function trim() { if (d.open || !m.style.minHeight) return; var need = window.innerHeight - m.getBoundingClientRect().top; if (need < parseFloat(m.style.minHeight)) m.style.minHeight = Math.max(0, need) + 'px'; }\n"
               "    d.addEventListener('toggle', function () { if (d.open) keep(); }); window.addEventListener('resize', keep); window.addEventListener('scroll', trim, { passive: true }); })();\n")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage9.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 9,', len(s), 'characters')
if __name__ == '__main__':
    main()
