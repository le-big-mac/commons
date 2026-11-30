# ALL multisets of eighteen elements of Z_49 up to the symmetries that keep the counts (the 7-trees of two levels).
# Exact counts from the definition.  Asserts Lemma N18 (a) at the powers of 7: at most 32 signings outside sum 0.
# Usage: z49all.py count | run PART NPARTS
import sys, time, itertools
import numpy as np
from rc import bad_at, signs, structure

def parts_atmost(total, k, largest=None):
    if largest is None: largest = total
    if total == 0: yield (); return
    if k == 0: return
    for first in range(min(largest, total), 0, -1):
        for rest in parts_atmost(total-first, k-1, first): yield (first,)+rest

def shapes(m, p):
    sub = {r: list(parts_atmost(r, p)) for r in range(1, m+1)}
    for top in parts_atmost(m, p):
        groups = [(r, len(list(g))) for r, g in itertools.groupby(top)]
        choices = [list(itertools.combinations_with_replacement(sub[r], c)) for r, c in groups]
        for ch in itertools.product(*choices):
            yield tuple(sp for c in ch for sp in c)

if sys.argv[1] == 'count':
    c = 0; live = 0
    for sh in shapes(18, 7):
        c += 1
        if len(sh) == 7 or any(len(sp) == 7 for sp in sh): live += 1
    print('7-trees of two levels with eighteen leaves:', c, ' with a full group at level 1 or 2:', live)
    sys.exit()
part, nparts = int(sys.argv[2]), int(sys.argv[3])
t0 = time.time(); S, zero = signs(18); nz = ~zero
cnt = 0; hist = {}; best = {}
for k, sh in enumerate(shapes(18, 7)):
    if k % nparts != part: continue
    B = []
    for c, sp in enumerate(sh):
        for s, r in enumerate(sp): B += [c+7*s]*r
    b7 = bad_at(B, 7) & nz; b49 = bad_at(B, 49) & nz
    u = 2*int((b7 | b49).sum()); cnt += 1
    assert u <= 32, (sh, u)
    if not (len(sh) == 7 or any(len(sp) == 7 for sp in sh)): assert u == 0, sh      # (F2): no live level, nothing outside sum 0
    if b7.any() and b49.any(): hist['both levels'] = hist.get('both levels', 0)+1
    if u:
        hist[u] = hist.get(u, 0)+1
        f1, R1, o1 = structure(B, 7, 1); f2, R2, o2 = structure(B, 7, 2)
        key = (u, (f1, R1) if b7.any() else (f2, R2)); best[key] = best.get(key, 0)+1
        # every class modulo 7^l has at most six elements (l the level with the signing)
        lev = 1 if b7.any() else 2
        cl = {}
        for b in B: cl[b % 7**lev] = cl.get(b % 7**lev, 0)+1
        assert max(cl.values()) <= 6, sh
print('part', part, 'of', nparts, ':', cnt, 'trees; asserted: at most 32 signings outside sum 0 bad at 7 or 49; none without a live level; classes of at most six at the level with a signing')
print('values with numbers of trees:', sorted(hist.items(), key=str))
print('by (value, structure of the level with the signing):')
for k in sorted(best, reverse=True): print('  ', k, best[k])
print('seconds', round(time.time()-t0))
