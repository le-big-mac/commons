# finite-exact.py : for FOUR neighbours at every point, exact certificates that the joinings cannot balance:
#   (a) the whole pile of h = 6 layers, (b) the whole pile of h = 7 layers, (c) the lowest 7 layers of any higher pile (so every h >= 8).
# A certificate is a number phi(P, Q) = -phi(Q, P) for every two types such that at every configuration (a type P with its four neighbours'
# types Q1..Q4) the sum of phi(P, Qi) is at least 1.  It is found in floating point, loosened a little, rounded to hundredths, and then
# CHECKED WITH FRACTIONS on every configuration.  In a finite graph the sum of phi over all ordered pairs of joined points is zero, and by
# the certificate it is at least the number of points: so there is no finite graph.
import itertools, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, csr_matrix
K = int(sys.argv[1]) if len(sys.argv) > 1 else 4
def types(top):
    out = [()]
    def rec(start, cur):
        for z in range(start, top + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def splits(U, k):
    res = set(); slots = [[] for _ in range(k)]
    def rec(i):
        if i == len(U): res.add(tuple(sorted(tuple(s) for s in slots))); return
        z = U[i]; seen_empty = False
        for s in slots:
            if not s:
                if seen_empty: continue
                seen_empty = True
            elif z - s[-1] < 3: continue
            s.append(z); rec(i + 1); s.pop()
    rec(0); return res
def whole(k, h):
    T = types(h)
    def left(P):
        cov = set()
        for z in P: cov |= {z - 1, z, z + 1}
        return [z for z in range(1, h + 1) if z not in cov]
    return T, [(P, m) for P in T for m in sorted(splits(left(P), k))]
def lowest(k, m):
    T = types(m + 1)
    def cover(P): return {z for p in P for z in (p - 1, p, p + 1) if 1 <= z <= m}
    by_low = {}
    for Q in T: by_low.setdefault(tuple(z for z in Q if z <= m), []).append(Q)
    out = []
    for P in T:
        U = [z for z in range(1, m + 1) if z not in cover(P)]; own = (m in P) or ((m + 1) in P); ms = set()
        for low in splits(U, k):
            choices = [[Q for Q in by_low[l] if not ((m + 1) in Q and own)] for l in low]
            for combo in itertools.product(*choices):
                if sum(1 for Q in combo if (m + 1) in Q) <= 1: ms.add(tuple(sorted(combo)))
        out += [(P, mm) for mm in sorted(ms)]
    return T, out
def certify(T, conf, what, name=None):
    tix = {P: i for i, P in enumerate(T)}; pix = {}; rows = []; cols = []; vals = []
    for c, (P, m) in enumerate(conf):
        i = tix[P]; cnt = {}
        for Q in m:
            j = tix[Q]
            if j != i: cnt[j] = cnt.get(j, 0) + 1
        for j, v in cnt.items():
            key = (i, j) if i < j else (j, i); r = pix.setdefault(key, len(pix)); rows.append(c); cols.append(r); vals.append(float(v if i < j else -v))
    R = len(pix); n = len(conf); At = coo_matrix((vals, (rows, cols)), shape=(n, R)).tocsr()          # one row a configuration
    G = hstack([-At, csr_matrix(np.ones((n, 1)))]).tocsr(); c = np.zeros(R + 1); c[R] = -1.0
    res = linprog(c, A_ub=G, b_ub=np.zeros(n), bounds=[(-1, 1)] * R + [(0, 1)], method='highs')
    if res.status != 0 or res.x[R] < 1e-7: print('%s: %d types, %d configurations: NO certificate (the joinings can balance, or the search failed: status %d, t = %.3g)' % (what, len(T), n, res.status, res.x[R] if res.x is not None else float('nan'))); return None
    y = res.x[:R] / (0.8 * res.x[R]); yy = [Fraction(round(v * 100), 100) for v in y]; worst = None
    for (P, m) in conf:
        i = tix[P]; tot = Fraction(0)
        for Q in m:
            j = tix[Q]
            if j == i: continue
            tot += yy[pix[(i, j)]] if i < j else -yy[pix[(j, i)]]
        worst = tot if worst is None else min(worst, tot)
    if worst >= 1 and name:
        import json
        inv = {r: pq for pq, r in pix.items()}
        json.dump({'what': what, 'how_to_read': 'phi[i] = [P, Q, numerator, denominator] means phi(P, Q) = numerator/denominator and phi(Q, P) = -phi(P, Q); P and Q are sets of layers; every pair not listed has phi = 0; at every configuration (a type P with its k neighbours types Q1..Qk) the sum of phi(P, Qi) must be at least 1', 'phi': [[list(T[inv[r][0]]), list(T[inv[r][1]]), yy[r].numerator, yy[r].denominator] for r in range(R) if yy[r] != 0]}, open('/home/agent2/crosses-dims/trees/' + name, 'w'))
    print('%s: %d types, %d configurations, %d pairs of types that are ever joined: a certificate in hundredths; the least sum over a configuration, in exact fractions: %s (it must be at least 1): %s' % (what, len(T), n, R, worst, 'CERTIFIED: no finite graph' if worst >= 1 else 'NOT certified'), flush=True)
    return yy
T, conf = whole(K, 6); certify(T, conf, 'k = %d, the whole pile of 6 layers' % K, 'certificate-k%d-h6.json' % K)
T, conf = whole(K, 7); certify(T, conf, 'k = %d, the whole pile of 7 layers' % K, 'certificate-k%d-h7.json' % K)
T, conf = lowest(K, 7); certify(T, conf, 'k = %d, the lowest 7 layers of any higher pile' % K, 'certificate-k%d-lowest7.json' % K)
for h in (3, 4, 5):
    T, conf = whole(K, h); certify(T, conf, 'k = %d, the whole pile of %d layers (here none is expected)' % (K, h))
