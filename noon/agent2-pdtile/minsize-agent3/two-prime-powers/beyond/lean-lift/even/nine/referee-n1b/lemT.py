"""Referee: Lemma T, second and third cases, from the definition (core.py), for multisets of m = 5..10 elements.
For every divisor d = 3^j e (3 not dividing e) and every signing eps bad at d:
  j = j0: for every two classes C_t, C_u (an empty third class included as "slice 0"): (eps|C_t, -eps|C_u) is bad at e
          for the multiset C_t u C_u; with an empty class: eps|C_t is bad at e for every nonempty class.
          (This is "the three slices at a root of order e are equal", by the definition of bad at e.)
  j > j0: eps|C_t is bad at d for every nonempty class C_t.
usage: lemT.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
stats = Counter(); fails = []
def check(B, n):
    m = len(B); E = sg(m); M = mod(n); bm = M.badmat(B, E); divs = M.divs; v3 = M.v3
    j0, pat, cls = split3(B, n)
    if j0 == 0: return
    stats['multisets'] += 1; Bn = np.array(B)
    sub = {}
    for t, c in enumerate(cls): sub[t] = M.badmat(Bn[c], E[:, c])
    pair = {}
    for t in range(len(cls)):
        for u in range(t + 1, len(cls)):
            pair[(t, u)] = M.badmat(np.concatenate([Bn[cls[t]], Bn[cls[u]]]), np.concatenate([E[:, cls[t]], -E[:, cls[u]]], axis=1))
    for k, d in enumerate(divs):
        j = v3[k]; col = bm[:, k]
        if not col.any() or j < j0: continue
        if j == j0:
            stats['(signing, divisor) pairs with j = j0'] += int(col.sum()); ke = divs.index(d // 3 ** j)
            if len(cls) == 2:
                stats['... of these with an empty class'] += int(col.sum())
                for t in sub:
                    if (col & ~sub[t][:, ke]).any(): fails.append(('case 2, empty class', list(B), n, d))
            for key, pm in pair.items():
                if (col & ~pm[:, ke]).any(): fails.append(('case 2', list(B), n, d))
        else:
            stats['(signing, divisor) pairs with j > j0'] += int(col.sum())
            for t in sub:
                if (col & ~sub[t][:, k]).any(): fails.append(('case 3', list(B), n, d))
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time(); bym = Counter()
    mods = [9, 27, 45, 135, 63, 189, 315, 945, 225, 675, 81, 405]
    while time.time() - t0 < secs:
        n = rng.choice(mods); m = rng.choice([5, 6, 7, 8, 9, 10, 10, 10])
        if rng.random() < 0.6:
            pat = None
            while pat is None:
                k = rng.choice([2, 3]); cut = sorted(rng.sample(range(1, m), k - 1)); pat = tuple(sorted([b - a for a, b in zip([0] + cut, cut + [m])], reverse=True))
            B = gen_split_first(n, pat, rng, m)[0]
        else: B = gen_tree(n, m, rng)[0]
        check(B, n); bym[m] += 1
    print('Lemma T cases 2 and 3; seed', sys.argv[1], 'seconds', round(time.time() - t0, 1), 'drawn by m:', dict(sorted(bym.items())))
    for k, v in sorted(stats.items()): print(' ', k, v)
    print('  failures:', len(fails), fails[:5])
