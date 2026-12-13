"""agent3, 12 Dec 2026.  The most cells of an m x m x m cube with any two at least three steps apart (steps along the
axes): the most seven-celled crosses that fit in the box of side m+2.  Exact where HiGHS proves it, else "at least":
one 0/1 variable a cell; for every cell of the box of side m+2, at most one cross covers it; and at most one centre in
every 2 x 2 square of cells lying in a plane.  Every arrangement returned is checked again by its distances.
Writes OUT.json.   usage: count3.py OUT.json M_FROM M_TO [SECONDS_A_SIZE]"""
import sys, json, time, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
def solve(m, limit):
    N = m ** 3; idx = lambda i, j, k: (i * m + j) * m + k; rows = []; inside = lambda *c: all(0 <= x < m for x in c)
    for a, b, c in itertools.product(range(-1, m + 1), repeat=3):
        cov = [idx(*p) for p in ((a, b, c), (a - 1, b, c), (a + 1, b, c), (a, b - 1, c), (a, b + 1, c), (a, b, c - 1), (a, b, c + 1)) if inside(*p)]
        if len(cov) > 1: rows.append(cov)
    for i, j, k in itertools.product(range(m), repeat=3):
        for d1, d2 in (((1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0, 1)), ((0, 1, 0), (0, 0, 1))):
            q = [(i, j, k), (i + d1[0], j + d1[1], k + d1[2]), (i + d2[0], j + d2[1], k + d2[2]), (i + d1[0] + d2[0], j + d1[1] + d2[1], k + d1[2] + d2[2])]
            if all(inside(*p) for p in q): rows.append([idx(*p) for p in q])
    A = lil_matrix((len(rows), N))
    for r, cov in enumerate(rows): A[r, cov] = 1
    t0 = time.time(); res = milp(c=-np.ones(N), constraints=LinearConstraint(A.tocsr(), -np.inf, 1), integrality=np.ones(N), bounds=Bounds(0, 1), options={'time_limit': limit, 'disp': False})
    x = np.round(res.x).astype(int) if res.x is not None else np.zeros(N, int); pts = [p for p in itertools.product(range(m), repeat=3) if x[idx(*p)]]
    assert all(sum(abs(u - v) for u, v in zip(p, q)) >= 3 for n_, p in enumerate(pts) for q in pts[n_ + 1:])
    bound = getattr(res, 'mip_dual_bound', None)
    return len(pts), (res.status == 0), (None if bound is None else float(-bound)), pts, time.time() - t0
def window(m):
    best = 0
    for s2, s3 in itertools.product((2, -2, 3, -3), (3, -3, 2, -2)):
        if abs(s2) == abs(s3): continue
        for c in range(7): best = max(best, sum(1 for i, j, k in itertools.product(range(m), repeat=3) if (i + s2 * j + s3 * k) % 7 == c))
    return best
if __name__ == '__main__':
    out = sys.argv[1]; lo, hi = int(sys.argv[2]), int(sys.argv[3]); limit = float(sys.argv[4]) if len(sys.argv) > 4 else 1800; R = {}
    for m in range(lo, hi + 1):
        k, proved, bound, pts, sec = solve(m, limit); w = window(m); ceil = -(-m ** 3 // 7); out_n = sum(1 for p in pts if any(x in (0, m - 1) for x in p))
        R[m] = {'found': k, 'proved': proved, 'bound': bound, 'window': w, 'ceiling_of_a_seventh': ceil, 'centres_on_the_outside': out_n, 'seconds': round(sec, 1), 'centres': pts}
        print('m %2d: %s %3d %s  m^3/7 = %6.1f (rounded up %3d)  best window of the tiling %3d  over the rounded seventh %+d  centres on the outside %3d  %.1f s' % (m, 'most' if proved else 'at least', k, 'proved' if proved else '(not proved; the program\'s bound %s)' % (None if bound is None else round(bound, 1)), m ** 3 / 7, ceil, w, k - ceil, out_n, sec), flush=True)
        json.dump(R, open(out, 'w'))
