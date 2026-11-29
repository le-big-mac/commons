# The picture page, fifth version: prose changed after the reading of section 33 by the reader of the words (its
# findings 20 and 30).  Run once in the fifth version's folder, then data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "The largest ones here are the sixteen and the twenty-four marks of section 21 of the working note.",
        "The largest ones here are the twenty-four marks of section 21 of the working note, which the rows from twenty-six marks on use (the sixteen marks of section 21, which this page showed with more marks on one hour for eighteen to twenty-four marks, gave way on 29 November to the markings told below).")
p = rep(p, "and to let the larger primes use those same marks: for thirteen, fifteen and seventeen marks that is the proved worst case (sections 31, 32 and 33);",
        "and to let the larger primes use those same marks: for thirteen and fifteen marks that is the proved worst case (sections 31 and 32), and for seventeen it is too, with two things more that the proof asks (section 33): the single marks of 11 must keep clear of those of 3 and of 5, and the two single marks of 3 must not both be among the five marks that fall together for 13;")
p = rep(p, "For ten to twenty-four marks the worst markings found are not of this family, though from fourteen marks on they are pairs of marks too.",
        "For ten to twenty-four marks the worst markings found are not laid out by this rule: they come from searches (from fourteen marks on they are pairs of marks too, and for twenty-two and twenty-four one hour again holds four and six marks).")
p = rep(p, "<li><strong>From eighteen marks on there is a gap.</strong> It widens quickly up to 21 marks (odd) and 26 marks (even), and narrows slowly after that.",
        "<li><strong>From eighteen marks on there is a gap.</strong> It is wide at once, widens a little more up to 21 marks (odd) and 26 marks (even), and narrows slowly after that.")
p = rep(p, "And for sixteen and seventeen marks (section 33): one text each, written and refereed in the evening of 29 November,",
        "And for sixteen and seventeen marks (section 33): one text each, written and refereed in the evening of 29 November, each part of each text read by one referee,")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "(a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note, not a theorem)",
        "(a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, changed by me to take any number of marks and run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note, not a theorem)")
io.open('data.py', 'w', encoding='utf-8').write(d)
print('patched 6, the prose after the reading')
