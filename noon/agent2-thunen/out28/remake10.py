"""remake10.py -- the tenth stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage9.html.txt
to out28/page.src.stage10.html.txt.        python -I out28/remake10.py
From the reader's eighth visit (reader28/visit-8.md) and the referee's sixth report (referee28/sixth-report.md).
(With this stage go parts 9 and 10 of the change to core.js made by out28/core-crossings.py: a load lands on a river where it pays
at any distance, not only within a walk of three miles, and leaves it where it pays for an end or a bend further off than three
miles too.  The referee's sixth step showed the three-mile limit in print: another first decimal at 5 places of 300 and another
Taler at 53, beside a bend 3.6 miles from the next river.)
  1. The folded notes, shut: the length the page keeps is cut at once to the foot of the screen, so that a visitor who then flicks
     down cannot scroll into blank space (a visitor: "the page moves up about 100 px and stops with a blank band about 150 px tall
     under the last line"; the referee: 656, 728 and 824 px of blank at the foot until the visitor scrolls up).  What is left of it
     is given back as the visitor scrolls up, as in the ninth stage.  Nothing on the screen moves at either step.  (The ninth
     stage reckoned the foot of the screen from the top of the page's main part and forgot the 58 px that stand below that part;
     this stage's test found it: after a flick the page had moved by those 58 px.)
  2. In the third ring, ": 2.9 miles wide on his plain" is not said of a place reached by water (a visitor and the referee: such an
     answer ran over its room at every width; and beside a river the band is not 2.9 miles wide).  Measured again with these words
     (out28/room.out): at 360 px every answer on his river now has room; at 390 and 320 px a third-ring answer by water is still one
     line over (5.5 in 100 places on his river), and the room then grows by that line, once.  The rooms are left at seven, eight
     and nine lines: one more line everywhere would stand empty under most answers.
  3. One sentence more in the note on rivers, saying that the parts of a way by water add up to the miles of carting, "give or take
     the rounding" (the referee: of 2,086 answers by water, 60 add up to another last digit than the miles printed, the widest by
     0.057 mile; each part is the true one rounded, and I did not bend them to make the sum come out).
The arithmetic of the rings is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage9.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 9'
    # ---- 1. the folded notes, shut
    s = rep(s, "    // The room so kept is given back as the visitor scrolls up again: the page is never made shorter than the foot of the screen, so nothing on the screen moves.\n",
               "    // When they are shut the length so kept is cut at once to the foot of the screen (a visitor cannot then scroll down into blank space), and what\n"
               "    // is left of it is given back as the visitor scrolls up again: the page is never made shorter than the foot of the screen, so nothing on the screen moves.\n")
    s = rep(s, "    function trim() { if (d.open || !m.style.minHeight) return; var need = window.innerHeight - m.getBoundingClientRect().top; if (need < parseFloat(m.style.minHeight)) m.style.minHeight = Math.max(0, need) + 'px'; }\n",
               "    function trim() { if (d.open || !m.style.minHeight) return; var over = document.documentElement.scrollHeight - (window.scrollY + window.innerHeight), h = parseFloat(m.style.minHeight) - over;      /* over: how far the page runs on below the foot of the screen */\n"
               "      if (over > 0) m.style.minHeight = h > 0 ? h + 'px' : ''; }\n")
    s = rep(s, "    d.addEventListener('toggle', function () { if (d.open) keep(); }); window.addEventListener('resize', keep); window.addEventListener('scroll', trim, { passive: true }); })();\n",
               "    d.addEventListener('toggle', function () { if (d.open) keep(); else trim(); }); window.addEventListener('resize', keep); window.addEventListener('scroll', trim, { passive: true }); })();\n")
    # ---- 2. the third ring's width is not said of a place reached by water
    s = rep(s, "' His pictures give such a band to a third farming, with no fallow' + (own ? '.' : ': 2.9 miles wide on his plain.')", "' His pictures give such a band to a third farming, with no fallow' + (own || p.water ? '.' : ': 2.9 miles wide on his plain.')")
    # ---- 3. the parts add up, give or take the rounding
    s = rep(s, "so the rings run out along it, as in his second picture.</p>", "so the rings run out along it, as in his second picture.\n  For a place reached by water the answer gives the way in parts: the land, the water at its price and the land after add up to its miles of carting, give or take the rounding.</p>")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage10.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 10,', len(s), 'characters')
if __name__ == '__main__':
    main()
