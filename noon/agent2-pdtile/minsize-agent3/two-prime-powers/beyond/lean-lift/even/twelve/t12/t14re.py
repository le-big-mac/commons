"""the first fourteen-element multiset of t14ex.py recounted by another path (all 16384 signings, each divisor of 135 by the
integer vectors of eng.redmat, as in t12test.py), with its 3-split, its structure at 5 and the counts by divisor"""
from fractions import Fraction as Fr
import numpy as np
from t12lib import *
A = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
def crt(a27, a5):
    for x in range(135):
        if x % 27 == a27 and x % 5 == a5: return x
B = [crt(3 * (a % 9), a % 5) for a in A] + [crt(1, 0)] * 2 + [crt(2, 0)] * 2
S = signs(14); Bm = np.array(B); al = np.zeros(1 << 14, dtype=bool); F0 = S.sum(1) == 0; by = []
for d, R, f in info(135):
    bd = ~np.any(S @ R[Bm % d], axis=1); al |= bd; by.append('%d: %d' % (d, int((bd & ~F0).sum())))
cnt, r = values(B, 135); a = int(al.sum())
print('3-split', split3(B, 135), '; first live level of 5:', [(i, [sorted(len(s) for s in g) for g in full]) for i, full, _ in live_levels(B, 135, 5)])
print('bad at d and outside "sum 0", by divisor d:', ', '.join(by))
print('SUMMARY: the multiset %s of fourteen elements on Z_135 has %d bad signings of 16384 (%s; %d beyond the %d whose signs add up to 0); eng.values gives %d: %s' % (sorted(B), a, Fr(a, 16384), a - int(F0.sum()), int(F0.sum()), cnt.get(0, 0), 'equal' if a == cnt.get(0, 0) else 'NOT EQUAL'))
