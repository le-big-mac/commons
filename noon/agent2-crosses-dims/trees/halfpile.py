# halfpile.py K LMIN LMAX [SECONDS] : the pile that has a floor and no ceiling (layers 1, 2, 3, ...), with a restricted family of
# columns: a column's code vertices are any pattern on layers 1..L (members three apart at least), and above layer L either nothing
# or one whole residue class modulo 3, for ever.  The question: can the joinings between the kinds of column balance, with K
# neighbours at every point?  (If so: a finite graph X with K neighbours at every point and a perfect code of X times the one-way
# endless path; and, gluing a floor piece to a mirrored ceiling piece through the period-3 middle, of X' times a path of every
# large enough length.)  The rule is checked on layers 1..L+5; above that it repeats with period 3.
# THE ANSWER IS NO, AND MUST BE: over a finite graph with K >= 2 neighbours at every point the one-way endless pile has no perfect packing
# at all (the share of the points with a centre in layer 1 would be irrational: section 14 of the write-up).  Kept as the idea that failed
# on the way to five.py.
import sys, time, json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
K = int(sys.argv[1]); LMIN = int(sys.argv[2]); LMAX = int(sys.argv[3]); LIMIT = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
SAVE = sys.argv[5] if len(sys.argv) > 5 else None
def family(L):
    pats = []
    def rec(start, cur):
        pats.append(tuple(cur))
        for z in range(start, L + 1): rec(z + 3, cur + [z])
    rec(1, [])
    fam = []
    for b in pats:
        fam.append((b, None))
        for r in range(3):
            if b and (L + 1 + r) - b[-1] < 3: continue
            fam.append((b, r))
    return fam
def window(t, L, top):
    b, r = t; s = list(b)
    if r is not None: s += list(range(L + 1 + r, top + 1, 3))
    return tuple(s)
def configurations(L, k):
    M = L + 6; fam = family(L); full = [set(window(t, L, M)) for t in fam]
    restr = {window(t, L, M - 1): i for i, t in enumerate(fam)}; assert len(restr) == len(fam)
    conf = []
    for i, t in enumerate(fam):
        W = full[i]; U = [z for z in range(1, M) if z - 1 not in W and z not in W and z + 1 not in W]
        res = set(); slots = [[] for _ in range(k)]
        def rec(j):
            if j == len(U):
                key = tuple(sorted(tuple(s) for s in slots))
                if all(s in restr for s in key): res.add(key)
                return
            z = U[j]; seen_empty = False
            for s in slots:
                if z >= L + 4:
                    if not s or s[-1] != z - 3: continue
                elif not s:
                    if seen_empty: continue
                    seen_empty = True
                elif z - s[-1] < 3: continue
                s.append(z); rec(j + 1); s.pop()
        rec(0)
        for key in res: conf.append((i, tuple(sorted(restr[s] for s in key))))
    return fam, conf
def decide(L, k):
    fam, conf = configurations(L, k); rows = []; cols = []; vals = []; pix = {}
    for n, (i, nb) in enumerate(conf):
        cnt = {}
        for j in nb:
            if j != i: cnt[j] = cnt.get(j, 0) + 1
        for j, c in cnt.items():
            key = (i, j) if i < j else (j, i); r = pix.setdefault(key, len(pix))
            rows.append(r); cols.append(n); vals.append(float(c if i < j else -c))
    n = len(conf); R = len(pix)
    if n == 0: return 2, fam, conf, R, None
    rows += [R] * n; cols += list(range(n)); vals += [1.0] * n
    A = coo_matrix((vals, (rows, cols)), shape=(R + 1, n)).tocsr(); b = np.zeros(R + 1); b[R] = 1
    res = linprog(np.zeros(n), A_eq=A, b_eq=b, bounds=(0, None), method='highs', options={'time_limit': LIMIT})
    return res.status, fam, conf, R, (res.x if res.status == 0 else None)
if __name__ == '__main__':
    for L in range(LMIN, LMAX + 1):
        t0 = time.time(); st, fam, conf, R, x = decide(L, K)
        print('k = %d, patterns on layers 1..%d: %d kinds of column, %d configurations, %d balance conditions; %s (%.0f s)' % (K, L, len(fam), len(conf), R,
              {0: 'a solution: the joinings can balance', 2: 'NO solution', 1: 'time limit: not decided'}.get(st, 'status %d' % st), time.time() - t0), flush=True)
        if st == 0 and SAVE:
            used = [(conf[n], float(x[n])) for n in range(len(conf)) if x[n] > 1e-9]
            json.dump({'k': K, 'L': L, 'family': [[list(b), r] for b, r in fam], 'used': [[i, list(nb), w] for (i, nb), w in used]}, open(SAVE % L, 'w'))
            print('   %d configurations carry weight; saved %s' % (len(used), SAVE % L), flush=True)
