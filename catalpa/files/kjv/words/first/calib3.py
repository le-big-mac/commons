# A third calibration record before the sealing: made-up targets that follow the older Bibles (nothing planted), NOT held equal on anything, wide scale.
# usage: python -I calib3.py NWORLDS > out/calib3.out
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w
NW = int(sys.argv[1]) if len(sys.argv) > 1 else 20
B, G = w.states('bishops'), w.states('geneva'); K = w.states('kjv1769'); share = [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in K]; del K
def world(seed):
    rng = np.random.default_rng(seed); T = []
    for j in range(len(w.MARKS)):
        b, g = B[j], G[j]; n = len(b); r = rng.random(n); coin = (rng.random(n) >= share[j]).astype(int)
        t = np.where((b < 2) & (g < 2), np.where(r < 0.5, b, g), np.where(b < 2, np.where(r < 0.8, b, coin), np.where(g < 2, np.where(r < 0.8, g, coin), coin)))
        T.append(np.where(rng.random(n) < 0.15, 2, t))
    return T
bd = w.boundaries(2600, 1300); P = np.zeros((NW, len(bd))); S = np.zeros((NW, len(bd)))
for k in range(NW):
    tab = w.pooled_table(world(100 + k), None, None, win=2600, mn=1300, seed=w.SEED + k); P[k] = [r['p'] for r in tab]; S[k] = [np.sign(r['E']) * np.sqrt(abs(r['E'])) for r in tab]
print(f'{NW} made-up targets that follow the older Bibles, nothing planted, NOT held equal on anything, wide scale: p of 0.05 or less in {int((P <= 0.05).sum())} of {P.size} cases; the middle step over all boundaries {np.median(S):+.3f}, the smallest {S.min():+.3f}, the largest {S.max():+.3f}')
