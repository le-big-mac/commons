# The picture page, ninth version, after the first reading of section 37 (30 November 2026): the words reader's findings 1
# and 21 and one sentence that it found left out.  Run once on make_page.py as v9_patch.py left it, then make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
# finding 1: the line that puts the two further texts together is planned in my brief and stated in each text
p = rep(p, "that these two together give the value is one line of my own.", "that these two together give the value is one line, planned in my brief and stated in each of the three texts.")
# finding 21: which sections the texts take; the heading and a sentence that the new dot had overtaken
p = rep(p, "The texts hold given the first and the third text of section 17 and texts of sections 30 to 34 and 36; and the authors' last replacements have not been read by the referees as made.</p>",
        "The first text, which states the value, holds given the first and the third text of section 17 and texts of sections 30 to 34 and 36; of the two further texts the one for all the other markings takes a text of section 35 as well; and the authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "<li><strong>Up to twenty marks the worst case is known exactly.</strong>", "<li><strong>Up to twenty-one marks the worst case is known exactly.</strong>")
p = rep(p, "up to 21 marks (odd) and 46 marks (even) they come from tables worked out for small numbers of marks, beyond that from sums that the general proofs give for every number of marks.",
        "where there is a gap, for even numbers of marks up to 46 they come from tables worked out for small numbers of marks; for larger even numbers, and for every odd number of marks from 23 on, from sums that the general proofs give for every number of marks.")
# left out: the accounting of section 17's third text has not been run again
p = rep(p, "it gave nothing below the ceilings shown here for 21 to 26 marks: section 36)", "it gave nothing below the ceilings that this page then showed for 21 to 26 marks: section 36; it has not been run again with the value for twenty-one put in)")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: make_page.py 5')
