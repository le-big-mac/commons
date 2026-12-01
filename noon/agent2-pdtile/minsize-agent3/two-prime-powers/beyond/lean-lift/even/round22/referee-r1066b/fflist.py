# Referee's own list for Lemma S1066 (c): all triples of vectors (k_X, k_Y, k_Z), FF, NB(s).
import itertools, sys
from math import comb
from collections import defaultdict
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, parts - 1):
            yield (a,) + r
LISTS = [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)]
ORDERS = set()
for L in LISTS:
    ORDERS |= set(itertools.permutations(L))
# N22 Lemma N22 (b), as it stands in round23/n22/result.final.md (typed from the statement)
NB22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
        (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7144}
def NB(s):
    t = tuple(sorted(s, reverse=True))
    if all(v % 2 == 0 for v in t):
        return NB22[t], True
    return 7998, False
def FF(kx, ky, kz):
    tot = 0
    parts = {}
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(5):
                sm = 0
                for sg in range(-kx[c], kx[c] + 1):
                    sm += p(kx[c], sg) * p(ky[c], sg - 2*u) * p(kz[c], sg - 2*u2)
                prod *= sm
                if prod == 0: break
            parts[(u, u2)] = prod
            tot += prod
    return tot, parts
ntrip = 0
best = (-1, None)
bys = defaultdict(lambda: (-1, None))
bytot = (-1, None)
svecs = set()
mixed_nonzero = 0
maxFF_notheavy = (-1, None)
for kx in comps(10, 5):
    kys = [ky for ky in comps(6, 5) if tuple(a + b for a, b in zip(kx, ky)) in ORDERS]
    for ky in kys:
        for kz in kys:
            ntrip += 1
            ff, parts = FF(kx, ky, kz)
            if parts[(1, -1)] or parts[(-1, 1)]: mixed_nonzero += 1
            s = tuple(a + b + c for a, b, c in zip(kx, ky, kz))
            ss = tuple(sorted(s, reverse=True))
            svecs.add(ss)
            nb, heavy = NB(s)
            if ff > best[0]: best = (ff, (kx, ky, kz))
            if ff > bys[ss][0]: bys[ss] = (ff, (kx, ky, kz))
            if ff + 1408 + nb > bytot[0]: bytot = (ff + 1408 + nb, (kx, ky, kz, ff, nb))
            if not heavy and ff > maxFF_notheavy[0]: maxFF_notheavy = (ff, (kx, ky, kz))
print("triples:", ntrip, " different sorted s:", len(svecs), " ordered-s count not tracked")
print("largest FF:", best)
print("largest FF + 1408 + NB(s):", bytot)
print("triples with a nonzero term u != u':", mixed_nonzero)
print("largest FF with s not heavy:", maxFF_notheavy)
rows = sorted(bys.items(), key=lambda kv: -kv[1][0])
for ss, (ff, tr) in rows:
    nb, heavy = NB(ss)
    print(ss, "heavy" if heavy else "not heavy", "NB", nb, "max FF", ff, "at", tr, " FF+1408+NB =", ff + 1408 + nb, " FF+320+NB =", ff + 320 + nb)
others = [ff for ss, (ff, tr) in bys.items() if ss not in ((12,4,2,2,2), (14,2,2,2,2))]
print("largest FF outside (12,4,2,2,2), (14,2,2,2,2):", max(others))
assert ntrip == 28290, ntrip
assert best[0] == 1800
assert bys[(12,4,2,2,2)][0] == 1800 and bys[(14,2,2,2,2)][0] == 1772
assert max(others) <= 1000
assert bytot[0] == 10450
print("ASSERTED: 28290 triples; FF <= 1800; 1800 at (12,4,2,2,2); 1772 at (14,2,2,2,2); <= 1000 elsewhere; largest FF+1408+NB = 10450")
