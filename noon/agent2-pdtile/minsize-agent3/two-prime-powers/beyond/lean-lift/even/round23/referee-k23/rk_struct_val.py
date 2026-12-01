# Referee: the largest |Z_q^0| at the two structures of Proposition X (for the remark on the middle bound of Theorem 1).
from math import comb
from itertools import product
def N(f, s):
    if f < 0 or abs(s) > f or (f + s) % 2: return 0
    return comb(f, (f + s) // 2)
def F(pieces, placed, P):
    s = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for k, size in enumerate(pieces):
                free = size; tgt = v
                for t, p in enumerate(P):
                    if placed[p] == k: free -= p - 1; tgt += e[t]
                pr *= N(free, tgt)
            s += pr
    return s
def best(pieces):
    out = 0; arg = None
    for pl in product([None] + list(range(len(pieces))), repeat=3):
        placed = {p: x for p, x in zip((3, 5, 7), pl) if x is not None}
        if any(sum(p - 1 for p, x in placed.items() if x == k) > pieces[k] for k in range(len(pieces))): continue
        v = F(pieces, {}, ())
        for P in ((3, 5), (3, 7), (5, 7)):
            if all(p in placed for p in P): v += F(pieces, placed, P)
        if v > out: out, arg = v, pl
    return out, arg
print('13 at ((10,2,1^11); 0): the largest |Z_13^0| (pairwise disjoint) and a placement (S_3, S_5, S_7):', best([10, 2]))
print('11 at ((12,2,1^9); 0): the largest |Z_11| (pairwise disjoint) and a placement:', best([12, 2]))
print('11 at ((13,1^10); 0), 13 at ((11,1^12); 0):', best([13]), best([11]))
