"""Lemma C aimed: multisets with prescribed class sizes modulo 3 (depth 0), few residues in each class, n = 14, 16, 18;
h against min_u bb(n - r_u) c_(r_u) (bb as the text uses it) and against c_(n-2)/2.  usage: t_c.py M n K seed"""
import sys, random, numpy as np
from dlib import *
M = int(sys.argv[1]); n = int(sys.argv[2]); K = int(sys.argv[3]); random.seed(int(sys.argv[4]) * 13 + M + n)
mod = Mod(M); a = mod.a
shapes = [s for s in [(n - 2, 2, 0), (n - 4, 2, 2), (n - 4, 4, 0), (n - 6, 4, 2), (n - 6, 6, 0), (n - 8, 4, 4), (n - 8, 6, 2), (n - 8, 8, 0), (6, 6, n - 12), (n // 2, n // 2, 0), (n - 3, 3, 0), (n - 5, 3, 2)] if min(s) >= 0 and s[0] >= s[1]]
fail = 0; cnt = 0; hpos = 0; best = {}
step = max(1, (150 * 2 ** 20) // (2 ** n * M * 2))
for sh in shapes:
    Bs = []
    for _ in range(K):
        perm = random.sample(range(3), 3); B = []
        for t, r in zip(perm, sh):
            S = random.sample([u for u in range(M) if u % 3 == t], random.choice([1, 1, 2, 3]))
            B += [random.choice(S) for _ in range(r)]
        Bs.append(B)
    Bs = np.array(Bs)
    for i in range(0, K, step):
        o = analyse(Bs[i:i + step], mod)
        for k in range(len(o['h'])):
            cnt += 1; h = Fr(int(o['h'][k]), 2 ** n); hpos += h > 0
            assert o['delta'][k] == 0 and sorted(o['r'][k].tolist(), reverse=True) == sorted(sh, reverse=True)
            bnd = min(bb(n - int(r)) * cfr(int(r)) for r in o['r'][k])
            if h > bnd or h > cfr(n - 2) / 2: fail += 1; print('FAIL Lemma C', M, Bs[i + k].tolist(), h, bnd)
            if h > best.get(sh, (Fr(0),))[0]: best[sh] = (h, bnd)
print('Z_%d n=%d: %d multisets (%d of each of %d shapes of class sizes), h>0 in %d, failures %d; c_(n-2)/2 = %s' % (M, n, cnt, K, len(shapes), hpos, fail, cfr(n - 2) / 2))
for sh in best: print('   sizes %s: largest h met %s = %.5f, bound min_u = %.5f' % (sh, best[sh][0], float(best[sh][0]), float(best[sh][1])))
