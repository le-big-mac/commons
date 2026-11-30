# Fact E directly: a signing of an even number r <= 12 of elements that is bad at some e prime to 15 has sum 0.
# (i) ALL 7-trees of two levels with r leaves (all multisets of Z_49 up to symmetry), r = 2, 4, ..., 12; r = 14 to see that it fails there.
# (ii) ALL multisets of twelve elements of Z_11 and Z_13 up to symmetry (partitions), and twelve elements on Z_77, Z_539, Z_847, Z_1001, Z_143:
#      built (eleven classes modulo 11 occupied) and random.   Usage: facte.py SEED SECONDS
import sys, time, random, itertools
import numpy as np
from rc import bad_at, signs, divisors, crt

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

def outside(B, n):
    S, zero = signs(len(B)); tot = np.zeros(S.shape[0], dtype=bool)
    for d in divisors(n):
        if d > 1: tot |= bad_at(B, d)
    return 2*int((tot & ~zero).sum())

seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
for r in (2, 4, 6, 8, 10, 12, 14):
    c = 0; mx = 0
    for sh in shapes(r, 7):
        B = []
        for cl, sp in enumerate(sh):
            for s, a in enumerate(sp): B += [cl+7*s]*a
        u = outside(B, 49); c += 1; mx = max(mx, u)
        if r <= 12: assert u == 0, (r, sh, u)
    print('Z_49, %d elements: %d trees of two levels; largest number of signings outside sum 0 bad at 7 or 49: %d' % (r, c, mx), '(asserted 0)' if r <= 12 else '(Fact E does not hold for fourteen)')
for p in (11, 13):
    c = 0
    for part in parts_atmost(12, p):
        B = [cl for cl, a in enumerate(part) for _ in range(a)]
        assert outside(B, p) == 0, (p, part); c += 1
    print('Z_%d, twelve elements: %d partitions (all multisets up to symmetry), asserted 0' % (p, c))
kinds = {}; nb = 0
while time.time()-t0 < limit:
    mods = rng.choice([[7, 11], [49, 11], [7, 121], [7, 11, 13], [11, 13], [7, 11], [7, 11], [49, 11]])
    kind = rng.choice(['2,1^10', '1^11+1', 'random', '2,1^10 made', '1^11+1 made', 'r10'])
    r = 12
    if kind == 'r10': r = 10
    res = []
    for m in mods:
        if m in (11, 121):
            if kind.startswith('2,1^10'): col = list(range(11))+[rng.randrange(11)]
            elif kind.startswith('1^11'): col = list(range(11))+[rng.randrange(11)]
            else: col = [rng.randrange(11) for _ in range(r)]
            if m == 121:
                hi = [0]*r if rng.random() < 0.5 else [rng.randrange(11) for _ in range(r)]
                if kind.startswith('1^11'): hi = [0]*11+[1+rng.randrange(10)]   # the twelfth element outside the group of level 2
                col = [a+11*b for a, b in zip(col, hi)] if kind.startswith('1^11') else [b+11*a for a, b in zip(col, hi)]
            res.append(col[:r])
        elif m in (7, 49):
            if 'made' in kind:
                # ten or eleven single elements with one residue, the others chosen
                col = [0]*r
                for j in rng.sample(range(r), rng.choice([1, 2, 3, 6, 7])): col[j] = rng.randrange(m)
            else: col = [rng.randrange(m) if rng.random() < 0.7 else 0 for _ in range(r)]
            res.append(col)
        else:
            res.append([rng.randrange(m) if rng.random() < 0.5 else 0 for _ in range(r)])
    n = 1
    for m in mods: n *= m
    B = [crt([col[e] for col in res], mods) for e in range(r)]
    u = outside(B, n)
    assert u == 0, (B, n, u)
    nb += 1; kinds[kind] = kinds.get(kind, 0)+1
print('built and random multisets of ten or twelve elements on moduli with 7, 11, 13 (49, 121):', nb, 'by kind', kinds, '; asserted: no signing outside sum 0 is bad at any divisor > 1')
print('seconds', round(time.time()-t0))
