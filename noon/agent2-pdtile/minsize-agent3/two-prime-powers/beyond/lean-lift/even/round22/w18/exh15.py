"""W18: all multisets of eighteen elements of Z_15 with given class sizes (x,y,z) modulo 3 that can have a signing of S'
(a signing of II outside F_0 whose three class sums are not all equal).  On Z_15 such a signing needs two unions of two
classes with a signing outside F_0 bad at 5, and a union U has one only if it meets all five classes modulo 5 with five
even sizes >= 2 (an even number of elements cannot have five odd sizes).  So only the multisets with at least two such unions are counted
(exactly, over all signings, by w18lib.analyse); for every other multiset of Z_15 with these classes S' is empty.
One multiset from each orbit of the permutations of the five classes modulo 5.
usage: exh15.py x y z"""
import sys, itertools, time
from collections import Counter
import w18lib
x, y, z = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
def comps(n, k=5):
    if k == 1: yield (n,); return
    for a in range(n + 1):
        for r in comps(n - a, k - 1): yield (a,) + r
def good(v): return all(a >= 2 and a % 2 == 0 for a in v)
perms = list(itertools.permutations(range(5)))
CRT = {(r, t): next(e for e in range(15) if e % 3 == r and e % 5 == t) for r in range(3) for t in range(5)}
seen = set(); cands = []
for kx in comps(x):
    for ky in comps(y):
        gxy = good(tuple(a + b for a, b in zip(kx, ky)))
        for kz in comps(z):
            g = gxy + good(tuple(a + b for a, b in zip(kx, kz))) + good(tuple(a + b for a, b in zip(ky, kz)))
            if g < 2: continue
            key = min(tuple(tuple(k[p[i]] for i in range(5)) for k in (kx, ky, kz)) for p in perms)
            if key in seen: continue
            seen.add(key); cands.append(key)
print('classes modulo 3:', (x, y, z), '; multisets of Z_15 with at least two unions that have five even sizes >= 2 (orbits):', len(cands), flush=True)
best = Counter(); ex = {}; t0 = time.time(); allmax = 0
for kx, ky, kz in cands:
    C = []
    for r, k in enumerate((kx, ky, kz)):
        for t in range(5): C += [CRT[(r, t)]] * k[t]
    res = w18lib.analyse(C, 15)
    s = tuple(sorted((a + b + c for a, b, c in zip(kx, ky, kz)), reverse=True))
    v = res["Z&S'"]; assert res['III-F0'] == 0 and res['split'] == tuple(sorted((x, y, z), reverse=True))
    assert res["S'"] >= v
    if v > best[s] or s not in ex: best[s] = max(best[s], v); ex[s] = (kx, ky, kz, res["S'"], v, res['Np'])
    best[('S-all', s)] = max(best[('S-all', s)], res["S'"])
print('seconds %.0f' % (time.time() - t0))
print("by the sizes modulo 5: largest |S' in Z| met, largest |S'| met, and one multiset with the first (k_X, k_Y, k_Z, |S'|, |S' in Z|, |N'|):")
for s in sorted(ex, key=lambda s: -best[s]):
    print(' ', s, best[s], best[('S-all', s)], ex[s])
print("largest |S' in Z| over all:", max(best[s] for s in ex), "; largest |S'|:", max(best[('S-all', s)] for s in ex))
