# p2mono.py -- TEST of the fall of the family functions: for every heavy family and every m of a range,
# F(m + 2) <= F(m) (exact fractions; even m: the six even kinds; odd m: the five odd kinds, row and os).
# usage: p2mono.py which LO HI
import sys, time
from l2lib import *

which, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
T = load(which, maxsize=602)
t0 = time.time()
prev = {}
viol = 0; comps = 0; strict = 0
for m in range(lo, hi + 1):
    F = Fam(T, m)
    cur = {}
    if m % 2 == 0:
        for kind, par in families_even():
            cur[(kind, par)] = (getattr(F, kind)(*par),)
    else:
        for kind, par in families_odd():
            cur[(kind, par)] = getattr(F, kind)(*par)
    old = prev.get(m % 2)
    if old is not None:
        for key, vals in cur.items():
            for a, b in zip(old[key], vals):
                comps += 1
                if b > a:
                    viol += 1
                    print('RISES', m - 2, m, key)
                elif b < a:
                    strict += 1
    prev[m % 2] = cur
print('# p2mono: table %s; sizes %d to %d; comparisons F(m+2) <= F(m): %d; strictly smaller: %d; rises: %d; seconds %.1f'
      % (which, lo, hi, comps, strict, viol, time.time() - t0))
print('# RESULT:', 'no family function rises in a step of two' if viol == 0 else 'A FAMILY FUNCTION RISES')
