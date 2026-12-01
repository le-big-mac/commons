# the trade on Z_15: for each value of |N'| the largest |S'| over all structures of 5 (formulas of z15.py)
import sys
import numpy as np
sys.argv = ['z15.py', 'none']
src = open('z15.py').read().split("mode = sys.argv[1]")[0]
exec(src)
xparts = sorted(set(tuple(sorted(c, reverse=True)) for c in comps(10, 5)))
Y = np.array(list(comps(8, 5)), dtype=np.int64)
Zc = np.array(list(comps(4, 5)), dtype=np.int64)
front = {}
for xc in xparts:
    S = np.ones((6, len(Y), len(Zc)), dtype=np.int64)
    N = np.ones((4, len(Y), len(Zc)), dtype=np.int64)
    for c in range(5):
        blk = g[xc[c]][Y[:, c]][:, Zc[:, c]]
        S *= np.moveaxis(blk, 2, 0)
        nc = xc[c] + Y[:, c][:, None] + Zc[:, c][None, :]
        for t in range(4):
            N[t] *= cn[nc, t]
    Sp = S.sum(axis=0).ravel()
    Np = N.sum(axis=0).ravel()
    uq, inv = np.unique(Np, return_inverse=True)
    mx = np.zeros(len(uq), dtype=np.int64)
    np.maximum.at(mx, inv.reshape(-1), Sp)
    arg = {}
    for i, (a, b) in enumerate(zip(uq, mx)):
        a, b = int(a), int(b)
        if a not in front or b > front[a][0]:
            j = int(np.nonzero((Np == a) & (Sp == b))[0][0])
            front[a] = (b, xc, tuple(int(v) for v in Y[j // len(Zc)]), tuple(int(v) for v in Zc[j % len(Zc)]))
best = sorted(((a + v[0], a, v) for a, v in front.items()), reverse=True)
print('Z_15, all structures of 5 of the row (10,8,4): the twelve largest |S\'| + |N\'| over the values of |N\'| (for each value of |N\'| its largest |S\'|):')
for tot, a, v in best[:12]:
    print(f'   |N\'| = {a}, largest |S\'| beside it = {v[0]}, sum {tot}; x, y, z by class: {v[1]}, {v[2]}, {v[3]}')
print('values of |N\'| above 7000 with the largest |S\'| beside each:', [(a, front[a][0]) for a in sorted(front) if a > 7000])
