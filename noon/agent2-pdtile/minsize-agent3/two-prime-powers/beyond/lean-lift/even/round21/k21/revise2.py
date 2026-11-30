"""Role K21.  Three wordings corrected in the revised result.md (on rereading, before anyone else has read it)."""
t = open('result.md').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)
rep('of the second (`report-referee-t21b.md`) its offers O1 and O2 and the lines that the same `grep` showed; of the third only the two lines that a `grep` for 248460, 247556 and "famil" showed.',
    'of the second (`report-referee-t21b.md`) its offers O1 and O2, and the lines that a `grep` for 248460, 247556 and "famil" showed; of the third only the two lines that the same `grep` showed.')
rep('nothing else, and nothing of its folder. Of the three reports on T21:', 'nothing else but the lines that a `grep` for "crude" showed, and nothing of its folder. Of the three reports on T21:')
rep('(6) with at most five single elements in the full group of 11 nothing is bad at 11 (Remark A′), and no signing', '(6) with at most five single elements in the full group of 11 the set Z_11 is empty (Remark A′), and no signing')
open('result.md', 'w').write(t); print('result.md: three wordings corrected')
