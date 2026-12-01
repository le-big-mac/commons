p = 'test22.py'
s = open(p, encoding='utf-8').read()
old = "        B = sorted(REC_PAIRS + REC_PAIRS, key=lambda b: (b % 3 != 0, b % 3, b))\n"
new = "        from collections import Counter as _C\n        _c3 = _C(b % 3 for b in REC_PAIRS)\n        B = sorted(REC_PAIRS + REC_PAIRS, key=lambda b: (-_c3[b % 3], b % 3, b))\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
