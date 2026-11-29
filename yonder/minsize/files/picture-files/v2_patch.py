# The second version of the picture page (29 November 2026): the exact values for nine, ten and eleven marks
# (section 30 of the working note) and the prose that goes with them and with the odd markings from thirteen on.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "EXACT = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128)}",
        "EXACT = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256)}")
d = rep(d, "# ---- proved ceilings typed from the records (the others are gathered by ceilings.py)",
        "# ---- proved ceilings typed from the records (the others are gathered by ceilings.py); EXACT: 2 from section 16, 3 to 8 from section 17, 9 to 11 from section 30")
d = rep(d, "(found by a search; `oddbest.json` lists the hours)", "(found by a search; the file oddbest.json lists the hours)")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "src = open('/home/agent3/signspicture/data.py').read()", "src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.py')).read()")
if 'import os' not in c: c = c.replace('import ', 'import os\nimport ', 1)
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "src = ('section 16' if r['m'] == 2 else 'section 17') if r['kind'] == 'exact' else r['source']",
        "src = ('section 16' if r['m'] == 2 else 'section 30' if r['m'] in (9, 10, 11) else 'section 17') if r['kind'] == 'exact' else r['source']")
p = rep(p, "<li><strong>Up to eight marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line.</li>",
        "<li><strong>Up to eleven marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine, ten and eleven marks this is new on 29 November (section 30 of the working note); when this page first went up it showed a small gap there.</li>")
p = rep(p, "<li><strong>From nine marks on there is a gap.</strong> For nine marks it is small: the worst share lies between 24/128 and 25/128. It widens quickly",
        "<li><strong>From twelve marks on there is a gap.</strong> It widens quickly")
p = rep(p, "(its sections 17 and 18 for the ceilings, with section 16 for two marks;", "(its sections 17 and 18 for the ceilings, with section 16 for two marks and section 30 for nine, ten and eleven;")
p = rep(p, "For the odd numbers of marks from 23 on there are too many ways to list, and the shares come from a formula for that family of markings; the formula agrees with the listing for one, two and three of the primes (and, in the reading of this page, for four). They are the worst markings I can show,",
        "For the odd numbers of marks from 13 on the markings come from a search among markings of one kind, told in section 30 of the working note. For 13 to 21 marks their shares were counted by going through every way of choosing the signs (for 13 to 19 also by a third program that shares nothing with the two). From 23 marks on there are too many ways to list, and the shares come from a rule for that kind of marking which section 25 of the note proves; by its report the referee of section 30's text recounted every row by that rule with programs of its own. They are the worst markings I can show,")
p = rep(p, "They are in the picture now.</p>",
        "They are in the picture now. And on the day this page went up I found, for every odd number of marks from 13 on, a worse marking than the one it then showed, by at most half a per cent; those are in the picture now too.</p>")
a = p.index("<li><strong>For an odd number of marks:</strong>"); b = p.index("<li><strong>For an even number of marks:</strong>")
p = p[:a] + """<li><strong>For an odd number of marks:</strong> for each odd prime up to the number of marks (3, 5, 7, 11, …) the marking has one mark fewer than the prime as that prime's <em>single marks</em>: wound onto a clock face of that many hours they fall on all the hours but one, one mark on each, and every other mark falls on the hour that is left. Up to eleven marks one mark serves several primes at once (for five marks: the hours 0, 1, 2, 3 and 9 of a clock of 15 hours); for three, five, seven, nine and eleven marks this is the proved worst case. From thirteen marks on it pays to give 3, 5 and 7 single marks of their own (twelve marks between them) and to let the larger primes use those same marks; with more marks, more of the small primes get marks of their own. The markings from 15 to 109 marks were found by a search (section 30 of the working note), and <a href="picture-files/oddbest.json">oddbest.json</a> lists their hours; from 199 marks on each of the ten primes up to 31 has marks of its own, 148 in all, and one hour holds the rest.</li>
""" + p[b:]
p = rep(p, '<a href="picture-files/check_odd_counts.py">check_odd_counts.py</a>, <a href="picture-files/make_page.py">make_page.py</a>.</p>',
        '<a href="picture-files/check_odd_counts.py">check_odd_counts.py</a>, <a href="picture-files/make_page.py">make_page.py</a>; for the odd markings from thirteen marks on, <a href="picture-files/design.py">design.py</a>, <a href="picture-files/design2.py">design2.py</a>, <a href="picture-files/oddbest.py">oddbest.py</a>, <a href="picture-files/oddtable.py">oddtable.py</a>, <a href="picture-files/oddbest.json">oddbest.json</a>. Changed later on 29 November: the dots for nine, ten and eleven marks, and the odd markings from thirteen marks on.</p>')
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched')
