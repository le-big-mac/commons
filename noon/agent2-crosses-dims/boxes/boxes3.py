# boxes3.py SMAX KMAX : an exploration with THREE bounded directions.  A box of sides h1 <= h2 <= h3 (all from 3 to SMAX here; a side of 1 or 2 is
# a case of fewer bounded directions over a larger group) times the Cayley graph of an abelian group with K steps.  The same argument gives, for a
# perfect packing and a prime p above (K + 7)(K + 8) and above every 2(h + 1): a whole-numbered q on the box, every value from -(K + 6) to 7, with
#     (K + 1) q + (sum of q over the neighbours in the box) = t,   t(z) = (v_1 - v_p)(z1) + (v_1 - v_p)(z2) + (v_1 - v_p)(z3).
# For which (sides, K) does some prime have NO such q (then no perfect packing)?  The equations are solved modulo a large prime, the solution
# lifted into the range and put into the equations over the whole numbers, as in beams/beamall.py (whose pieces are used).
import itertools, sys
import numpy as np
sys.path.insert(0, '/home/agent2/crosses-dims/beams'); import beamall as B
def matrix(sides, K):
    cells = list(itertools.product(*[range(h) for h in sides])); idx = {c: i for i, c in enumerate(cells)}; N = len(cells)
    M = np.zeros((N, N), dtype=np.int64)
    for c, i in idx.items():
        M[i, i] = K + 1
        for d in range(3):
            for s in (-1, 1):
                e = list(c); e[d] += s
                if 0 <= e[d] < sides[d]: M[i, idx[tuple(e)]] = 1
    return cells, M
def verdict(sides, K, p, cells, M, PI):
    t = [B.tvec(h, p) for h in sides]
    if not any(x.any() for x in t): return 'trivial'
    rhs = np.array([int(t[0][c[0]] + t[1][c[1]] + t[2][c[2]]) for c in cells], dtype=np.int64)
    B.PI = PI; q = B.solve_mod(M.copy(), rhs.copy())
    if q is None: return 'singular'
    lo, hi = -(K + 6), 7; q = q % PI; L = np.where(q <= hi, q, q - PI)
    if not ((L >= lo) & (L <= hi)).all(): return 'refuted'
    return 'fits' if (M @ L == rhs).all() else 'refuted'
def settle(sides, K, tries=24):
    cells, M = matrix(sides, K); p = max((K + 7) * (K + 8), max(2 * (h + 1) for h in sides)) + 1; seen = {}; n = 0
    while n < tries:
        if B.isprime(p):
            v = verdict(sides, K, p, cells, M, 2147483647)
            if v == 'singular': v = verdict(sides, K, p, cells, M, 2147483629)
            if v == 'refuted': return p, seen
            seen[v] = seen.get(v, 0) + 1
            if v != 'trivial': n += 1
        p += 1
    return None, seen
SMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5; KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
for K in range(0, KMAX + 1):
    left = []; tot = 0
    for sides in itertools.combinations_with_replacement(range(3, SMAX + 1), 3):
        p, seen = settle(sides, K); tot += 1
        if p is None: left.append('%dx%dx%d %s' % (sides + (seen,)))
    print('K = %d, sides from 3 to %d: %d boxes tried; not refuted: %s' % (K, SMAX, tot, '; '.join(left) or 'none'), flush=True)
