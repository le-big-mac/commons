# A calibration check made before the sealing: many made-up targets with NOTHING planted (built from the Bishops' and Geneva as in the dry run), the pooled measure at every boundary.
# usage: python -I calib.py NWORLDS > out/calib.out      (no King James state is used by book: only each marker's whole-book share)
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
for win, mn, sc in ((2600, 1300, 'wide'), (1500, 700, 'near')):
    bd = w.boundaries(win, mn); P = np.zeros((NW, len(bd))); S = np.zeros((NW, len(bd)))
    for k in range(NW):
        tab = w.pooled_table(world(100 + k), B, G, win=win, mn=mn, seed=w.SEED + k)
        P[k] = [r['p'] for r in tab]; S[k] = [np.sign(r['E']) * np.sqrt(abs(r['E'])) for r in tab]
    print(f'\n{sc}: {NW} made-up targets with nothing planted; by boundary: how many have p of 0.05 or less (chance: {0.05 * NW:.1f}), of 0.01 or less; the middle p; the largest step')
    for i, b in enumerate(bd): print(f'   {b["after"] + " | " + b["before"]:14s} {b["kind"]:9s}  {int((P[:, i] <= 0.05).sum()):3d}  {int((P[:, i] <= 0.01).sum()):3d}   {np.median(P[:, i]):.2f}   {S[:, i].max():+.3f}')
    print(f'   all boundaries together: p of 0.05 or less in {(P <= 0.05).mean():.3f} of the cases, of 0.01 or less in {(P <= 0.01).mean():.3f}; the largest step of a world over its boundaries inside companies: middle {np.median(S[:, [i for i, b in enumerate(bd) if b["kind"].startswith("inside")]].max(1)):+.3f}, largest {S.max():+.3f}')
