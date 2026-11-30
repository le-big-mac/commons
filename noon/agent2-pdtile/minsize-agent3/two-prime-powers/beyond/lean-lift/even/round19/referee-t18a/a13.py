# Lemma A13: thirteen elements at powers of 5: at most 252 signings, at most one level with a signing.
# ALL 5-trees of two levels with thirteen leaves (all multisets of Z_25 up to symmetry), and random trees of three and four levels.
import sys, time, random, itertools
import numpy as np
from rc import bad_at, signs, structure
from tabs import tool1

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

t0 = time.time(); c = 0; mx = 0; vals = {}; exact = {}
def check(B, a):
    global mx
    lev = [bad_at(B, 5**k) for k in range(1, a+1)]
    ns = [2*int(v.sum()) for v in lev]
    tot = np.zeros(lev[0].shape[0], dtype=bool)
    for v in lev: tot |= v
    u = 2*int(tot.sum()); mx = max(mx, u)
    assert u <= 252, (B, u)
    assert sum(1 for x in ns if x) <= 1, (B, ns)
    for k, x in enumerate(ns):
        if x:
            f, R, o = structure(B, 5, k+1)
            t = tool1(f, R, outside=False)
            assert x <= t, (B, k, x, t)
            if x == t: exact[(f, R)] = exact.get((f, R), 0)+1
    vals[u] = vals.get(u, 0)+1
for sh in shapes(13, 5):
    B = []
    for cl, sp in enumerate(sh):
        for s, r in enumerate(sp): B += [cl+5*s]*r
    check(B, 2); c += 1
print('Z_25, thirteen elements: all', c, '5-trees of two levels; asserted: at most 252 signings bad at 5 or 25, at most one level with a signing, each level at most its first-tool number; largest met', mx)
print('   values above 100 with numbers of trees:', sorted((k, v) for k, v in vals.items() if k > 100))
rng = random.Random(5); c2 = 0
def rpart(k):
    while True:
        p = []; left = k
        while left and len(p) < 5:
            a = rng.randint(1, left); p.append(a); left -= a
        if left == 0: return p
def grow(idx, level, dig, maxlev):
    if level > maxlev or len(idx) < 2 or rng.random() < 0.2: return
    p = rpart(len(idx)) if rng.random() < 0.6 else rng.choice([q for q in [list(x) for x in parts_atmost(len(idx), 5)] if len({y % 2 for y in q}) == 1])
    ds = rng.sample(range(5), len(p)); pos = 0
    for a, d in zip(p, ds):
        sub = idx[pos:pos+a]; pos += a
        for e in sub: dig[e][level-1] = d
        grow(sub, level+1, dig, maxlev)
while time.time()-t0 < float(sys.argv[1]):
    a = rng.choice([3, 4]); dig = [[0]*a for _ in range(13)]; grow(list(range(13)), 1, dig, a)
    B = [sum(d*5**j for j, d in enumerate(dg)) for dg in dig]
    check(B, a); c2 += 1
print('random 5-trees of three and four levels (Z_125, Z_625):', c2, '; same assertions; largest met in all', mx)
print('structures whose first-tool number was met exactly:', sorted(exact.items(), key=lambda kv: -tool1(kv[0][0], kv[0][1], outside=False))[:8])
print('seconds', round(time.time()-t0))
