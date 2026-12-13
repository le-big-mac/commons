# direct.py : a search that knows nothing of the argument, held against the argument's criterion.
# For many small graphs X that are Cayley graphs of abelian groups (circulants, cubes, tori; degree k) and h layers, it looks through
# every arrangement for a perfect packing of X x path(h) (every cell has exactly one centre among itself and its neighbours).
# The argument says: if k >= 2 and h >= 3 there is none; and wherever one exists, every class of primes must "fit" (rho.py's criterion, a = k + 1).
import itertools, sys
from fractions import Fraction as F
from math import gcd
sys.setrecursionlimit(10000)
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def fits_all(h, a):
    m = h + 1
    for r in range(1, 2 * m):
        if gcd(r, 2 * m) != 1: continue
        rhs = [a + w(z + r, m) + w(z - r, m) for z in range(1, h + 1)]
        cp = [F(0)] * h; dp = [F(0)] * h; cp[0] = F(1, a); dp[0] = F(rhs[0], a)
        for i in range(1, h):
            den = a - cp[i - 1]; cp[i] = F(1) / den; dp[i] = (rhs[i] - dp[i - 1]) / den
        y = [F(0)] * h; y[-1] = dp[-1]
        for i in range(h - 2, -1, -1): y[i] = dp[i] - cp[i] * y[i + 1]
        if not all(t.denominator == 1 and -2 <= t <= a + 2 for t in y): return False
    return True
def packing(elems, add, S, h):
    """one perfect packing of Cay(group, S) x path(h), or None; plain backtracking on the first cell not yet covered"""
    idx = {}; cells = []
    for g in elems:
        for z in range(h): idx[(g, z)] = len(cells); cells.append((g, z))
    ball = []
    for (g, z) in cells:
        b = {idx[(g, z)]} | {idx[(add(g, s), z)] for s in S}
        if z > 0: b.add(idx[(g, z - 1)])
        if z < h - 1: b.add(idx[(g, z + 1)])
        ball.append(sorted(b))
    N = len(cells); covered = [False] * N; chosen = []; steps = [0]
    def go(start):
        steps[0] += 1
        if steps[0] > 4000000: raise RuntimeError('too long')
        v = start
        while v < N and covered[v]: v += 1
        if v == N: return True
        for u in ball[v]:
            if any(covered[x] for x in ball[u]): continue
            for x in ball[u]: covered[x] = True
            chosen.append(u)
            if go(v + 1): return True
            chosen.pop()
            for x in ball[u]: covered[x] = False
        return False
    return [cells[u] for u in chosen] if go(0) else None
graphs = []
for L in range(2, 13):                                   # circulants: every symmetric connection set for L <= 9, some beyond
    half = [s for s in range(1, L // 2 + 1)]
    subsets = [c for r in range(1, len(half) + 1) for c in itertools.combinations(half, r)]
    if L > 9: subsets = [c for c in subsets if len(c) <= 2]
    for c in subsets:
        S = sorted(set(c) | {(L - s) % L for s in c})
        graphs.append(('Z_%d, steps %s' % (L, ','.join(map(str, c))), list(range(L)), (lambda g, s, L=L: (g + s) % L), S))
for k in range(1, 5):                                    # cubes
    el = list(itertools.product((0, 1), repeat=k)); S = [tuple(1 if i == j else 0 for i in range(k)) for j in range(k)]
    graphs.append(('cube of %d' % k, el, (lambda g, s: tuple((x + y) % 2 for x, y in zip(g, s))), S))
for L1, L2 in ((3, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5), (3, 6), (4, 6)):   # tori
    el = list(itertools.product(range(L1), range(L2))); S = [(1, 0), (L1 - 1, 0), (0, 1), (0, L2 - 1)]
    graphs.append(('torus %dx%d' % (L1, L2), el, (lambda g, s, L1=L1, L2=L2: ((g[0] + s[0]) % L1, (g[1] + s[1]) % L2)), S))
found = {}; tried = 0; skipped = 0; against_theorem = []; against_criterion = []; deg1 = []
for name, el, add, S in graphs:
    k = len(S); assert len(set(S)) == k
    for h in range(1, 8):
        if len(el) * h > 110: continue
        try: P = packing(el, add, S, h)
        except RuntimeError: skipped += 1; continue
        tried += 1
        if P is not None:
            found[(name, h)] = P
            if k >= 2 and h >= 3: against_theorem.append((name, h))
            if not fits_all(h, k + 1): against_criterion.append((name, h))
            if k == 1: deg1.append((name, h))
print('graphs: %d (circulants on 2 to 12 points, cubes of 1 to 4, eight tori); searches run to the end: %d; given up as too long: %d' % (len(graphs), tried, skipped))
print('perfect packings found: %d;  with h = 1: %d, h = 2: %d, h >= 3: %d' % (len(found), sum(1 for (_, h) in found if h == 1), sum(1 for (_, h) in found if h == 2), sum(1 for (_, h) in found if h >= 3)))
print('found with degree >= 2 and h >= 3 (the theorem says none): %s' % (against_theorem or 'none'))
print('found where some class of primes does not fit (the argument says never): %s' % (against_criterion or 'none'))
print('found with degree 1 (pairs of points; the argument does not reach them): %s' % ', '.join('%s h=%d' % t for t in deg1))
