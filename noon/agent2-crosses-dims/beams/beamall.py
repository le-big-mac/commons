# beamall.py K [CMAX] : every beam over an abelian Cayley graph of degree K, both sides 3 or more, settled by the criterion wherever the
# local form of the slab theorem does not already settle it.
#
# The two grounds (see the note): (i) THE SLAB, LOCALLY: if the smaller side is c >= 3 and the larger side is at least 2 p(c) + 1, where p(c) is
# the least prime above (a' + 2)(a' + 3), a' = K + 3, that is not +1 or -1 modulo 2(c + 1), then round a column in the middle of the larger side
# the beam looks, for p(c) steps, like a slab of c layers over (the graph times Z), and the theorem's proof needs no more: no perfect packing.
# (ii) THE REST, a finite list: 3 <= c <= h <= 2 p(c).  For each such pair this program looks for a prime p above (K + 5)(K + 6) and above
# 2(c + 1) and 2(h + 1) for which the equations (5) of the note,
#       (K + 1) q + (sum of q over the neighbours in the rectangle) = t,   t(z1, z2) = (v_1 - v_p)(z1) + (v_1 - v_p)(z2),
# have no solution in whole numbers from -(K + 4) to 5.  How: the equations are solved modulo a large prime PI (by shooting along the longer
# side: the first row of q determines the rest; a c-by-c system closes it).  If the matrix is invertible modulo PI the solution modulo PI is the
# only one, so a whole-numbered solution in the range would have to be its lift into the range; the lift is then put into the equations over
# the whole numbers.  Either an entry has no lift, or the lift fails an equation (then: REFUTED by this prime), or it satisfies all (FITS).
import sys, numpy as np
PI = 2147483647                                    # 2^31 - 1, a prime
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def tvec(h, p):
    m = h + 1; return np.array([w(z + 1, m) + w(z - 1, m) - w(z + p, m) - w(z - p, m) for z in range(1, h + 1)], dtype=np.int64)
def kmul(a, X):
    """(a + P) X for the path's neighbour sum P acting on the first index"""
    Y = a * X
    Y[1:] += X[:-1]; Y[:-1] += X[1:]
    return Y
def solve_mod(M, b):
    """M x = b modulo PI by elimination; None if M is singular modulo PI"""
    n = M.shape[0]; A = np.concatenate([M % PI, (b % PI).reshape(n, 1)], axis=1).astype(np.int64)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r, c] % PI), None)
        if piv is None: return None
        if piv != c: A[[c, piv]] = A[[piv, c]]
        inv = pow(int(A[c, c]), PI - 2, PI); A[c] = (A[c] * inv) % PI
        f = A[:, c].copy(); f[c] = 0
        nz = np.nonzero(f)[0]
        if len(nz): A[nz] = (A[nz] - (f[nz].reshape(-1, 1) * A[c].reshape(1, -1)) % PI) % PI
    return A[:, n]
def verdict(c, h, K, p):
    """'refuted', 'fits', 'trivial' (t = 0) or 'singular' for the c-by-h rectangle (c <= h), degree K, prime p"""
    a = K + 1; t2 = tvec(c, p); t1 = tvec(h, p)                       # rows i = 1..h (the longer side), each a vector over the shorter side
    if not t1.any() and not t2.any(): return 'trivial'
    I = np.eye(c, dtype=np.int64); Xp = np.zeros((c, c), dtype=np.int64); X = I.copy(); yp = np.zeros(c, dtype=np.int64); y = np.zeros(c, dtype=np.int64)
    for i in range(h):                                               # q_(i+1) = (t1[i] + t2) - (a + P) q_i - q_(i-1)
        Xn = (-kmul(a, X) - Xp) % PI; yn = (t1[i] + t2 - kmul(a, y) - yp) % PI; Xp, X, yp, y = X, Xn, y, yn
    q1 = solve_mod(X, (-y) % PI)
    if q1 is None: return 'singular'
    lo = -(K + 4); hi = 5
    def lift(v):
        v = v % PI; out = np.where(v <= hi, v, v - PI); return out if ((out >= lo) & (out <= hi)).all() else None
    rows = []; qp = np.zeros(c, dtype=np.int64); q = q1
    for i in range(h):
        L_ = lift(q)
        if L_ is None: return 'refuted'
        rows.append(L_); qn = (t1[i] + t2 - kmul(a, q) - qp) % PI; qp, q = q, qn
    Q = np.array(rows, dtype=np.int64)                               # h rows, c columns: the lift; now over the whole numbers
    lhs = a * Q; lhs[1:] += Q[:-1]; lhs[:-1] += Q[1:]; lhs[:, 1:] += Q[:, :-1]; lhs[:, :-1] += Q[:, 1:]
    return 'fits' if (lhs == t1.reshape(h, 1) + t2.reshape(1, c)).all() else 'refuted'
def settle(c, h, K, tries=40):
    """the least prime that refutes the pair, or None with what the primes tried gave"""
    p = max((K + 5) * (K + 6), 2 * (c + 1), 2 * (h + 1)) + 1; seen = {}; n = 0
    while n < tries:
        if isprime(p):
            v = verdict(c, h, K, p)
            if v == 'refuted': return p, seen
            seen[v] = seen.get(v, 0) + 1
            if v != 'trivial': n += 1
        p += 1
    return None, seen
def pc(c, K):
    a1 = K + 3; p = (a1 + 2) * (a1 + 3) + 1
    while not (isprime(p) and (2 * (c + 1)) % p != 0 and p % (2 * (c + 1)) not in (1, 2 * (c + 1) - 1)): p += 1
    return p
if __name__ == '__main__':
    if sys.argv[1] == 'test':                                        # against beam.py's table (exact fractions): sides to 7
        want = {2: {(3, 3)}}
        for K in range(2, 10):
            notref = set()
            for c in range(3, 8):
                for h in range(c, 8):
                    p, seen = settle(c, h, K)
                    if p is None: notref.add((c, h))
            print('K = %d, both sides from 3 to 7: not refuted: %s' % (K, sorted(notref) or 'none'), flush=True); assert notref == want.get(K, set())
        print('agrees with the table of beam.py'); sys.exit()
    K = int(sys.argv[1]); total = 0; open_ = []; biggest = 0; hmax = 0
    # Which smaller sides c have a pair in the finite list, that is c <= 2 p(c)?  Only small ones.  For c >= 4000 (and K <= 8, so that the bound
    # (a' + 2)(a' + 3) is at most 182): the primes between 182 and c/2 cannot all divide c + 1 (three of them, 191, 193 and 197, multiply to more
    # than 7 million, and for c beyond that there is a prime between c/4 and c/2 and one between c/8 and c/4, whose product exceeds c + 1);
    # one that does not is below 2(c + 1) - 1, so it is not +1 or -1 modulo 2(c + 1); hence p(c) < c/2.  Below 4000 the program looks.
    assert K <= 8
    ALLC = [c for c in range(3, 4000) if c <= 2 * pc(c, K)]; PMAX = max(pc(c, K) for c in ALLC); assert max(ALLC) <= 2 * PMAX < 2000
    cmin = int(sys.argv[2]) if len(sys.argv) > 2 else 3; cmax = int(sys.argv[3]) if len(sys.argv) > 3 else max(ALLC); sides = []
    for c in [c_ for c_ in ALLC if cmin <= c_ <= cmax]:
        P = pc(c, K)
        left = []; sides.append(c)
        for h in range(c, 2 * P + 1):
            p, seen = settle(c, h, K); total += 1
            if p is None: left.append((h, seen))
            else: biggest = max(biggest, p)
            hmax = max(hmax, h)
        open_ += [(c, h, s) for h, s in left]
        print('K = %d, smaller side %d: p(c) = %d; larger side from %d to %d: %d pairs, %d not refuted%s' % (K, c, P, c, 2 * P, 2 * P - c + 1, len(left), (': ' + ', '.join('%dx%d %s' % (c, h, s) for h, s in left)) if left else ''), flush=True)
    print('K = %d, smaller sides %d to %d (the whole list for this K has %d smaller sides, from 3 to %d): %d pairs tried, larger side to %d; not refuted: %s; the largest prime used: %d' % (K, sides[0], sides[-1], len(ALLC), max(ALLC), total, hmax, [(c_, h_) for c_, h_, _ in open_] or 'none', biggest))
