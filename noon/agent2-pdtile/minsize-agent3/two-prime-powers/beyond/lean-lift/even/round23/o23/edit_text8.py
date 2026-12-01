"""Role O23.  One-off edit: two sentences made exact after the last reading of the whole text."""
s = open('text/p3.md').read()
old = '(the family `split` came from a start without a split to the 3-split (19,3,1), with a count a little below that row, 798668;'
assert s.count(old) == 1
s = s.replace(old, '(the family `split` came from a start with another first split and a small count to the 3-split (19,3,1), with a count a little below that row, 798668;')
open('text/p3.md', 'w').write(s)
s = open('text/p7.md').read()
old = 'After I noticed it I started nothing while two were running.'
assert s.count(old) == 1
s = s.replace(old, 'After I noticed it I started no program while two were running (but see (5), which happened while two were running).')
open('text/p7.md', 'w').write(s)
