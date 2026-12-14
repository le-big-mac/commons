# vt-search.py FILE K H : which vertex-transitive graphs of a census file (graph6, one a line; plain or gzipped, or a member "TAR:NAME" of
# a tar file) with K neighbours at every point have a perfect packing of crosses in H layers?  Two searches written apart: (1) an exact
# cover search (every cell of the pile in exactly one cross; Knuth's Algorithm X on dictionaries), with the first cross's centre tried
# over one point only in each layer (all points are alike); (2) a mixed-integer program (scipy's HiGHS) for the same equations.  A
# packing found is checked from the definition.  The file is DATA: it is read, never run.
import gzip, sys, tarfile
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
FILE, K, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def lines(path):
    if ':' in path:
        tar, name = path.split(':', 1); raw = tarfile.open(tar).extractfile(name).read()
    else: raw = open(path, 'rb').read()
    if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
    return [l for l in raw.decode('ascii').split('\n') if l]
def graph6(s):
    b = [ord(c) - 63 for c in s]; assert 0 <= b[0] <= 62; n = b[0]; bits = []
    for x in b[1:]: bits += [(x >> i) & 1 for i in (5, 4, 3, 2, 1, 0)]
    nbr = [[] for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: nbr[i].append(j); nbr[j].append(i)
            k += 1
    return nbr
def components(nbr):
    seen = set(); c = 0
    for s in range(len(nbr)):
        if s in seen: continue
        c += 1; todo = [s]; seen.add(s)
        while todo:
            u = todo.pop()
            for w in nbr[u]:
                if w not in seen: seen.add(w); todo.append(w)
    return c
def cover(nbr, h):
    n = len(nbr); cells = [(v, z) for v in range(n) for z in range(1, h + 1)]
    Y = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    def select(X, r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(X, r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    sol = []
    def solve(X):
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in list(X[c]):
            sol.append(r); cols = select(X, r)
            if solve(X): return True
            deselect(X, r, cols); sol.pop()
        return False
    return sorted(sol) if solve(X) else None
def program(nbr, h):
    n = len(nbr); idx = lambda v, z: v * h + (z - 1); rows = []; cols = []
    for v in range(n):
        for z in range(1, h + 1):
            r = idx(v, z)
            for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h]: rows.append(r); cols.append(idx(*c))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n * h, n * h)).tocsr()
    res = milp(np.zeros(n * h), constraints=LinearConstraint(A, 1, 1), integrality=np.ones(n * h), bounds=Bounds(0, 1))
    return res.status
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
G = [graph6(s) for s in lines(FILE)]; hits = []; conn = 0; agree = 0
for i, nbr in enumerate(G):
    assert all(len(r) == K for r in nbr), 'a graph whose points have not all %d neighbours' % K
    c = components(nbr); conn += (c == 1); code = cover(nbr, H); st = program(nbr, H)
    assert (code is not None) == (st == 0) and st in (0, 2), ('the two searches disagree', i, st); agree += 1
    if code is not None:
        assert check(nbr, H, code); hits.append((i + 1, c))
        print('   graph %d of the file (%s): a perfect packing in %d layers, %d centres; checked from the definition' % (i + 1, 'connected' if c == 1 else '%d pieces' % c, H, len(code)), flush=True)
print('%s: %d graphs on %d points with %d neighbours at every point (%d connected); with a perfect packing in %d layers: %d (connected: %d); the two searches agree on all %d' % (
      FILE.split('/')[-1], len(G), len(G[0]), K, conn, H, len(hits), sum(1 for _, c in hits if c == 1), agree))
