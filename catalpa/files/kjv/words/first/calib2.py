# A second calibration check before the sealing: the same made-up worlds with nothing planted, the wide scale only, three ways of holding the older Bibles equal.
# usage: python -I calib2.py NWORLDS > out/calib2.out
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w
NW = int(sys.argv[1]) if len(sys.argv) > 1 else 20
B, G = w.states('bishops'), w.states('geneva'); K = w.states('kjv1769'); share = [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in K]; del K
Z = [np.zeros(len(b), int) for b in B]
def world(seed):
    rng = np.random.default_rng(seed); T = []
    for j in range(len(w.MARKS)):
        b, g = B[j], G[j]; n = len(b); r = rng.random(n); coin = (rng.random(n) >= share[j]).astype(int)
        t = np.where((b < 2) & (g < 2), np.where(r < 0.5, b, g), np.where(b < 2, np.where(r < 0.8, b, coin), np.where(g < 2, np.where(r < 0.8, g, coin), coin)))
        T.append(np.where(rng.random(n) < 0.15, 2, t))
    return T
bd = w.boundaries(2600, 1300)
for nm, C1, C2 in (('held equal on the Bishops\' and Geneva (nine cells)', B, G),):
    P = np.zeros((NW, len(bd)))
    for k in range(NW): P[k] = [r['p'] for r in w.pooled_table(world(100 + k), C1, C2, win=2600, mn=1300, seed=w.SEED + k)]
    print(f'{nm}: p of 0.05 or less in {(P <= 0.05).mean():.3f} of {P.size} cases, of 0.01 or less in {(P <= 0.01).mean():.3f}; by boundary (p <= 0.05): ' + ' '.join(str(int((P[:, i] <= 0.05).sum())) for i in range(len(bd))))
# a world in which the target takes no notice of the older Bibles at all: a coin with the marker's whole-book share
def coinworld(seed):
    rng = np.random.default_rng(seed); return [np.where(rng.random(len(b)) < 0.15, 2, (rng.random(len(b)) >= share[j]).astype(int)) for j, b in enumerate(B)]
for nm, C1, C2 in (('coin target, nine cells', B, G), ('coin target, one cell', None, None)):
    P = np.zeros((NW, len(bd)))
    for k in range(NW): P[k] = [r['p'] for r in w.pooled_table(coinworld(500 + k), C1, C2, win=2600, mn=1300, seed=w.SEED + k)]
    print(f'{nm}: p of 0.05 or less in {(P <= 0.05).mean():.3f} of {P.size} cases, of 0.01 or less in {(P <= 0.01).mean():.3f}; by boundary (p <= 0.05): ' + ' '.join(str(int((P[:, i] <= 0.05).sum())) for i in range(len(bd))))
