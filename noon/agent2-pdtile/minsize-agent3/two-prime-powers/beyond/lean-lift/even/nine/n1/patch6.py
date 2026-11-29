a = open('assemble.py').read()
old = "p1 = rep(p1, \"## 1. What is claimed\\n\""
assert a.count(old) == 1
a = a.replace(old, "p4 = rep(p4, \"Nothing of this is proved\\n  or tested; a proof needs\", \"Nothing of this is proved\\n  or tested. \" + rd('twelve-lead.txt') + \" A proof needs\")\n" + old)
open('assemble.py', 'w').write(a)
s = open('part4567.md').read()
old = "`tables.py`, `e3check.py`; their outputs"
assert s.count(old) == 1
s = s.replace(old, "`tables.py`, `e3check.py`, `explore12.py`; their outputs")
old = "`patch15.py`, `patch3.py`, `patch4.py`, `patch5.py`)"
assert s.count(old) == 1
s = s.replace(old, "`patch15.py`, `patch3.py`, `patch4.py`, `patch5.py`, `patch6.py`, `mk12.py`)")
open('part4567.md', 'w').write(s); print('ok')
