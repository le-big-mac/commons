# The picture page, sixth version: two additions of my own after the first reading of section 34 (the reader of the words,
# its offered finding 28: the paragraph on the markings stopped at seventeen marks, and so did the dated list of changes).
# Run once, after the reader's own three replacements are made, then make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "and the two single marks of 3 must not both be among the five marks that fall together for 13; with more marks,",
        "and the two single marks of 3 must not both be among the five marks that fall together for 13; for nineteen marks it is the proved worst case as well (section 34; added 30 November), and there the proof asks that the single marks of 11 and of 13 keep clear of those of 3 and of 5, and that the one mark that falls together with those six for 13 be a single mark of 11; with more marks,")
p = rep(p, "And in the evening of that day: the dots for sixteen and seventeen marks, with new markings for eighteen to twenty-four.</p>",
        "And in the evening of that day: the dots for sixteen and seventeen marks, with new markings for eighteen to twenty-four. On 30 November: the dot for nineteen marks.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 2 (after the first reading)')
