# The picture page, fourth version: the prose (section 32 of the working note: fourteen and fifteen marks exact).
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "<li><strong>Up to thirteen marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine to thirteen marks this is new on 29 November (sections 30 and 31 of the working note);",
        "<li><strong>Up to fifteen marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. For nine to fifteen marks this is new on 29 November (sections 30, 31 and 32 of the working note);")
p = rep(p, "<li><strong>From fourteen marks on there is a gap.</strong>", "<li><strong>From sixteen marks on there is a gap.</strong>")
p = rep(p, "with section 16 for two marks, section 30 for nine, ten and eleven and section 31 for twelve and thirteen;", "with section 16 for two marks, section 30 for nine, ten and eleven, section 31 for twelve and thirteen and section 32 for fourteen and fifteen;")
p = rep(p, "and the replacements that the two authors made after their referees' second looks have not been read by the referees as made.</p>",
        "and the replacements that the two authors made after their referees' second looks have not been read by the referees as made. The same holds for fourteen and fifteen marks (section 32): one text each, written and refereed on 29 November, holding given the third text of section 17 and texts of sections 30 and 31, with last replacements that the referees have not read as made.</p>")
p = rep(p, "for 13 marks the marking is now the proved worst case, section 31);", "for 13 and for 15 marks the markings are now proved worst cases, sections 31 and 32);")
p = rep(p, "Both were in the picture until section 31 of the working note brought worse ones.", "Both were in the picture until section 31 of the working note brought worse ones; and the one that section 31 brought for 14 marks gave way in turn to the marking of section 32, which is proved worst.")
p = rep(p, "to let the larger primes use those same marks: for thirteen marks that is the proved worst case (section 31);", "to let the larger primes use those same marks: for thirteen and for fifteen marks that is the proved worst case (sections 31 and 32);")
p = rep(p, "(they are now the proved worst cases: sections 30 and 31); the one for fourteen is the proved worst marking of ten marks, renumbered and spread three times as wide, with two pairs of marks added (from a text of section 31, where it is a count and not a theorem); the one for sixteen",
        "(they are now the proved worst cases: sections 30 and 31); the one for fourteen is seven pairs of marks on a clock of 945 hours, found by a search and proved worst in section 32 (it has 4,046 failing ways of 16,384; the marking that section 31 had brought has 4,038); the one for sixteen")
p = rep(p, "Changed again that day: the dots for twelve and thirteen marks, and the markings for fourteen and sixteen.</p>", "Changed again that day: the dots for twelve and thirteen marks, and the markings for fourteen and sixteen. And once more that day: the dots for fourteen and fifteen marks, with a new marking for fourteen.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 4, the prose')
