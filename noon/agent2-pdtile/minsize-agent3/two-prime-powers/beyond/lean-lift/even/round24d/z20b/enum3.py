"""Z20b, a step of proof (Statement 7 (b) and (b')): the enumeration of Z20's `iitab.py` (Proposition 5 there), read again with three
sets X of differences that a pair of classes NOT of the kind E may have:
   X = {}        (Z2: no signing of N' of a union is outside the kind E),
   X = {10,-10}  (Z3, the class of ten is (2,2,2,2,2) or (5,5) with (1^5),(1^5) above level i: ten equal signs),
   X = {2,-2}    (Z3, the class of ten is (6,1,1,1,1) above level i),
a difference in X being allowed only for a union of at least ten elements (the union must hold the class of ten).
Class sums a_t (|a_t| <= k_t, a_t even), not all equal, a_1+a_2+a_3 != 0; every difference a_s - a_t is 0, or in X, or
in SE(k_s+k_t) (the sums of the kind E: none up to 12 elements, +-14 for 14, +-14,+-4 for 16, +-14,+-4,+-18,+-6 for 18).
A pair is of the kind E exactly if its difference is in SE.  Count as in iitab.py: order the three pairs; the signings
whose FIRST pair of the kind E is (s,t) are given by eta_st (at most EPS(k_s+k_t) signings) and by c on the third class.
The least total over the six orders is printed.  Added after the reports (referee z20bb's change 3): the column 'at most
one difference in X' (a signing of Y_E has at most one pair that is not of the kind E), and the triples of sums that have
a pair of the kind E and exactly one difference in X.  Written from the docstring of iitab.py; the code below is my own."""
from itertools import permutations
from math import comb
def SE(n):
    return frozenset() if n <= 12 else frozenset({14, -14}) if n == 14 else frozenset({14, -14, 4, -4}) if n == 16 else frozenset({14, -14, 4, -4, 18, -18, 6, -6})
def EPS(n):
    return 0 if n <= 12 else 2 if n == 14 else 8 if n == 16 else 32
def triples(k, X, atmost=3):
    out = []
    for a in range(-k[0], k[0] + 1, 2):
        for b in range(-k[1], k[1] + 1, 2):
            for c in range(-k[2], k[2] + 1, 2):
                t = (a, b, c)
                if a == b == c or a + b + c == 0: continue
                ok = True
                for s in range(3):
                    for u in range(s + 1, 3):
                        d = t[s] - t[u]; n = k[s] + k[u]
                        if not (d == 0 or d in SE(n) or (d in X and n >= 10)): ok = False
                nx = sum(1 for s in range(3) for u in range(s + 1, 3) if t[s] != t[u] and t[s] - t[u] not in SE(k[s] + k[u]))
                if ok and nx <= atmost: out.append(t)
    return out
def bound(k, X, atmost=3):
    T = triples(k, X, atmost); pairs = [(0, 1), (0, 2), (1, 2)]; best = None
    for order in permutations(pairs):
        total = 0
        for idx, (s, u) in enumerate(order):
            r = 3 - s - u; n = k[s] + k[u]; per = {}
            for t in T:
                if t[s] - t[u] not in SE(n): continue
                if any(t[p] - t[q] in SE(k[p] + k[q]) for (p, q) in order[:idx]): continue
                per[(t[s], t[u])] = per.get((t[s], t[u]), 0) + comb(k[r], (k[r] + t[r]) // 2)
            total += EPS(n) * max(per.values(), default=0)
        best = total if best is None else min(best, total)
    return best
ROWS = [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]
if __name__ == '__main__':
    Z20 = {(16, 2, 2): 64, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8, (8, 8, 4): 0, (8, 6, 6): 2}
    print('3-split | X = {} | X = {+-10} | X = {+-2} | X = {+-10,+-2} | X = {+-10,+-2}, at most one difference in X | Z20 (iitab.out; typed here)')
    BOTH = frozenset((10, -10, 2, -2))
    for k in ROWS:
        v = [bound(k, frozenset(X)) for X in ((), (10, -10), (2, -2), (10, -10, 2, -2))] + [bound(k, BOTH, 1)]
        print(k, '|', ' | '.join(map(str, v)), '|', Z20[k])
        assert v[0] <= v[1] and v[0] <= v[2] and v[4] <= v[3]
        assert v[1] == Z20[k]
    assert [bound(k, BOTH, 1) for k in ROWS] == [64, 48, 30, 48, 0, 8, 0, 2]
    for k in ROWS:
        mixed = [t for t in triples(k, BOTH, 1) if any(t[s] - t[u] in SE(k[s] + k[u]) for s in range(3) for u in range(s + 1, 3))
                 and any(t[s] != t[u] and t[s] - t[u] not in SE(k[s] + k[u]) for s in range(3) for u in range(s + 1, 3))]
        print(k, 'triples of sums with a pair of the kind E and exactly one difference in X:', mixed)
    print('(6,6,4): triples with X = {}:', triples((6, 6, 4), frozenset()))
