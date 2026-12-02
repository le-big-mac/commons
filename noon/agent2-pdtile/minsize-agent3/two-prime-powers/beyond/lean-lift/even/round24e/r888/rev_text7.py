"""Role R888, revision: one quotation from R866 made exact (through the wrapper)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'part4.md').read()
old = 'and "the list of all 8010 triples of vectors (`caseiv.py`)".'
assert s.count(old) == 1
s = s.replace(old, 'and its statement (c) has "By the list of all 8010 triples of vectors (133 up to the order of the five classes; `caseiv.py`)".')
open(D + 'part4.md', 'w').write(s)
print('rev_text7: done')
