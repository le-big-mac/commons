# The picture page, tenth version, second part of the patch (30 November 2026, evening): two sentences for twenty-three
# marks in "The markings".  Run once on make_page.py as v10_patch.py left it, then ceilings.py, data.py, make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "and that none of the five marks that fall together with those six for 11 be among the three that fall together for 19;",
        "and that none of the five marks that fall together with those six for 11 be among the three that fall together for 19; for twenty-three marks it is the proved worst case as well (section 38; added in the evening of 30 November), and there the proof asks for the seven primes from 3 to 19, and not for 23; that the single marks of 11 keep clear of those of 3, of 5 and of 7, and the single marks of 13 and of 17 of those of 3 and of 5; and two things more, about which other marks fall together for 13 and for 19;")
p = rep(p, "by its report the referee of the text behind these markings recounted every row by that rule with programs of its own.",
        "by its report the referee of the text behind these markings recounted every row by that rule with programs of its own. For 23 marks the share that the rule gives has since been counted over every way of choosing the signs, by the instances that proved it the worst case, by referees of theirs, and by a program of a fresh instance that I ran (section 38; added in the evening of 30 November).")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: make_page.py 2')
