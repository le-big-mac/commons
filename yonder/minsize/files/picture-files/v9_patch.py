# The picture page, ninth version (30 November 2026, afternoon): twenty-one marks have their exact value (section 37 of the
# working note), so their dot lies on the line, and the gap between the ceiling and the worst marking found begins at
# twenty-two marks.  Run once in the ninth version's folder (a copy of the eighth's programs), then ceilings.py, data.py,
# make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "19 from section 34, 18 from section 35, 20 from section 36", "19 from section 34, 18 from section 35, 20 from section 36, 21 from section 37")
d = rep(d, "20: F(109595, 524288)}", "20: F(109595, 524288), 21: F(124231, 1048576)}")
a = "    if m == 15:\n"
new21 = "    if m == 21:\n        return (None, '21 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are); by the proof told in section 37 of the working note no marking of twenty-one marks on a clock with an odd number of hours has more failing ways' % format(L, ','))\n"
d = rep(d, a, new21 + a)
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 18: section 35; m = 20: section 36);", "m = 18: section 35; m = 20: section 36; m = 21: section 37);")
c = rep(c, "exact values, m = 2..20 (", "exact values, m = 2..21 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 36' if r['m'] == 20 else 'section 17')", "else 'section 36' if r['m'] == 20 else 'section 37' if r['m'] == 21 else 'section 17')")
p = rep(p, "those for nineteen, for eighteen and for twenty marks came on 30 November, in that order (sections 34, 35 and 36).</li>",
        "those for nineteen, for eighteen, for twenty and for twenty-one marks came on 30 November, in that order (sections 34 to 37).</li>")
p = rep(p, "<li><strong>From twenty-one marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty.) It is wide at once: for odd numbers of marks it is widest where it begins, at twenty-one; for even numbers it begins at twenty-two and widens a little more up to twenty-six.",
        "<li><strong>From twenty-two marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one.) It is wide at once: for odd numbers of marks it is widest where it begins, at twenty-three; for even numbers it begins at twenty-two and widens a little more up to twenty-six.")
p = rep(p, "section 35 for eighteen and section 36 for twenty;", "section 35 for eighteen, section 36 for twenty and section 37 for twenty-one;")
p = rep(p, "and the authors' last replacements have not been read by the referees as made, except the places that a third look took in.</p>",
        "and the authors' last replacements have not been read by the referees as made, except the places that a third look took in. And for twenty-one marks (section 37, added in the afternoon of 30 November): one text, written and refereed that afternoon, each part of it read by one referee in two looks, two of the three in a very short third; and, on a second road, two further texts, written at the same time by two further instances, one for the markings built like the worst ones and one for all the others, each read by one referee in two looks; that these two together give the value is one line of my own. The texts hold given the first and the third text of section 17 and texts of sections 30 to 34 and 36; and the authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "and since 30 November the marking for 19 marks too, section 34)", "and since 30 November the markings for 19 and for 21 marks too, sections 34 and 37)")
p = rep(p, "and that the one mark that falls together with those six for 13 be a single mark of 11;",
        "and that the one mark that falls together with those six for 13 be a single mark of 11; for twenty-one marks it is the proved worst case too (section 37; added in the afternoon of 30 November), and there the proof asks for all seven primes from 3 to 19, that the single marks of 11 and of 13 keep clear of those of 3 and of 5, that the three marks that fall together with those six for 13 be single marks of 11, and that none of the five marks that fall together with those six for 11 be among the three that fall together for 19;")
p = rep(p, "nineteen marks, and later eighteen and twenty, brought up to date on 30 November.", "nineteen marks, and later eighteen, twenty and twenty-one, brought up to date on 30 November.")
p = rep(p, "and later still the dot for twenty, with new markings for twenty-two and twenty-four.</p>", "and later still the dot for twenty, with new markings for twenty-two and twenty-four; and in the afternoon the dot for twenty-one.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 3, ceilings.py 2, make_page.py 9')
