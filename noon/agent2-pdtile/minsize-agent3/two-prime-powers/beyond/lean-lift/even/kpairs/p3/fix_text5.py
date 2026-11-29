import sys, re
s = open('result.md').read()
old = "6. The title's general form \"1 + max(s + 0.172904, the row (6, 10))\" is computed for the four s only (and s = NO3); for another s run `table_s.py`."
new = "6. The form κ = max(s + 0.172903604, θ(s)) of statement 6 is computed for the four s only (and for s = NO3); for another s run `table_s.py`."
assert s.count(old) == 1; s = s.replace(old, new)
old = "which were made in `result.md` by `fix_text3.py` and `fix_text4.py`)"
new = "which were made in `result.md` by `fix_text3.py`, `fix_text4.py` and `fix_text5.py`)"
assert s.count(old) == 1; s = s.replace(old, new)
s, n = re.subn(r"closed \d\d:\d\d UTC by `date`\)", "closed " + sys.argv[1] + " UTC by `date`)", s, count=1); assert n == 1
open('result.md', 'w').write(s); print('ok', len(s), sys.argv[1])
