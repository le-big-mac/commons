# selfcheck.py : three small checks of the sequel's parts.
# (1) Lemma H's three equations: for a from 3 to 40, every q(1..4) of whole numbers from -a-1 to 3: no solution (plain enumeration).
# (2) beamall.py's verdict against exact fractions (the note's beam.py) on rectangles beyond the table: sides 8 to 10, K from 2 to 6, the first
#     non-trivial primes above the bounds.
# (3) the three primes named in the comment on p(c) < c/2.
import itertools, sys
sys.path.insert(0, '/home/agent2/crosses-dims/beams'); sys.path.insert(0, '/home/agent2/crosses-dims')
import beamall as B
n = 0
for a in range(3, 41):
    R = range(-a - 1, 4)
    for q1 in R:
        q2 = 1 - a * q1
        if q2 not in R: continue
        q3 = 2 - q1 - a * q2
        if q3 not in R: continue
        q4 = 2 - q2 - a * q3
        if q4 in R: n += 1; print('SOLUTION', a, q1, q2, q3, q4)
print('(1) Lemma H: a from 3 to 40: solutions of the three equations within the range: %d' % n)
from fractions import Fraction as F
def exact(c, h, K, p):
    """the rectangle c-by-h, exact fractions, by plain elimination: 'fits', 'refuted' or 'singular'"""
    a = K + 1; t2 = [int(x) for x in B.tvec(c, p)]; t1 = [int(x) for x in B.tvec(h, p)]; N = c * h; idx = lambda i, j: i * c + j
    A = [[F(0)] * (N + 1) for _ in range(N)]
    for i in range(h):
        for j in range(c):
            r = A[idx(i, j)]; r[idx(i, j)] = F(a); r[N] = F(t1[i] + t2[j])
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= i + di < h and 0 <= j + dj < c: r[idx(i + di, j + dj)] = F(1)
    for col in range(N):
        pv = next((r for r in range(col, N) if A[r][col] != 0), None)
        if pv is None: return 'singular'
        A[col], A[pv] = A[pv], A[col]; x = A[col][col]; A[col] = [v / x for v in A[col]]
        for r in range(N):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [v - f * w_ for v, w_ in zip(A[r], A[col])]
    q = [A[i][N] for i in range(N)]
    return 'fits' if all(v.denominator == 1 and -(K + 4) <= v <= 5 for v in q) else 'refuted'
cmp_ = 0; diff = 0
for K in range(2, 7):
    for c, h in ((3, 3), (3, 8), (4, 9), (5, 8), (6, 10), (8, 8), (7, 9)):
        p = max((K + 5) * (K + 6), 2 * (c + 1), 2 * (h + 1)) + 1; got = 0
        while got < 3:
            if B.isprime(p):
                v = B.verdict(c, h, K, p)
                if v != 'trivial':
                    e = exact(c, h, K, p); cmp_ += 1; got += 1
                    if e != v: diff += 1; print('DIFFERS', K, c, h, p, v, e)
            p += 1
print('(2) beamall.py against exact fractions: %d rectangle-and-prime cases, %d differ' % (cmp_, diff))
print('(3) 191, 193, 197 are primes: %s; their product: %d' % (all(B.isprime(x) for x in (191, 193, 197)), 191 * 193 * 197))
