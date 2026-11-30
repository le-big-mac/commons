# The picture page, seventh version: one sentence of "What it rests on" reworded after the first reading of section 35
# (the reader of the words: "37 cases" was unexplained, three of the 34 settled cases are by a referee's arguments, and
# "they hold given" could be read of the referees).  Run once after v7_patch.py, then make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "the first settles all but three of 37 cases and the three others one case each, and that the four together give the value is one line of my own; each part of each text was read by one referee in two looks, they hold given the third text of section 17 and texts of sections 30 to 33, and the authors' last replacements have not been read by the referees as made.</p>",
        "the first settles all but three of the 37 ways in which eighteen marks can first part when the clock face is cut into thirds again and again (three of them by arguments that one of its referees drew), and the three others settle one way each; that the four together give the value is one line of my own. Each part of each text was read by one referee in two looks; the four texts hold given the third text of section 17 and texts of sections 30 to 33; and the authors' last replacements have not been read by the referees as made.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 1 (after the first reading of section 35)')
