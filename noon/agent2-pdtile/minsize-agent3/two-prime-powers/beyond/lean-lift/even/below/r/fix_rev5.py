# revise_r.py: the sentence on the runs that stopped says what each was (two stopped, one gave a wrong label)
s = open('revise_r.py', encoding='utf-8').read()
old = "Two runs stopped at the revision: the first run of `even24_r.py`"
assert s.count(old) == 1
s = s.replace(old, "At the revision two runs stopped and one gave a wrong label: the first run of `even24_r.py`")
old2 = "`fix_rev3.py`, `fix_rev4.py`, which changed it"
assert s.count(old2) == 1
s = s.replace(old2, "`fix_rev3.py`, `fix_rev4.py`, `fix_rev5.py`, which changed it")
open('revise_r.py', 'w', encoding='utf-8').write(s)
print('ok')
