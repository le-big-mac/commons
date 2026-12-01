"""R1264, after the reports: parts (4) and (5) of after1.py run alone (the pairs of case (C2a) by exactn.py at the level of the two classes; the multiset of sixteen elements with W+ = 2216).  after1.py stopped in its part (4) by a slip of mine (a False where an array was meant); its parts (1) to (3) are in after1.out."""
import sys, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def pairset(X, Y, n):
    tx, fx, bx, sx = exactn.count(X, n, want_sets=True); ty, fy, by, sy = exactn.count(Y, n, want_sets=True)
    def arr(sets, m):
        out = {}
        for d, idx in sets.items():
            a = np.zeros(1 << m, dtype=bool); a[idx] = True; out[d] = a
        return out
    ax, ay = arr(sx, len(X)), arr(sy, len(Y))
    def sg(m):
        ar = np.arange(1 << m, dtype=np.int64); s = np.zeros(1 << m, dtype=np.int64)
        for i in range(m): s += 1 - 2 * ((ar >> i) & 1)
        return s
    nz = (sg(len(X))[:, None] + sg(len(Y))[None, :]) != 0
    M = np.zeros((1 << len(X), 1 << len(Y)), dtype=bool); G = M.copy(); Q = M.copy()
    z = np.zeros(1, dtype=bool)
    for d in ax:
        if d not in ay: continue
        if d % 3:
            G |= np.outer(ax[d], ay[d]); continue
        e = d
        while e % 3 == 0: e //= 3
        both_e = np.outer(ax[e], ay[e]) if (e in ax and e in ay) else np.zeros(M.shape, dtype=bool)
        M |= np.outer(ax[d], ay[d]) & ~both_e
        Q |= np.outer(ax[d], ay[d])
    return int((M & nz).sum()), int((Q & ~G & nz).sum())
print('(4) the first referee\'s pairs of case (C2a):')
X = [0, 0, 1837836, 1837836, 612612, 612612, 1684683, 1684683, 204204, 204204, 2246244, 2246244]; Y = [1216215, 94095, 1093015, 812890, 386750, 2114750]
for n in (135, 945, 10395, 135135, 2297295):
    m, q = pairset([x % n for x in X], [y % n for y in Y], n)
    print('   reduced modulo %d: the set of the proof has %d pairs, its subset P+ has %d' % (n, m, q), flush=True)
A = [0, 0, 0, 0, 15, 15, 16, 16, 31, 31, 32, 32, 33, 33, 34, 34]
tot, first, bad, sets = exactn.count(A, 35, want_sets=True)
F0 = np.zeros(1 << 16, dtype=bool); F0[sets[1]] = True; idx = np.flatnonzero(bad & ~F0)
S = 1 - 2 * ((idx[:, None] >> np.arange(16)[None, :]) & 1)
ZS = np.array(list(itertools.combinations(range(16), 4))); sz = np.abs(S[:, ZS].sum(axis=2))
W = np.where(sz == 0, 21, np.where(sz == 2, 16, 7)).sum(axis=0)
print('(5) the second referee\'s multiset of sixteen elements on Z_35 %s: |N\'(A)| = %d; W+ with Z the four elements 0: %d; the largest W+ over all 1820 sets Z: %d' % (A, len(idx), int(W[0]), int(W.max())))
assert tuple(ZS[0]) == (0, 1, 2, 3)
