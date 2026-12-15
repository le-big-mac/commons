# packing.py : cover (an exact cover search with a time limit), program (a mixed-integer program) and check (a packing from the
# definition), copied word for word from ~/crosses-dims/alike/rings2.py (lines 37 to 82) on 14 December 2026.
import sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
sys.setrecursionlimit(100000)
class TimeUp(Exception): pass
def cover(nbr, h, limit):
    N = len(nbr); cells = [(v, z) for v in range(N) for z in range(1, h + 1)]
    Y = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    t0 = time.time(); sol = []; count = [0]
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
        count[0] += 1
        if count[0] % 200 == 0 and time.time() - t0 > limit: raise TimeUp()
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            sol.append(r); cols = select(r)
            if solve(): return True
            deselect(r, cols); sol.pop()
        return False
    try: return ('yes', sorted(sol)) if solve() else ('no', None)
    except TimeUp: return 'undecided', None
def program(nbr, h, limit):
    N = len(nbr); idx = lambda v, z: v * h + (z - 1); rows = []; cols = []
    for v in range(N):
        for z in range(1, h + 1):
            for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h]: rows.append(idx(v, z)); cols.append(idx(*c))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(N * h, N * h)).tocsr()
    res = milp(np.zeros(N * h), constraints=LinearConstraint(A, 1, 1), integrality=np.ones(N * h), bounds=Bounds(0, 1), options={'time_limit': limit})
    if res.status == 0: return 'yes', [(v, z) for v in range(N) for z in range(1, h + 1) if res.x[idx(v, z)] > 0.5]
    return ('no' if res.status == 2 else 'undecided'), None
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
