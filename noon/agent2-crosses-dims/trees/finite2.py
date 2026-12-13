# finite2.py K HMIN HMAX [SECONDS] : finite.py's question with sparse matrices, one k, a range of h; prints sizes and times.
import sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.argv_keep = sys.argv; K = int(sys.argv[1]); HMIN = int(sys.argv[2]); HMAX = int(sys.argv[3]); LIMIT = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
src = open('/home/agent2/crosses-dims/trees/finite.py').read().split('def decide(k, h):')[0].split('KMAX = int')[0]; exec(src)
import itertools
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def left_over(P, h):
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    return [z for z in range(1, h + 1) if z not in cov]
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
def decide(k, h):
    T = types(h); tix = {P: i for i, P in enumerate(T)}; nT = len(T)
    rows = []; cols = []; vals = []; n = 0; pix = {}
    for P in T:
        i = tix[P]
        for m in splits(left_over(P, h), k):
            cnt = {}
            for Q in m:
                j = tix[Q]
                if j != i: cnt[j] = cnt.get(j, 0) + 1
            for j, c in cnt.items():
                key = (i, j) if i < j else (j, i); r = pix.setdefault(key, len(pix))
                rows.append(r); cols.append(n); vals.append(float(c if i < j else -c))
            n += 1
    R = len(pix); rows += [R] * n; cols += list(range(n)); vals += [1.0] * n
    A = coo_matrix((vals, (rows, cols)), shape=(R + 1, n)).tocsr(); b = np.zeros(R + 1); b[R] = 1
    res = linprog(np.zeros(n), A_eq=A, b_eq=b, bounds=(0, None), method='highs', options={'time_limit': LIMIT})
    return res.status, nT, n, R
for h in range(HMIN, HMAX + 1):
    t0 = time.time(); st, nT, n, R = decide(K, h)
    print('k = %d, h = %d: %d types, %d configurations, %d balance conditions; %s (%.0f s)' % (K, h, nT, n, R, {0: 'a solution: finite graphs are not ruled out', 2: 'NO solution: no finite graph', 1: 'time limit: not decided'}.get(st, 'status %d' % st), time.time() - t0), flush=True)
