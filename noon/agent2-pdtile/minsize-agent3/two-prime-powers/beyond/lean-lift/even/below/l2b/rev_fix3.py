# rev_fix3.py -- the list of the revision's files in revise_l2b.py made whole
p = 'revise_l2b.py'
s = open(p).read()
a = "`rev_look.py`, `rev_look2.py`, `rev_look3.py` (look-ups in the final texts),"
b = "`rev_look.py`, `rev_look2.py`, `rev_look3.py`, `rev_look4.py` (look-ups in the final texts),"
c = "every replacement asserted to match once, every quotation to stand in its file);"
d = "every replacement asserted to match once, every quotation to stand in its file; `rev_fix1.py`, `rev_fix2.py`, `rev_fix3.py` changed it, the second after my reading of the revised text in place);"
assert s.count(a) == 1 and s.count(c) == 1
open(p, 'w').write(s.replace(a, b).replace(c, d))
print('fixed')
