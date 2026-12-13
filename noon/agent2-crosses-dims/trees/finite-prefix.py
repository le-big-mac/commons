# finite-prefix.py K MMAX : the balance of joinings on the LOWEST m layers alone (of a pile higher than m).  Types are cut down to the layers
# 1..m+1; a point's configuration is its cut-down type with its k neighbours' cut-down types; what must hold is what prefix.py asks (layers
# 1..m dominated exactly once; of layer m+1 only what every perfect code obeys).  In a finite graph the joinings between two cut-down types
# balance.  If there is no solution in shares, NO finite graph with k neighbours at every point has a perfect code times P_h for ANY h > m.
# For a "no" the program also looks for a CERTIFICATE: a number phi(P, Q) = -phi(Q, P) for every two types such that at every configuration
# (P; its neighbours Q1..Qk) the sum of phi(P, Qi) is at least 1.  With such numbers the sum over all points of a finite graph would be both
# zero (every joining counted from both ends) and at least the number of points: impossible.  The certificate is turned into whole numbers
# and checked exactly on every configuration.
import itertools, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
K = int(sys.argv[1]); MMAX = int(sys.argv[2])
def types(top):
    out = [()]
    def rec(start, cur):
        for z in range(start, top + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def configs(k, m):
    T = types(m + 1)
    def cover(P): return {z for p in P for z in (p - 1, p, p + 1) if 1 <= z <= m}
    by_low = {}
    for Q in T: by_low.setdefault(tuple(z for z in Q if z <= m), []).append(Q)
    def splits(U):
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
    out = []
    for P in T:
        U = [z for z in range(1, m + 1) if z not in cover(P)]; own = (m in P) or ((m + 1) in P); ms = set()
        for low in splits(U):
            choices = [[Q for Q in by_low[l] if not ((m + 1) in Q and own)] for l in low]
            for combo in itertools.product(*choices):
                if sum(1 for Q in combo if (m + 1) in Q) <= 1: ms.add(tuple(sorted(combo)))
        out += [(P, mm) for mm in sorted(ms)]
    return T, out
def balance(T, conf):
    tix = {P: i for i, P in enumerate(T)}; pix = {}; rows = []; cols = []; vals = []
    for c, (P, m) in enumerate(conf):
        i = tix[P]; cnt = {}
        for Q in m:
            j = tix[Q]
            if j != i: cnt[j] = cnt.get(j, 0) + 1
        for j, v in cnt.items():
            key = (i, j) if i < j else (j, i); r = pix.setdefault(key, len(pix)); rows.append(r); cols.append(c); vals.append(float(v if i < j else -v))
    return pix, coo_matrix((vals, (rows, cols)), shape=(len(pix), len(conf))).tocsr()
def certificate(T, conf, pix, A):
    # maximise t with  A^T y >= t,  -1 <= y <= 1
    R, n = A.shape; c = np.zeros(R + 1); c[R] = -1.0
    G = coo_matrix(np.hstack([-A.T.toarray(), np.ones((n, 1))]))
    res = linprog(c, A_ub=G, b_ub=np.zeros(n), bounds=[(-1, 1)] * R + [(0, 1)], method='highs')
    if res.status != 0 or res.x[R] < 1e-9: return None
    y = res.x[:R] / res.x[R]
    for den in (1, 2, 3, 4, 5, 6, 8, 10, 12, 20, 24, 60, 120):
        yy = [Fraction(round(v * den), den) for v in y]; inv = {r: p for p, r in pix.items()}; tix = {P: i for i, P in enumerate(T)}
        ok = True
        for (P, m) in conf:
            i = tix[P]; tot = Fraction(0)
            for Q in m:
                j = tix[Q]
                if j == i: continue
                tot += yy[pix[(i, j)]] if i < j else -yy[pix[(j, i)]]
            if tot < 1: ok = False; break
        if ok: return den, {(T[inv[r][0]], T[inv[r][1]]): yy[r] for r in range(R) if yy[r] != 0}
    return 'not rounded'
for m in range(1, MMAX + 1):
    T, conf = configs(K, m); pix, A = balance(T, conf); n = len(conf)
    Aeq = coo_matrix(np.vstack([A.toarray(), np.ones((1, n))])); b = np.zeros(A.shape[0] + 1); b[-1] = 1
    res = linprog(np.zeros(n), A_eq=Aeq, b_eq=b, bounds=(0, None), method='highs')
    if res.status == 0: print('k = %d, lowest %d layers of a higher pile: %d cut-down types, %d configurations: the joinings can balance' % (K, m, len(T), n), flush=True)
    else:
        cert = certificate(T, conf, pix, A)
        print('k = %d, lowest %d layers of a higher pile: %d cut-down types, %d configurations: the joinings CANNOT balance; a certificate in fractions, checked exactly on every configuration: %s' % (K, m, len(T), n, 'none found' if cert is None else cert if cert == 'not rounded' else 'yes, with denominators %d and %d numbers that are not 0' % (cert[0], len(cert[1]))), flush=True)
        if cert and cert != 'not rounded' and len(cert[1]) <= 60:
            fmt = lambda P: '{' + ','.join(map(str, P)) + '}' if P else '{}'
            print('      phi(P, Q) for the pairs where it is not 0 (phi(Q, P) = -phi(P, Q)): ' + '; '.join('%s->%s: %s' % (fmt(P), fmt(Q), v) for (P, Q), v in sorted(cert[1].items())))
