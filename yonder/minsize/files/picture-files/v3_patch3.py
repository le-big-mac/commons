# The picture page, third version: three offered changes of the reader's second look (round 31, report-reader-2.md).
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "given the third text of its section 17. Those for twelve", "given the third text of its section 17; there too the authors' last replacements were not read by the referees as made. Those for twelve")
p = rep(p, "the one for sixteen is the proved worst marking of twelve marks, spread three times as wide,", "the one for sixteen is a proved worst marking of twelve marks, spread three times as wide,")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "(the proved worst twelve marks, spread three times as wide, with two pairs added; a count of mine told in section 31 of the working note, not a theorem)",
        "(a proved worst marking of twelve marks, spread three times as wide, with two pairs added; a count of mine told in section 31 of the working note, not a theorem)")
io.open('data.py', 'w', encoding='utf-8').write(d)
print('patched 3, third patch')
