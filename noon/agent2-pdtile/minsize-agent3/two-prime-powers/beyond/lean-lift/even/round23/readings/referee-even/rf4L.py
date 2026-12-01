# Referee: on four times the odd modulus, the largest count over ALL second patterns, for every first pattern with X <= 12,
# for the reader's multiset reduced modulo 4849845 (the multiset of section 38's box).  By the steps of the inequality:
# |Bad on 4L| = |A u t1 A| + #{v in V2 : t2 v not in A u t1 A},  V2 = U_e (A_e n t1 A_e).
import sys, time
import numpy as np
import rf23 as r
import rffull as f

N, ALL = r.N, r.ALL
B = [1869000, 3888720, 6416520, 7261800, 8940120, 9216480, 9597588, 10577280, 12558546, 16633680, 18073440, 21609000,
     22496760, 22666644, 23652720, 24552000, 24690120, 26971945, 29074320, 32186280, 32660265, 35327292, 35565530]
L = 4849845
B0 = [b % L for b in B]
t0 = time.time()
sets = r.bad_sets(B0, L, key='box')
X, A, lab = r.X_all(sets)
nA = int(A.sum())
inner = np.ones(N, dtype=bool)
inner[0] = inner[ALL] = False
firsts = [int(c) for c in np.flatnonzero(inner & (X <= 12)) if bin(int(c)).count('1') <= 11]
print('the box: |A| = %d; first patterns with X <= 12 up to complement: %d; the next value of X: %d' % (nA, len(firsts), int(X[inner & (X > 12)].min())), flush=True)
Aidx = np.flatnonzero(A).astype(np.int64)
best = 0
for c1 in firsts:
    V2 = np.unique(np.concatenate([s[np.isin(s.astype(np.int64) ^ c1, s)] for s in sets.values()])).astype(np.int64)
    U1 = A.copy()
    U1[Aidx ^ c1] = True
    n1 = int(U1.sum())
    w = r.wht(r.ind(V2)) * r.wht(U1)
    corr = r.wht(w)
    assert not (corr & (N - 1)).any()
    corr >>= r.M
    cnt = n1 + len(V2) - corr
    m = int(cnt.max())
    best = max(best, m)
    print('   first pattern %s (X = %d): on 2L %d; |V2| = %d; the largest count on 4L over all %d second patterns: %d, at %d patterns; %.0f s' % (
        r.pat(c1), int(X[c1]), n1, len(V2), N, m, int((cnt == m).sum()), time.time() - t0), flush=True)
print('the box: the largest count on Z_(4*%d) over the first patterns with X <= 12 and all second patterns: %d; every other first pattern gives at most 2*%d - %d = %d' % (
    L, best, nA, int(X[inner & (X > 12)].min()), 2 * nA - int(X[inner & (X > 12)].min())), flush=True)
