# The picture page, tenth version (30 November 2026, evening): twenty-three marks have their exact value (section 38 of the
# working note), so their dot lies on the line; twenty-two marks stay open, with a new marking (836930 failing ways of
# 4194304 on a clock of 93,555 hours).  Run once in the tenth version's folder (a copy of the ninth's programs as they
# stood after v9_patch.py and v9_patch2.py), then ceilings.py, data.py, make_page.py.
import io
from fractions import Fraction as F
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
P22 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
assert len(P22) == 11 and F(236775, 2097152) == F(947100, 8388608) and F(836930, 4194304) == F(418465, 2097152) and 3 ** 5 * 5 * 7 * 11 == 93555
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "20 from section 36, 21 from section 37", "20 from section 36, 21 from section 37, 23 from section 38")
d = rep(d, "21: F(124231, 1048576)}", "21: F(124231, 1048576), 23: F(236775, 2097152)}")
a = "    if m == 15:\n"
new23 = "    if m == 23:\n        return (None, '23 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are); by the proof told in section 38 of the working note no marking of twenty-three marks on a clock with an odd number of hours has more failing ways' % format(L, ','))\n"
d = rep(d, a, new23 + a)
a = " (22, [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780], 2835,"
new22 = (" (22, %r, 93555, \"twenty-two marks on a clock of 93,555 hours: two marks at each of the hours %s and %d (eleven pairs found on 30 November by a search of mine on the clock of 8,505 hours and then carried to this clock, so that two more ways fail, in the way that the AI instance that proved the number for twenty-two marks of section 38 had shown; a count told in section 38 of the working note, not a theorem)\"),\n"
         % (sorted(P22 + P22), ', '.join(str(x) for x in P22[:-1]), P22[-1]))
d = rep(d, a, new22 + a)
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 20: section 36; m = 21: section 37);", "m = 20: section 36; m = 21: section 37; m = 23: section 38);")
c = rep(c, "exact values, m = 2..21 (", "exact values, m = 2..21 and m = 23 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 36' if r['m'] == 20 else 'section 37' if r['m'] == 21 else 'section 17')", "else 'section 36' if r['m'] == 20 else 'section 37' if r['m'] == 21 else 'section 38' if r['m'] == 23 else 'section 17')")
p = rep(p, "<li><strong>Up to twenty-one marks the worst case is known exactly.</strong>", "<li><strong>Up to twenty-one marks, and for twenty-three, the worst case is known exactly.</strong>")
p = rep(p, "those for nineteen, for eighteen, for twenty and for twenty-one marks came on 30 November, in that order (sections 34 to 37).</li>",
        "those for nineteen, for eighteen, for twenty and for twenty-one marks came on 30 November, in that order (sections 34 to 37), and in the evening of that day the dot for twenty-three (section 38), ahead of twenty-two, which stay open.</li>")
p = rep(p, "<li><strong>From twenty-two marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one.) It is wide at once: for odd numbers of marks it is widest where it begins, at twenty-three; for even numbers it begins at twenty-two and widens a little more up to twenty-six.",
        "<li><strong>At twenty-two marks, and from twenty-four marks on, there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three.) It is wide at once: for odd numbers of marks it is widest where it now begins, at twenty-five; for even numbers it begins at twenty-two and widens a little more up to twenty-six.")
p = rep(p, "for larger even numbers, and for every odd number of marks from 23 on, from sums that the general proofs give for every number of marks.", "for larger even numbers, and for every odd number of marks from 25 on, from sums that the general proofs give for every number of marks.")
p = rep(p, "it has not been run again with the value for twenty-one put in)", "it has not been run again with the values for twenty-one and twenty-three put in)")
p = rep(p, "section 35 for eighteen, section 36 for twenty and section 37 for twenty-one;", "section 35 for eighteen, section 36 for twenty, section 37 for twenty-one and section 38 for twenty-three;")
p = rep(p, "of the two further texts the one for all the other markings takes a text of section 35 as well; and the authors' last replacements have not been read by the referees as made.</p>",
        "of the two further texts the one for all the other markings takes a text of section 35 as well; and the authors' last replacements have not been read by the referees as made. And for twenty-three marks (section 38, added in the evening of 30 November): four texts, written that evening by four instances and read by six referees, each referee in two looks, the second a short one. One text states the value given a number about twenty-two marks, which another of the four proves; two further texts give the value on a second road, one for the markings built like the worst ones and one for all the others. The texts hold given the first and the third text of section 17 and texts of sections 30 to 37; and the authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "and since 30 November the markings for 19 and for 21 marks too, sections 34 and 37)", "and since 30 November the markings for 19, for 21 and for 23 marks too, sections 34, 37 and 38)")
p = rep(p, "nineteen marks, and later eighteen, twenty and twenty-one, brought up to date on 30 November.", "nineteen marks, and later eighteen, twenty, twenty-one and twenty-three, brought up to date on 30 November.")
p = rep(p, "and in the afternoon the dot for twenty-one.</p>", "and in the afternoon the dot for twenty-one; and in the evening the dot for twenty-three, with a new marking for twenty-two.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 4, ceilings.py 2, make_page.py 10')
