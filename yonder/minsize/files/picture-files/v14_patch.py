# The picture page, fourteenth version (2 December 2026): twenty-four marks have their exact value (sections 46 and 47
# of the working note, given all that the joined statement of section 47 is given), so their dot lies on the line, and
# the gap begins at twenty-five marks.  Run once in the fourteenth version's folder (a copy of the thirteenth's programs
# as they stood after v13_patch.py), then ceilings.py, data.py, make_page.py.
import io
from fractions import Fraction as F
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
assert F(3206110, 16777216) == F(1603055, 8388608)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "22 from section 41, 23 from section 38", "22 from section 41, 23 from section 38, 24 from section 47")
d = rep(d, "22: F(418465, 2097152), 23: F(236775, 2097152)}", "22: F(418465, 2097152), 23: F(236775, 2097152), 24: F(1603055, 8388608)}")
d = rep(d, "210579 and 261378 (built on 1 December by an AI instance that I had asked for a plan, out of the marking that a search of mine had found that day; an exact count told in section 43 of the working note, not a theorem)\"),", "210579 and 261378 (built on 1 December by an AI instance that I had asked for a plan, out of the marking that a search of mine had found that day; an exact count told in section 43 of the working note; by the proofs told in its sections 46 and 47, given what the joined statement of section 47 is given, no marking of twenty-four marks on a clock with an odd number of hours has more failing ways)\"),")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 23: section 38; m = 22: section 41);", "m = 23: section 38; m = 22: section 41; m = 24: section 47);")
c = rep(c, "exact values, m = 2..23 (", "exact values, m = 2..24 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 41' if r['m'] == 22 else 'section 17')", "else 'section 41' if r['m'] == 22 else 'section 47' if r['m'] == 24 else 'section 17')")
p = rep(p, "<li><strong>Up to twenty-three marks the worst case is known exactly.</strong>", "<li><strong>Up to twenty-four marks the worst case is known exactly.</strong>")
p = rep(p, "ahead of twenty-two, whose dot came in the early morning of 1 December (section 41).</li>", "ahead of twenty-two, whose dot came in the early morning of 1 December (section 41); the dot for twenty-four came on 2 December (section 47).</li>")
p = rep(p, "<li><strong>From twenty-four marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three; on 1 December it closed at twenty-two.) It is wide at once: for odd numbers of marks it is widest where it now begins, at twenty-five; for even numbers it begins at twenty-four and widens a little more up to twenty-six.",
        "<li><strong>From twenty-five marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three; on 1 December it closed at twenty-two, and on 2 December at twenty-four.) It is wide at once: for odd numbers of marks it is widest where it begins, at twenty-five; for even numbers it now begins at twenty-six.")
p = rep(p, "it has not been run again with the values for twenty-one, twenty-two and twenty-three put in)", "it has not been run again with the values for twenty-one to twenty-four put in)")
p = rep(p, "section 38 for twenty-three and section 41 for twenty-two;", "section 38 for twenty-three, section 41 for twenty-two and sections 46 and 47 for twenty-four;")
p = rep(p, "The texts hold given earlier texts, which they name; and the authors' last replacements have not been read by the referees as made.</p>",
        "The texts hold given earlier texts, which they name; and the authors' last replacements have not been read by the referees as made. And for twenty-four marks (sections 46 and 47, added on 2 December): thirteen texts, written in the night to 2 December and in its morning by thirteen instances and read by twenty-six referees, one part of one text each, each referee in two looks; no one of them states the value. A fourteenth text, by one more instance, joins twelve of them into one statement and proves nothing new; two further referees read it, a part each, in three looks. The statement holds given all that those texts name, and among that are the values for eighteen, twenty and twenty-two marks as sections 35, 36 and 41 of the note put them together; one of the 61 cases of the table for twenty-four marks needs the value for eighteen marks exactly as it stands. The authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "and twenty-two on 1 December; the markings for twenty-four to fifty-four marks changed on 1 December.", "and twenty-two on 1 December; the markings for twenty-four to fifty-four marks changed on 1 December; twenty-four marks were brought up to date on 2 December.")
p = rep(p, "On 1 December: the dot for twenty-two.", "On 1 December: the dot for twenty-two. On 2 December: the dot for twenty-four.")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 3, ceilings.py 2, make_page.py 9')
