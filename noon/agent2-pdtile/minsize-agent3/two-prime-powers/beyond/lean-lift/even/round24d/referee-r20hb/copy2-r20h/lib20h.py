"""R20h: the numbers of the texts and the bounds of result.md, for tab20h.py and the tests.  No output on import.
Cw(r, w): signings of r elements with sum w.  pure(s): equal sums, not 0, on classes of sizes s.  Q(s, a): R18b's Q(s, a).
bound(l, kind, sa): (bound for |S|, bound for Bad minus F_0 given (H), Z1, Z2, Z3) for a heavy list l and a placement."""
from math import comb, prod
from itertools import combinations_with_replacement
def Cw(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pure(s):
    return sum(prod(Cw(c, w) for c in s) for w in range(-max(s), max(s) + 1) if w != 0)
def Q(s, a):
    tot = 0
    for w in range(-24, 25):
        if w == 0: continue
        pr = prod(Cw(c, w) for t, c in enumerate(s) if t != a)
        tot += pr * (Cw(s[a] - 4, w + 2) + Cw(s[a] - 4, w - 2))
    return tot
T = 2 * comb(20, 11); TARGET = 3206110 - comb(24, 12)
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
       (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
P24 = {(6,6,4,4,4): 28872, (8,4,4,4,4): 28728, (10,4,4,4,2): 26880, (6,6,6,4,2): 27000, (8,6,4,4,2): 26880, (12,4,4,2,2): 25344,
       (10,6,4,2,2): 25200, (14,4,2,2,2): 24024, (16,2,2,2,2): 22880, (8,6,6,2,2): 25200, (8,8,4,2,2): 25088, (12,6,2,2,2): 23760, (10,8,2,2,2): 23520}
T24 = {(10,4,4,4,2): 864, (12,4,4,2,2): 1152, (10,6,4,2,2): 960, (14,4,2,2,2): 1536, (16,2,2,2,2): 2048, (12,6,2,2,2): 1280, (10,8,2,2,2): 1120}
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
       (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
P22 = {(6,4,4,4,4): 7692, (6,6,4,4,2): 7200, (8,4,4,4,2): 7168, (6,6,6,2,2): 6750, (8,6,4,2,2): 6720, (10,4,4,2,2): 6720,
       (12,4,2,2,2): 6336, (10,6,2,2,2): 6300, (8,8,2,2,2): 6272, (14,2,2,2,2): 6006}
SIX22 = [(6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]
A22 = 514; NH22 = 5174; NH24 = 17440; A24 = 2056
Z7 = 32872; Z7B = 32346; Z1 = 32428; Z2 = 31892; Z3 = 32178
ZALL = max(Z1, Z7B)
HEAVY24 = sorted((tuple(sorted(l, reverse=True)) for l in combinations_with_replacement(range(2, 18, 2), 5) if sum(l) == 24), key=lambda l: -N24[l])
HEAVY22 = [tuple(sorted(l, reverse=True)) for l in combinations_with_replacement(range(2, 16, 2), 5) if sum(l) == 22]
REST = {l: U22[l] - P22[l] for l in HEAVY22}
NOTHEAVY = T + 4 * Z7 + 8206 + NH24
def less(l, a, k):
    m = list(l); m[a] -= k; return tuple(sorted(m, reverse=True))
def bound(l, kind, sa=None):
    """l: a heavy list of twenty-four (sorted, largest first).  kind: 'in' (both pairs inside one class of sa elements; sa = 4:
    P u P' is that class), 'noncong' (P, P' not congruent as multisets modulo 5^i), 'same' (both pairs split in the same two classes).
    Returns (bound for |S|, bound for Bad minus F_0 given (H), Z1, Z2, Z3 and the texts)."""
    n = N24[l]
    if kind == 'in':
        a = l.index(sa); s = Q(l, a) + REST[less(l, a, 2)]
        z = ZALL
        if sa == 4 and l == (8,4,4,4,4): z = Z2
        if sa == 4 and l == (10,4,4,4,2): z = Z3
    elif kind == 'noncong': s = A22; z = ZALL
    elif kind == 'same': s = NH22; z = ZALL
    else: raise ValueError(kind)
    return s, T + 4 * z + s + n
