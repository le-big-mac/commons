# finite.py KMAX HMAX : is there a FINITE graph with k neighbours at every point whose product with a path of h points has a perfect code?
# On the endless tree the answer for k >= 4 is yes for every h (trees have room: nothing has to balance).  A finite graph must BALANCE: count
# the joinings between points of type P and points of type Q from P's side and from Q's side; the two counts are equal.  A point's
# "configuration" is its type (the set of layers with a code vertex over it) with the types of its k neighbours (which must split the layers
# its own column leaves uncovered).  Unknowns: the share of the points that has each configuration.  Conditions: the shares are not negative,
# they sum to one, and for every two different types P, Q:  sum over configurations (P, m) of share * (how often Q stands in m)
#                                                         = sum over configurations (Q, m') of share * (how often P stands in m').
# If these have a solution, a finite graph exists (take many points with those shares and join the half-joinings up; possibly a multigraph;
# a simple graph for large enough numbers is the usual thing, not shown here).  If they have none, NO finite graph exists.
# The linear program is solved in floating point (HiGHS, through scipy): a "no" here is an indication, a proof needs exact arithmetic.
import itertools, sys
import numpy as np
from scipy.optimize import linprog
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5; HMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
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
    T = types(h); tix = {P: i for i, P in enumerate(T)}
    conf = [(P, m) for P in T for m in sorted(splits(left_over(P, h), k))]; n = len(conf)
    pairs = [(i, j) for i in range(len(T)) for j in range(i + 1, len(T))]; pix = {p: r for r, p in enumerate(pairs)}
    A = np.zeros((len(pairs) + 1, n)); b = np.zeros(len(pairs) + 1)
    for c, (P, m) in enumerate(conf):
        i = tix[P]
        for Q in m:
            j = tix[Q]
            if i == j: continue
            if i < j: A[pix[(i, j)], c] += 1
            else: A[pix[(j, i)], c] -= 1
        A[len(pairs), c] = 1
    b[len(pairs)] = 1
    keep = [r for r in range(len(pairs) + 1) if np.any(A[r])]
    res = linprog(np.zeros(n), A_eq=A[keep], b_eq=b[keep], bounds=[(0, None)] * n, method='highs')
    return res.status == 0, len(T), n, (res.x if res.status == 0 else None), conf
if __name__ == '__main__':
    for k in range(2, KMAX + 1):
        row = []
        for h in range(1, HMAX + 1):
            ok, nt, nc, x, conf = decide(k, h); row.append('%d:%s' % (h, 'yes' if ok else 'NO'))
        print('k = %d neighbours: a finite graph with a perfect code times P_h, by the balance of joinings, for h = 1..%d: %s' % (k, HMAX, ' '.join(row)), flush=True)
