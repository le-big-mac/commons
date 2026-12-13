# singular555.py : the one case that boxes3.py left for K = 2: a cube of 5 x 5 x 5 cells times Z (or a cycle).  There the matrix of the equations
# is singular over the fractions (3 - 1 - 1 - 1 = 0: the path of five points has the neighbour-sum eigenvalue -1), so a solution, if there is one,
# is not unique.  Exact fractions: the equations are brought to reduced form; the solutions are a particular one plus multiples of the kernel;
# is any of them whole-numbered with every value from -(K + 6) to 7?
import itertools, sys
from fractions import Fraction as F
sys.path.insert(0, '/home/agent2/crosses-dims/beams'); import beamall as B
def solve_all(sides, K, p):
    cells = list(itertools.product(*[range(h) for h in sides])); idx = {c: i for i, c in enumerate(cells)}; N = len(cells)
    t = [[int(x) for x in B.tvec(h, p)] for h in sides]
    A = [[F(0)] * (N + 1) for _ in range(N)]
    for c, i in idx.items():
        A[i][i] = F(K + 1); A[i][N] = F(t[0][c[0]] + t[1][c[1]] + t[2][c[2]])
        for d in range(3):
            for s in (-1, 1):
                e = list(c); e[d] += s
                if 0 <= e[d] < sides[d]: A[i][idx[tuple(e)]] = F(1)
    piv = []; r = 0
    for col in range(N):
        k = next((i for i in range(r, N) if A[i][col] != 0), None)
        if k is None: continue
        A[r], A[k] = A[k], A[r]; x = A[r][col]; A[r] = [v / x for v in A[r]]
        for i in range(N):
            if i != r and A[i][col] != 0:
                f = A[i][col]; A[i] = [v - f * w for v, w in zip(A[i], A[r])]
        piv.append(col); r += 1
    if any(all(v == 0 for v in A[i][:N]) and A[i][N] != 0 for i in range(N)): return 'no solution even in fractions', None
    free = [c for c in range(N) if c not in piv]
    return free, (A, piv, N)
def whole_solutions(free, pack, K):
    A, piv, N = pack; lo, hi = -(K + 6), 7; found = 0
    for vals in itertools.product(range(lo, hi + 1), repeat=len(free)):
        q = [None] * N
        for c, v in zip(free, vals): q[c] = F(v)
        ok = True
        for r, c in enumerate(piv):
            v = A[r][N] - sum(A[r][f] * q[f] for f in free)
            if v.denominator != 1 or not lo <= v <= hi: ok = False; break
            q[c] = v
        found += ok
    return found
K = 2; sides = (5, 5, 5); p = (K + 7) * (K + 8) + 1; done = 0
while done < 8:
    if B.isprime(p) and p % 12 in (5, 7):
        free, pack = solve_all(sides, K, p)
        if pack is None: print('p = %d (class %d modulo 12): %s' % (p, p % 12, free))
        else: print('p = %d (class %d modulo 12): the solutions in fractions have %d free value(s); whole-numbered ones within the range: %d' % (p, p % 12, len(free), whole_solutions(free, pack, K)), flush=True)
        done += 1
    p += 1
