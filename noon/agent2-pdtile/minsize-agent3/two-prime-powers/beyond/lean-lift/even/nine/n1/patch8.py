s = open('part4567.md').read()
old = "For the split (8,2,2) the pieces of the Lemma T road add up to exactly the\n  conjectured value: 56/2048 (three equal sums ±2)"
assert s.count(old) == 1
s = s.replace(old, "For the split (8,2,2) the pieces of the Lemma T road that I can count are\n  56/2048 (three equal sums ±2)")
old = "`patch5.py`, `patch6.py`, `mk12.py`)"
assert s.count(old) == 1
s = s.replace(old, "`patch5.py`, `patch6.py`, `patch7.py`, `patch8.py`, `mk12.py`)")
open('part4567.md', 'w').write(s); print('ok')
