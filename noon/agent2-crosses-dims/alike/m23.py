# m23.py : is there a network on 23 points with four lines at a point, a perfect packing in three layers, that the MATHIEU GROUP M23 makes?
# Why look: the paper's cubic example on 14 points is made by PGL(2, 13) acting on its 14 points, which is why the network with all points
# alike that covers it has only 2184 points.  For four lines the count of the layers asks for 23 points, and the groups that move 23 points
# transitively are few: the cyclic and affine ones (there an element that is no shift fixes a point, and shifts alone make an abelian
# group, which the theorem forbids), M23, and all the even or all the rearrangements.  If two elements
# s, t of M23 give a network on the 23 points (x is joined to s x, s^-1 x, t x, t^-1 x) that can be packed, then the Cayley graph of M23
# with the connection set {s, s^-1, t, t^-1}, on 10,200,960 points, can be packed too.
# Which s, t: a fixed point of s would be joined to itself twice, and a point that has no centre over it must have exactly one neighbour
# with a centre in each of the three layers and ONE other incidence: so s and t move every point (orders 23, 14 or 15 in M23; an element
# of order 2 fixes seven points, so no connection set with an element of order 2 will do).  Where s x = t x or s x = s^-1 x the line is
# doubled, and each of the four incidences is counted (an s with a ring of two cannot come from a network without doubled lines; such s
# are tried all the same).  Up to the symmetries of M23, s is one element
# of each of these orders (the two classes of each order are inverse to each other), and t is any element that moves every point.
#   1. every element of M23, from sympy's base and strong generators (checked: 10,200,960 different ones);
#   2. the eigenvalue test on the 23 by 23 table of joinings (-1, -1 + sqrt 2, -1 - sqrt 2 must be eigenvalues);
#   3. an exact cover search on what passes (a point with a doubled line cannot carry a centre); a packing found is checked from the definition.
import sys, time, math
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
def check(nbr, h, code):                    # from the definition: every cell has exactly one centre among itself, its neighbours in the layer (each line counted) and the cells below and above
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
t0 = time.time(); N = 23
def from_cycles(cycles):
    p = list(range(N))
    for c in cycles:
        for i, x in enumerate(c): p[x - 1] = c[(i + 1) % len(c)] - 1
    return p
a = from_cycles([list(range(1, 24))]); b = from_cycles([(3, 17, 10, 7, 9), (4, 13, 14, 19, 5), (8, 18, 11, 12, 23), (15, 20, 22, 21, 16)])
G = PermutationGroup([Permutation(a), Permutation(b)]); assert G.order() == 10200960
base = G.base; T = [np.array([p.array_form for p in t.values()], dtype=np.uint8) for t in G.basic_transversals]; assert [len(t) for t in T] == [23, 22, 21, 20, 16, 3]
cur = T[-1]
for U in reversed(T[:-1]): cur = U[:, cur.astype(np.intp)].reshape(-1, N)          # first the deeper element, then the one of U (sympy's g = u_m * ... * u_1)
ALL = cur; del cur
key = np.zeros(len(ALL), dtype=np.int64)
for bp in base: key = key * N + ALL[:, bp]
assert len(ALL) == 10200960 and len(np.unique(key)) == 10200960 and all(sorted(r.tolist()) == list(range(N)) for r in ALL[::400000]), 'the elements are not all different'
del key
moves_all = (ALL != np.arange(N, dtype=np.uint8)[None, :]).all(axis=1); F = ALL[moves_all]
print('M23: %d elements; %d of them move every point (%.0f s)' % (len(ALL), len(F), time.time() - t0), flush=True)
def cycle_type(p):
    seen = [False] * N; out = []
    for s in range(N):
        if not seen[s]:
            l = 0; x = s
            while not seen[x]: seen[x] = True; x = p[x]; l += 1
            out.append(l)
    return tuple(sorted(out))
types = {}
for r in F[:: max(1, len(F) // 3000)]:
    ct = cycle_type(r.tolist()); types.setdefault(ct, r.copy())
print('cycle types of the elements that move every point (in a sample of 3000): %s' % sorted(types), flush=True)
assert set(types) == {(23,), (2, 7, 14), (3, 5, 15)}
def cover_multi(nbr, h, limit):             # an exact cover search (Knuth's Algorithm X on dictionaries), for a network that may have doubled lines: a point with one carries no centre
    cells = [(v, z) for v in range(len(nbr)) for z in range(1, h + 1)]
    Yall = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    Y = {c: it for c, it in Yall.items() if len(set(it)) == len(it)}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    sol = []
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    def solve():
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            sol.append(r); cols = select(r)
            if solve(): return True
            deselect(r, cols); sol.pop()
        return False
    return sorted(sol) if solve() else None
# the search routine tried on the known network of 23 points (it must find its packing)
import json
ex = json.load(open('/home/agent2/crosses-dims/trees/finite-4-3.json')); cd = cover_multi(ex['neighbours'], 3, 10); assert cd is not None and check(ex['neighbours'], 3, cd)
exA = np.zeros((N, N));
for v, r in enumerate(ex['neighbours']):
    for u in r: exA[v, u] += 1
NEED = np.array([-1.0, -1 + 2 ** 0.5, -1 - 2 ** 0.5]); evx = np.linalg.eigvalsh(exA); assert all(np.min(np.abs(evx - x)) < 1e-7 for x in NEED)
print('the known network of 23 points: passes the eigenvalue test, and the search finds a packing of %d centres' % len(cd), flush=True)
I = np.arange(N); found = 0; CH = 40000
for ct, s in sorted(types.items()):
    s = s.astype(np.int64); As = np.zeros((N, N)); As[I, s] += 1; As[s, I] += 1; passed = 0; packings = 0; t1 = time.time()
    for lo in range(0, len(F), CH):
        t = F[lo:lo + CH].astype(np.int64); c = len(t); B = np.broadcast_to(As, (c, N, N)).copy()
        B[np.arange(c)[:, None], I[None, :], t] += 1; B[np.arange(c)[:, None], t, I[None, :]] += 1
        ev = np.linalg.eigvalsh(B); ok = np.all(np.min(np.abs(ev[:, :, None] - NEED[None, None, :]), axis=1) < 1e-7, axis=1)
        for q in np.nonzero(ok)[0]:
            passed += 1; tt = t[q]; ti = np.argsort(tt); si = np.argsort(s)
            nbr = [[int(s[x]), int(si[x]), int(tt[x]), int(ti[x])] for x in range(N)]
            cd = cover_multi(nbr, 3, 10)
            if cd is not None:
                assert check(nbr, 3, cd); packings += 1; found += 1
                if packings <= 5: print('   A PERFECT PACKING IN THREE LAYERS (%d centres, checked from the definition): s = %s, t = %s' % (len(cd), s.tolist(), tt.tolist()), flush=True)
    print('s of cycle type %s: %d elements t that move every point; %d pass the eigenvalue test; with a packing in three layers: %d (%.0f s)' % (ct, len(F), passed, packings, time.time() - t1), flush=True)
print('M23 on its 23 points, four lines, three layers: networks with a packing: %d' % found)
