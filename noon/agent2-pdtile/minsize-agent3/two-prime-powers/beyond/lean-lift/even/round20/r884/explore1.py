"""R884 exploration: multisets with classes (8,8,4) modulo 3 on Z_(3m), m prime to 3 (III empty): S', N', S' u N' exact.
Families: a structure of 5 (residues modulo 5 by a list of sizes), residues modulo 7 by pattern; pairs or single."""
import sys, time, random
import numpy as np
import fast20, lib20
from pieces import pieces
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        # solve x' = x mod M, x' = r mod q
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
S5 = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2), (5,5,4,4,2), (5,5,5,3,2), (7,4,4,4,1), (8,8,2,2), (6,6,6,2), (4,4,4,4,4)]
S7 = [(4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (8,2,2,2,2,2,2), (20,), (4,4,4,4,2,2), (3,3,3,3,3,3,2), (11,4,1,1,1,1,1), (14,1,1,1,1,1,1), (5,5,2,2,2,2,2), (20,)]
best = {}
t0 = time.time(); cnt = 0
while time.time() - t0 < secs:
    s5 = rng.choice(S5); s7 = rng.choice(S7); n = 105
    paired = rng.random() < 0.5
    r3 = [0]*8 + [1]*8 + [2]*4
    def assign(sizes, q):
        res = rng.sample(range(q), len(sizes)) if len(sizes) <= q else None
        lab = []
        for r, k in zip(res, sizes): lab += [r]*k
        return lab
    l5 = assign(s5, 5); l7 = assign(s7, 7)
    if paired:
        # shuffle pairs: positions 2i,2i+1 get the same residues: build lists of pairs where possible
        def pairshuffle(lab):
            from collections import Counter
            c = Counter(lab); pairs = []; singles = []
            for r, k in c.items(): pairs += [r]*(k//2); singles += [r]*(k % 2)
            rng.shuffle(pairs); rng.shuffle(singles)
            out = []
            for r in pairs: out += [r, r]
            return out + singles
        l5 = pairshuffle(l5); l7 = pairshuffle(l7)
        if len(l5) != 20 or len(l7) != 20: continue
        # the 3-classes in blocks of pairs: r3 is already in pairs
        perm = list(range(10)); rng.shuffle(perm)
        l5 = [l5[2*p + e] for p in perm for e in (0, 1)]
        perm = list(range(10)); rng.shuffle(perm)
        l7 = [l7[2*p + e] for p in perm for e in (0, 1)]
    else:
        rng.shuffle(l5); rng.shuffle(l7)
    B = [crt([(3, r3[i]), (5, l5[i]), (7, l7[i])]) for i in range(20)]
    p = pieces(B, n); cnt += 1
    key = (s5, s7, paired)
    v = (p['SuN'], p['S'], p['Np'], p['SnotN'])
    if key not in best or v > best[key][0]: best[key] = (v, sorted(B))
    kS = ('maxS', s5)
    if kS not in best or p['S'] > best[kS][0][0]: best[kS] = ((p['S'], p['Np'], p['SuN']), sorted(B))
print('counts', cnt, 'seconds', int(time.time() - t0))
for k in sorted(best, key=str): print(k, best[k])
