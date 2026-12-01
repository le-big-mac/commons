# The last step of the reader's argument, corrected: after a parting of an even class X (x elements) into parts a, b odd
# and c even, a later level can have bad signings only if EVERY class of odd size at that level parts into three odd
# parts.  Between such levels the odd classes may part in any way, so at such a level the part a is cut into some odd
# number r >= 1 of odd classes y_1..y_r (each >= 3) and even classes; its signings with all those classes balanced are
# at most  prod O1(y_i) * C0(a - sum y_i),  O1(y) = the largest E0 over the partings of y into three odd parts.
# The number of odd classes inside X at least triples at each such level, so for x <= 40 there are at most two such
# levels, and at the second both a and b hold at least three odd classes.
#   F1(a) = max over r >= 1,  F2(a) = max over r >= 3;   G(x) = max over a, b, c of C0(c) * (F1(a) F1(b) + F2(a) F2(b)).
# Printed against D(x), the one-at-a-time optimum of one class of x elements (tree_dp.py).
import math
from functools import lru_cache
from tree_dp import E0, C0, splits, best

@lru_cache(maxsize=None)
def O1(y):
    return max((E0(*sp) for sp in splits(y) if all(t % 2 for t in sp)), default=0)

@lru_cache(maxsize=None)
def H(t, r):
    # largest product of O1 over r odd classes (each >= 3) of total size t
    if r == 0:
        return 1 if t == 0 else 0
    return max((O1(y) * H(t - y, r - 1) for y in range(3, t - 3 * (r - 1) + 1, 2)), default=0)

def F(a, rmin):
    bestv = 0
    for r in range(rmin, a // 3 + 1, 2):
        for t in range(3 * r, a + 1, 2):
            bestv = max(bestv, H(t, r) * C0(a - t))
    return bestv

ok_all = True
print("O1(y) = C0(y - 1) for every odd y from 3 to 39:", all(O1(y) == C0(y - 1) for y in range(3, 40, 2)))
print("F1(a) = O1(a) for every odd a from 3 to 39:", all(F(a, 1) == O1(a) for a in range(3, 40, 2)))
for x in range(6, 41, 2):
    g = 0; arg = None
    for a in range(1, x, 2):
        for b in range(1, a + 1, 2):
            c = x - a - b
            if c < 0: continue
            val = C0(c) * (F(a, 1) * F(b, 1) + F(a, 3) * F(b, 3))
            if val > g: g, arg = val, (a, b, c)
    d = best((x,))[0]
    note = ""
    if x in (6, 8, 10):
        note = f"; the finer count is used here: half of G is {g // 2}, at most D: {g // 2 <= d}"
        ok = g // 2 <= d
    else:
        ok = g <= d
    ok_all = ok_all and ok
    print(f"MIXED2 x={x}: G={g} at (a, b, c)={arg}; D={d}; G<=D: {g <= d}{note}")
print("MIXED2 every size from 6 to 40 passes (G <= D from 12 on, G/2 <= D for 6, 8, 10):", ok_all)
