# ALL multisets of eighteen elements of Z_25 up to the symmetries that keep the counts (the counts at 5 and 25 depend only
# on the 5-tree: sizes of the classes modulo 5 and of their subclasses modulo 25).  Exact counts from the definition (rc.py).
# Asserts Lemma C18 (5) on every one of them, and the first tool's number for each level.
import sys, time, itertools
import numpy as np
from rc import bad_at, signs, structure
from tabs import tool1

def parts_atmost(total, k, largest=None):
    if largest is None: largest = total
    if total == 0: yield (); return
    if k == 0: return
    for first in range(min(largest, total), 0, -1):
        for rest in parts_atmost(total-first, k-1, first): yield (first,)+rest

def shapes(m):
    sub = {r: list(parts_atmost(r, 5)) for r in range(1, m+1)}
    for top in parts_atmost(m, 5):
        # classes of equal size: sub-partitions as a multiset
        groups = [(r, len(list(g))) for r, g in itertools.groupby(top)]
        choices = [list(itertools.combinations_with_replacement(sub[r], c)) for r, c in groups]
        for ch in itertools.product(*choices):
            yield tuple(sp for c in ch for sp in c)

HEAVY = {(4, 4, 4, 4, 2): 512, (6, 4, 4, 2, 2): 480, (6, 6, 2, 2, 2): 450, (8, 4, 2, 2, 2): 448, (10, 2, 2, 2, 2): 420}
t0 = time.time(); S, zero = signs(18)
cnt = 0; twolev = 0; mx = 0; hist = {}; exact_tool = 0; over256 = {}
mid = 0; midmax = 0
for sh in shapes(18):
    B = []
    for c, sp in enumerate(sh):
        for s, r in enumerate(sp): B += [c+5*s]*r
    assert len(B) == 18
    b5 = bad_at(B, 5) & ~zero; b25 = bad_at(B, 25) & ~zero
    n1 = 2*int(b5.sum()); n2 = 2*int(b25.sum()); u = 2*int((b5 | b25).sum())
    cnt += 1; mx = max(mx, u)
    assert u <= 512, (sh, u)
    f1, R1, o1 = structure(B, 5, 1); f2, R2, o2 = structure(B, 5, 2)
    t1 = tool1(f1, R1) if f1 else 0; t2 = tool1(f2, R2) if f2 else 0
    assert n1 <= t1 and n2 <= t2, (sh, n1, t1, n2, t2)
    if n1 == t1 and n1: exact_tool += 1
    if n1 and n2:
        twolev += 1
        assert f1 == ((10, 2, 2, 2, 2),) and R1 == 0, (sh, f1)
        assert u <= 452, (sh, u)
        # T: ten equal signs on the class of ten, opposite signs on each class of two
        Bm = np.array([b % 5 for b in B]); big = [k for k in range(18) if Bm[k] == max(set(Bm.tolist()), key=Bm.tolist().count)]
        ten = S[:, big]; inT = (np.abs(ten.sum(axis=1)) == 10)
        for r in set(Bm.tolist()):
            ix = [k for k in range(18) if Bm[k] == r]
            if len(ix) == 2: inT &= (S[:, ix].sum(axis=1) == 0)
        assert not (b25 & ~inT).any(), sh
    if u > 256:
        low = f1 if n1 else f2; Rl = R1 if n1 else R2
        assert Rl == 0 and len(low) == 1 and low[0] in HEAVY, (sh, u, low)
        over256[low[0]] = max(over256.get(low[0], 0), u)
        assert (n1 if n1 else n2) == HEAVY[low[0]], (sh, n1, n2)
    if 168 < u <= 256: mid += 1; midmax = max(midmax, u)
    hist[u] = hist.get(u, 0)+1
print('multisets of eighteen elements on Z_25, one for each 5-tree of two levels:', cnt)
print('largest number of signings outside sum 0 bad at 5 or 25:', mx)
print('with signings outside sum 0 at both levels:', twolev, '(asserted: (10,2,2,2,2) at level 1, at most 452, the signings of level 2 inside T)')
print('above 256, by the structure of the lowest level with a signing (largest value):', over256)
print('between 169 and 256:', mid, 'largest', midmax)
print('values above 150 with the number of trees:', sorted((k, v) for k, v in hist.items() if k > 150))
print('asserted for every tree: at most 512; each level at most its first-tool number; above 256 only the five structures, with exactly 512, 480, 450, 448, 420 at that level')
print('seconds', round(time.time()-t0))
