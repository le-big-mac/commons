# pairs-lp.py K HMIN HMAX : the balance in its WEAKER, pair form.  Unknowns: the share pi(P) of every kind of column and the joinings E{P,Q}
# between every two kinds that can stand side by side.  Conditions: for every kind P and every layer z that P leaves uncovered, the joinings
# from P to kinds holding z number pi(P) (each such layer is covered by exactly one neighbour); the joinings from P number K pi(P) in all.
# Every true solution gives one of these; the converse need not hold (a table of pairs need not come from whole configurations).
# So "NO" here is a (simpler) proof that no finite graph exists; "yes" proves nothing by itself.
import sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
K = int(sys.argv[1]); HMIN = int(sys.argv[2]); HMAX = int(sys.argv[3])
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def decide(h):
    T = types(h); n = len(T); ix = {P: i for i, P in enumerate(T)}
    unc = []
    for P in T:
        cov = set()
        for z in P: cov |= {z - 1, z, z + 1}
        unc.append([z for z in range(1, h + 1) if z not in cov])
    U = [set(u) for u in unc]
    pair = {}                                         # unordered pair (i <= j) -> column
    for i, P in enumerate(T):
        for j in range(i, n):
            if set(T[j]) <= U[i] and (i != j or not P): pair[(i, j)] = n + len(pair)
    ncol = n + len(pair); rows = []; cols = []; vals = []; R = 0
    nb = [[] for _ in range(n)]
    for (i, j), c in pair.items():
        nb[i].append((j, c))
        if i != j: nb[j].append((i, c))
    for i in range(n):
        for z in unc[i]:
            for j, c in nb[i]:
                if z in T[j]: rows.append(R); cols.append(c); vals.append(1.0)
            rows.append(R); cols.append(i); vals.append(-1.0); R += 1
        for j, c in nb[i]: rows.append(R); cols.append(c); vals.append(1.0)
        rows.append(R); cols.append(i); vals.append(-float(K)); R += 1
    for i in range(n): rows.append(R); cols.append(i); vals.append(1.0)
    b = np.zeros(R + 1); b[R] = 1
    A = coo_matrix((vals, (rows, cols)), shape=(R + 1, ncol)).tocsr()
    res = linprog(np.zeros(ncol), A_eq=A, b_eq=b, bounds=(0, None), method='highs', options={'time_limit': 900.0})
    return res.status, n, len(pair), R
for h in range(HMIN, HMAX + 1):
    t0 = time.time(); st, n, m, R = decide(h)
    print('k = %d, h = %d, pair form: %d kinds, %d pairs, %d conditions; %s (%.0f s)' % (K, h, n, m, R,
          {0: 'a table of pairs exists', 2: 'NO table of pairs: no finite graph', 1: 'time limit: not decided'}.get(st, 'status %d' % st), time.time() - t0), flush=True)
