# beam.py : an exploration, NOT part of the note's proof.  Two bounded directions: an abelian Cayley graph of degree k (k = 0: one point)
# times a path of h1 points times a path of h2 points.  The same argument gives, for a perfect packing and a large prime p in the class r
# modulo L = lcm(2(h1+1), 2(h2+1)):  a whole-numbered q on the h1-by-h2 rectangle with
#     (k+1) q + (sum of q over the neighbours in the rectangle) = t,   t(z1, z2) = (v_1 - v_r)(z1) [for h1] + (v_1 - v_r)(z2) [for h2],
# every q from 1 - (k+5) to 1 + 4.  Here: for which (h1, h2, k) does some class r have NO such q (then no perfect packing)?
# For every such case the least prime of such a class above the argument's bounds is found, so that nothing leans on Dirichlet's theorem.
# And a plain search for packings on small cases, to hold against it.
import itertools, sys
from fractions import Fraction as F
from math import gcd
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def tvec(h, r):
    m = h + 1; return [w(z + 1, m) + w(z - 1, m) - w(z + r, m) - w(z - r, m) for z in range(1, h + 1)]
def solve(h1, h2, k, r):
    """'none' if the equations have no solution in whole numbers within the range; 'fits' if they have; 'singular' if not decided here"""
    n = h1 * h2; idx = lambda i, j: i * h2 + j; t1 = tvec(h1, r); t2 = tvec(h2, r)
    A = [[F(0)] * (n + 1) for _ in range(n)]
    for i in range(h1):
        for j in range(h2):
            row = A[idx(i, j)]; row[idx(i, j)] = F(k + 1); row[n] = F(t1[i] + t2[j])
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= i + di < h1 and 0 <= j + dj < h2: row[idx(i + di, j + dj)] = F(1)
    col = 0; piv = []
    for c in range(n):
        p = next((r_ for r_ in range(col, n) if A[r_][c] != 0), None)
        if p is None: return 'singular'
        A[col], A[p] = A[p], A[col]; pv = A[col][c]; A[col] = [x / pv for x in A[col]]
        for r_ in range(n):
            if r_ != col and A[r_][c] != 0:
                f = A[r_][c]; A[r_] = [x - f * y for x, y in zip(A[r_], A[col])]
        col += 1
    q = [A[i][n] for i in range(n)]
    return 'fits' if all(x.denominator == 1 and -(k + 4) <= x <= 5 for x in q) else 'none'
def classes(h1, h2, k):
    L = 2 * (h1 + 1) * 2 * (h2 + 1) // gcd(2 * (h1 + 1), 2 * (h2 + 1)); out = {}
    for r in range(1, L):
        if gcd(r, L) == 1: out[r] = solve(h1, h2, k, r)
    return out
def packing(elems, add, S, h1, h2):
    cells = [(g, i, j) for g in elems for i in range(h1) for j in range(h2)]; idx = {c: n for n, c in enumerate(cells)}; ball = []
    for (g, i, j) in cells:
        b = {idx[(g, i, j)]} | {idx[(add(g, s), i, j)] for s in S}
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= i + di < h1 and 0 <= j + dj < h2: b.add(idx[(g, i + di, j + dj)])
        ball.append(sorted(b))
    N = len(cells); covered = [False] * N; steps = [0]
    def go(v):
        steps[0] += 1
        if steps[0] > 3000000: raise RuntimeError
        while v < N and covered[v]: v += 1
        if v == N: return True
        for u in ball[v]:
            if any(covered[x] for x in ball[u]): continue
            for x in ball[u]: covered[x] = True
            if go(v + 1): return True
            for x in ball[u]: covered[x] = False
        return False
    return go(0)
HM = int(sys.argv[1]) if len(sys.argv) > 1 else 7
print('criterion: for h1 <= h2 <= %d and degree k: "refuted" if some class of primes has no whole-numbered q' % HM)
table = {}; named = {}
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
for k in range(0, 10):
    line = []
    for h1 in range(1, HM + 1):
        for h2 in range(h1, HM + 1):
            c = classes(h1, h2, k); vals = set(c.values())
            table[(h1, h2, k)] = 'refuted' if 'none' in vals else ('open (singular)' if 'singular' in vals else 'not refuted')
            assert vals <= {'singular'} or 'singular' not in vals          # the matrix is the same for every class: singular for all or for none
            if 'none' in vals:
                L = 2 * (h1 + 1) * 2 * (h2 + 1) // gcd(2 * (h1 + 1), 2 * (h2 + 1)); p = max((k + 5) * (k + 6), 2 * (h1 + 1), 2 * (h2 + 1)) + 1
                while not (isprime(p) and c.get(p % L) == 'none'): p += 1
                named[(h1, h2, k)] = p
    nr = sorted((h1, h2) for (h1, h2, kk), v in table.items() if kk == k and v != 'refuted')
    print('  k = %d: NOT refuted for (h1, h2) in %s' % (k, ', '.join('%dx%d%s' % (a, b, '' if table[(a, b, k)] == 'not refuted' else '?') for a, b in nr) or 'none'))
print('refuted cases: %d; for each the least prime of a refuting class above (k+5)(k+6) and above both 2(h+1) was found; the largest of these primes: %d' % (len(named), max(named.values())))
print('plain search on small cases (group, steps; rectangle), against the criterion:')
groups = [('one point', [0], (lambda g, s: g), []), ('Z_2, step 1', [0, 1], (lambda g, s: (g + s) % 2), [1]), ('Z_3, steps 1,2', [0, 1, 2], (lambda g, s: (g + s) % 3), [1, 2]),
          ('Z_4, steps 1,3', list(range(4)), (lambda g, s: (g + s) % 4), [1, 3]), ('Z_4, steps 1,2,3', list(range(4)), (lambda g, s: (g + s) % 4), [1, 2, 3]),
          ('Z_5, steps 1,4', list(range(5)), (lambda g, s: (g + s) % 5), [1, 4]), ('Z_6, steps 1,5', list(range(6)), (lambda g, s: (g + s) % 6), [1, 5]), ('Z_5, steps 1,2,3,4', list(range(5)), (lambda g, s: (g + s) % 5), [1, 2, 3, 4])]
bad = []; found = []; n_search = 0
for name, el, add, S in groups:
    k = len(S)
    for h1 in range(1, HM + 1):
        for h2 in range(h1, HM + 1):
            if len(el) * h1 * h2 > 100: continue
            try: P = packing(el, add, S, h1, h2)
            except RuntimeError: continue
            n_search += 1
            if P:
                found.append('%s %dx%d' % (name, h1, h2))
                if table[(h1, h2, k)] == 'refuted': bad.append((name, h1, h2))
print('  searches run to the end: %d; packings found: %d: %s' % (n_search, len(found), '; '.join(found)))
print('  packings found where the criterion says none (must be empty): %s' % (bad or 'none'))
