# Referee: how large can S_Y be among the triples of vectors with both unions large?  FY = the number of signings for which
# (eps|X, -eps|Y) and (eps|Y, -eps|Z) both have five equal class sums +-2 (Y u Z an order of (4,2,2,2,2)); held against 4*n_XY.
import itertools
from math import comb
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, parts - 1): yield (a,) + r
ORD16 = set()
for L in [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)]: ORD16 |= set(itertools.permutations(L))
ORD12 = set(itertools.permutations((4,2,2,2,2)))
N5 = {(4,4,4,2,2): 128, (6,4,2,2,2): 120, (8,2,2,2,2): 112}
best = (-1, None); cnt = 0; bestratio = (0, None)
for kx in comps(10, 5):
    kys = [ky for ky in comps(6, 5) if tuple(a + b for a, b in zip(kx, ky)) in ORD16]
    for ky in kys:
        for kz in kys:
            if tuple(a + b for a, b in zip(ky, kz)) not in ORD12: continue
            cnt += 1
            tot = 0
            for u in (1, -1):
                for w in (1, -1):
                    prod = 1
                    for c in range(5):
                        prod *= sum(p(ky[c], sg) * p(kx[c], sg + 2*u) * p(kz[c], sg - 2*w) for sg in range(-ky[c], ky[c] + 1))
                    tot += prod
            if tot > best[0]: best = (tot, (kx, ky, kz))
print("triples with both unions large and Y u Z an order of (4,2,2,2,2):", cnt, "; largest FY:", best)
