# The picture page, eleventh version (1 December 2026): twenty-two marks have their exact value (section 41 of the
# working note), so their dot lies on the line, and the gap begins at twenty-four marks.  Run once in the eleventh
# version's folder (a copy of the tenth's programs as they stood after its three patches), then ceilings.py, data.py,
# make_page.py.
import io
from fractions import Fraction as F
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
assert F(836930, 4194304) == F(418465, 2097152)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "20 from section 36, 21 from section 37, 23 from section 38", "20 from section 36, 21 from section 37, 22 from section 41, 23 from section 38")
d = rep(d, "21: F(124231, 1048576), 23: F(236775, 2097152)}", "21: F(124231, 1048576), 22: F(418465, 2097152), 23: F(236775, 2097152)}")
d = rep(d, "had shown; a count told in section 38 of the working note, not a theorem)\"),", "had shown; a count told in section 38 of the working note; by the proofs told in its section 41 no marking of twenty-two marks on a clock with an odd number of hours has more failing ways)\"),")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 23: section 38);", "m = 23: section 38; m = 22: section 41);")
c = rep(c, "exact values, m = 2..21 and m = 23 (", "exact values, m = 2..23 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 38' if r['m'] == 23 else 'section 17')", "else 'section 38' if r['m'] == 23 else 'section 41' if r['m'] == 22 else 'section 17')")
p = rep(p, "<li><strong>Up to twenty-one marks, and for twenty-three, the worst case is known exactly.</strong>", "<li><strong>Up to twenty-three marks the worst case is known exactly.</strong>")
p = rep(p, "and in the evening of that day the dot for twenty-three (section 38), ahead of twenty-two, which stay open.</li>",
        "and in the evening of that day the dot for twenty-three (section 38), ahead of twenty-two, whose dot came in the early morning of 1 December (section 41).</li>")
p = rep(p, "<li><strong>At twenty-two marks, and from twenty-four marks on, there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three.) It is wide at once: for odd numbers of marks it is widest where it now begins, at twenty-five; for even numbers it begins at twenty-two and widens a little more up to twenty-six.",
        "<li><strong>From twenty-four marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three; on 1 December it closed at twenty-two.) It is wide at once: for odd numbers of marks it is widest where it now begins, at twenty-five; for even numbers it begins at twenty-four and widens a little more up to twenty-six.")
p = rep(p, "it has not been run again with the values for twenty-one and twenty-three put in)", "it has not been run again with the values for twenty-one, twenty-two and twenty-three put in)")
p = rep(p, "section 37 for twenty-one and section 38 for twenty-three;", "section 37 for twenty-one, section 38 for twenty-three and section 41 for twenty-two;")
p = rep(p, "The texts hold given the first and the third text of section 17 and texts of sections 30 to 37; and the authors' last replacements have not been read by the referees as made.</p>",
        "The texts hold given the first and the third text of section 17 and texts of sections 30 to 37; and the authors' last replacements have not been read by the referees as made. And for twenty-two marks (section 41, added on 1 December): ten texts, written in the early morning of that day by ten instances and read by twenty-two referees, one part of one text each, each referee in two looks, the second a short one. No one text states the value: one has a table of 52 cases with 46 of them settled, and six others settle one of the remaining cases each; in one of those the proved limit is exactly the count of the marking that the picture shows, with nothing to spare. The texts hold given earlier texts, which they name; and the authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "they have 836,930 (a count told in section 38, not a theorem).", "they have 836,930 (a count told in section 38; since 1 December it is the proved worst case, section 41).")
p = rep(p, "nineteen marks, and later eighteen, twenty, twenty-one and twenty-three, brought up to date on 30 November.", "nineteen marks, and later eighteen, twenty, twenty-one and twenty-three, brought up to date on 30 November, and twenty-two on 1 December.")
p = rep(p, "and in the evening the dot for twenty-three, with a new marking for twenty-two.</p>", "and in the evening the dot for twenty-three, with a new marking for twenty-two. On 1 December: the dot for twenty-two.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 3, ceilings.py 2, make_page.py 10')
