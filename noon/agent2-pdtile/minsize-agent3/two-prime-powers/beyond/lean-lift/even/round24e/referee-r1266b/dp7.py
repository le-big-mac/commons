# What a level of 7 can add: signings of S_X bad at 3*7 with sigma_X(c) - sigma_Y(c) = sigma_X(c) - sigma_Z(c) = +-2 in all seven
# classes (count FF7, the formula of FF with seven classes), beside the signings of N'(B) with seven equal sums +-2 (N7).
from math import comb
from functools import lru_cache
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def g(a, b, c): return sum(p(a, s) * p(b, s - 2) * p(c, s - 2) for s in range(-12, 13))
def n7(t): return p(t, 2)
@lru_cache(None)
def best(k, a, b, c, mode):
    # k classes left; a, b, c elements of X, Y, Z left; returns the largest product(s)
    if k == 0: return (1, 1) if (a, b, c) == (0, 0, 0) else None
    out = None
    for x in range(a + 1):
        for y in range(b + 1):
            for z in range(c + 1):
                gg = g(x, y, z); nn = n7(x + y + z)
                r = best(k - 1, a - x, b - y, c - z, mode)
                if r is None: continue
                cand = (gg * r[0], nn * r[1])
                val = cand[0] if mode == 'ff' else cand[0] + cand[1]
                if out is None or val > (out[0] if mode == 'ff' else out[0] + out[1]): out = cand
    return out
r = best(7, 12, 6, 6, 'ff'); print("seven classes: largest FF7 = 2 x %d = %d (with N7 = 2 x %d there)" % (r[0], 2 * r[0], r[1]))
r = best(7, 12, 6, 6, 'sum'); print("seven classes: largest FF7 + N7 found by this greedy sum = 2 x (%d + %d) = %d" % (r[0], r[1], 2 * (r[0] + r[1])))
# exact maximum of FF7 + N7 over all placements: enumerate the vectors class by class with both products as state
from itertools import product
states = {(12, 6, 6): {(1, 1)}}
for k in range(7):
    new = {}
    for (a, b, c), prods in states.items():
        for x in range(a + 1):
            for y in range(b + 1):
                for z in range(c + 1):
                    gg = g(x, y, z); nn = n7(x + y + z)
                    if gg == 0 and nn == 0: continue
                    key = (a - x, b - y, c - z)
                    s = new.setdefault(key, set())
                    for (f, m) in prods: s.add((f * gg, m * nn))
    # keep only pairs that are not dominated
    states = {}
    for key, s in new.items():
        keep = []
        for f, m in sorted(s, reverse=True):
            if not keep or m > keep[-1][1]: keep.append((f, m))
        states[key] = set(keep)
fin = states.get((0, 0, 0), set())
bst = max(fin, key=lambda t: t[0] + t[1])
print("seven classes, exact: largest FF7 + N7 = 2 x (%d + %d) = %d; the pair (4,4,4,4,4,2,2) of the multiset of Remark B has 2048 + 32 = 2080" % (bst[0], bst[1], 2 * (bst[0] + bst[1])))
print("   all undominated pairs (2 FF7, 2 N7):", sorted((2 * f, 2 * m) for f, m in fin))
