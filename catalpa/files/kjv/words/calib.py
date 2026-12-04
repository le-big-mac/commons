# Calibration and power of the two measures on made-up targets, before the sealing.  No King James state is used by book: only each marker's share over the whole Old Testament.
# usage: python -I calib.py NWORLDS > out/calib.out
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w, worlds
NW = int(sys.argv[1]) if len(sys.argv) > 1 else 20
ms = w.Markers(w.HERE + '/out/markers.tsv'); B, G = ms.states('bishops'), ms.states('geneva'); K = ms.states('kjv1769'); share = [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in K]; del K
def make(kind, seed):
    rng = np.random.default_rng(seed); T = worlds.base(ms, B, G, share, rng)
    if kind == 'nothing': return T
    if kind == 'books': return worlds.by_book(ms, T, rng)
    if kind == 'word 0.35 in a quarter': return worlds.plant_word(ms, T, rng, 0.35)[0]
    if kind == 'word 0.35 in a quarter, books differing': return worlds.plant_word(ms, worlds.by_book(ms, T, rng), rng, 0.35)[0]
    if kind == 'which older Bible, 80 and 20': return worlds.plant_which(ms, T, B, G, rng, 0.8, 0.2)
    if kind == 'which older Bible, 65 and 35': return worlds.plant_which(ms, T, B, G, rng, 0.65, 0.35)
    if kind == 'which older Bible, 65 and 35, books differing': return worlds.plant_which(ms, worlds.by_book(ms, T, rng), B, G, rng, 0.65, 0.35)
for scale in ('wide', 'near'):
    bd = w.boundaries(scale); ins = [i for i, b in enumerate(bd) if b['kind'].startswith('inside')]; wc = [i for i, b in enumerate(bd) if b['kind'] == 'line WC'][0]
    print(f'\n===== {scale}: {len(bd)} boundaries ({len(ins)} inside companies); {NW} made-up targets of each kind')
    for kind in ('nothing', 'books', 'word 0.35 in a quarter', 'word 0.35 in a quarter, books differing', 'which older Bible, 80 and 20', 'which older Bible, 65 and 35', 'which older Bible, 65 and 35, books differing'):
        if scale == 'near' and kind not in ('nothing', 'word 0.35 in a quarter', 'which older Bible, 65 and 35'): continue
        P = np.zeros((NW, len(bd))); S = np.zeros((NW, len(bd))); GP = np.zeros((NW, len(bd))); GD = np.zeros((NW, len(bd)))
        for k in range(NW):
            tab = w.run(ms, make(kind, 1000 + k), B, G, scale, seed=w.SEED + k)
            P[k] = [r['p'] for _, r, _ in tab]; S[k] = [r['step'] for _, r, _ in tab]; GP[k] = [g['p'] for _, _, g in tab]; GD[k] = [g['d'] for _, _, g in tab]
        print(f'\n{kind}')
        print(f'   the marker measure: p of 0.05 or less at inside boundaries {(P[:, ins] <= 0.05).mean():.3f}, of 0.01 or less {(P[:, ins] <= 0.01).mean():.3f}; by boundary (p of 0.05 or less, of {NW}): ' + ' '.join(str(int((P[:, i] <= 0.05).sum())) for i in range(len(bd))))
        print(f'      the largest inside step of a target: middle {np.median(S[:, ins].max(1)):+.3f}, largest {S[:, ins].max():+.3f}; four or more inside boundaries at 0.05 in {int(((P[:, ins] <= 0.05).sum(1) >= 4).sum())} of {NW}')
        print(f'      at the line of Westminster and Cambridge: middle step {np.median(S[:, wc]):+.3f}; p of 0.01 or less in {int((P[:, wc] <= 0.01).sum())} of {NW}; larger than every inside step in {int((S[:, wc] > S[:, ins].max(1)).sum())}; among the three largest of all in {int(((S > S[:, [wc]]).sum(1) <= 2).sum())}')
        print(f'   the plainer measure (goes with the Bishops\'): p of 0.05 or less at inside boundaries {(GP[:, ins] <= 0.05).mean():.3f}, of 0.01 or less {(GP[:, ins] <= 0.01).mean():.3f}')
        print(f'      at the line of Westminster and Cambridge: middle difference {np.median(GD[:, wc]):+.3f}; p of 0.01 or less in {int((GP[:, wc] <= 0.01).sum())} of {NW}; larger in size than every inside difference in {int((np.abs(GD[:, wc]) > np.abs(GD[:, ins]).max(1)).sum())}; the largest inside difference in size: middle {np.median(np.abs(GD[:, ins]).max(1)):.3f}')
