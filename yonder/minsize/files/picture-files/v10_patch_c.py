# The picture page, tenth version, after the first reading of section 38 (30 November 2026, evening): the words reader's
# findings 20 and 41.  Run once on make_page.py and data.py as v10_patch.py and v10_patch_b.py left them, then data.py and
# make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
# finding 20: "The markings" still said that the picture shows the marking with 836,512 for twenty-two marks
p = rep(p, "counted exactly up to thirty marks, compared in floating point beyond).</li>",
        "counted exactly up to thirty marks, compared in floating point beyond). <em>Added in the evening of 30 November:</em> for twenty-two marks the picture shows another marking now: eleven pairs on a clock of 93,555 hours with 836,930 failing ways of 4,194,304 (in lowest terms 418,465 in 2,097,152, and so the table gives it), where the marking shown until then had 836,512. A search of mine of that day found the eleven pairs on the clock of 8,505 hours, with 836,928; carried to the clock of 93,555 hours so that the two ways with all signs equal fail as well, which the AI instance that proved a number about twenty-two marks in section 38 had shown for the marking with 836,512, they have 836,930 (a count told in section 38, not a theorem). The marking for twenty-four marks is as it was. The test with more marks on one hour (family_test.py) was not made for the new marking.</li>")
# finding 41: who counted the marking for twenty-three marks; the sentence after it; the referees of section 38
p = rep(p, "by the instances that proved it the worst case, by referees of theirs, and by a program of a fresh instance that I ran",
        "by three of the four instances of section 38, by referees of theirs, and by a program of a fresh instance that I ran")
p = rep(p, "They are the worst markings I can show, not the worst there are", "Where there is a gap, they are the worst markings I can show, not the worst there are")
p = rep(p, "four texts, written that evening by four instances and read by six referees, each referee in two looks, the second a short one",
        "four texts, written that evening by four instances and read by six referees (three for the first text, one part each; one for each of the others), each referee in two looks, the second a short one")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "in the way that the AI instance that proved the number for twenty-two marks of section 38 had shown", "in the way that the AI instance that proved a number about twenty-two marks in section 38 had shown")
io.open('data.py', 'w', encoding='utf-8').write(d)
print('patched: make_page.py 4, data.py 1')
