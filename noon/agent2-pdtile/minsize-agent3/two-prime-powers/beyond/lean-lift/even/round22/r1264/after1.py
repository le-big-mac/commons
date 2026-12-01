"""R1264, after the referees' reports: counts of my own of what the two referees built.
(1) the second referee's multiset of the row on Z_467775 (834302 by its count): pieces by the planner's pieces22.analyse
    (exactn.py), and a second count by recount22.count (the vectors of lib20.py);  (2) its multiset on Z_3465 with
    |N'(B)| = 8206: test_row22.check;  (3) the first referee's multiset of twenty elements, 3-split (12,6,2), on Z_405:
    pieces22.analyse (|W| is III minus (F_0 u N'));  (4) the first referee's pair of case (C2a) on Z_2297295 and its
    smaller moduli, at the level of the two classes, by exactn.py: the set that the proof of Lemma A22 counts, and its
    subset P+ (no common divisor prime to 3);  (5) the second referee's multiset of sixteen elements on Z_35 with
    W+ = 2216 (Z the four elements 0)."""
import sys, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round22/plan')
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn, pieces22, recount22, test_row22 as tr
P = [61779, 156425, 173229, 211045, 235503, 310730, 338215, 417852, 428076, 464526, 465385]
B = sorted(P + P)
ONLY45 = len(sys.argv) > 1 and sys.argv[1] == 'pairs'
if not ONLY45:
    print('(1) the second referee\'s multiset on Z_467775:'); pieces22.analyse(467775, B)
c, byd = recount22.count(B, 467775); print('   second count (recount22.count): %d; by the least divisor: %s' % (c, byd), flush=True)
P2 = [12, 538, 1344, 1402, 2028, 2360, 2361, 2610, 2681, 2838, 3364]
print('(2) the second referee\'s multiset on Z_3465:'); st = {}
tr.check(sorted(P2 + P2), 3465, st, '   ')
B20 = [0, 0, 18, 18, 55, 55, 81, 81, 84, 84, 190, 190, 245, 245, 249, 249, 252, 252, 325, 325]
print('(3) the first referee\'s multiset of twenty elements on Z_405:'); pieces22.analyse(405, B20)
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
