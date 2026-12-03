# revise_r.py: fix_rev3.py had put a double quote inside a double-quoted string (the run stopped with a syntax error)
s = open('revise_r.py', encoding='utf-8').read()
old = 'that a search for "105" gave'
assert s.count(old) == 1
s = s.replace(old, 'that a search for \\"105\\" gave')
old2 = "with `fix_rev.py`, `fix_rev2.py`, `fix_rev3.py`, which changed it"
assert s.count(old2) == 1
s = s.replace(old2, "with `fix_rev.py`, `fix_rev2.py`, `fix_rev3.py`, `fix_rev4.py`, which changed it")
old3 = "a first form of `agg4_r.py` cut one name of the list \"rows by rule\" (corrected, run again; no number of a check was touched)."
assert s.count(old3) == 1, 'old3'
s = s.replace(old3, old3[:-1] + "; and one run of `revise_r.py` stopped with a syntax error that `fix_rev3.py` had put into it (a quotation mark inside a string; corrected by `fix_rev4.py`, run again).")
open('revise_r.py', 'w', encoding='utf-8').write(s)
print('ok')
