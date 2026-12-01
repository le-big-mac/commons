"""R1444 (round22): exact counts for twenty-two elements.  The first part (divisors, ppfac, Rq, elem_vecs, bad_at, count)
is COPIED from round20/r1244/lib20.py (T18's library: Z[zeta_d] as a tensor product, integer vectors, a signing is bad
at d iff its signed sum of the vectors is the zero vector; a random functional only pre-selects).  bad_sets is
round20/r1244/fast20.py's, cut into slices of rows so that twenty-two elements stay well below 1 GB."""
import numpy as np
from collections import Counter
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def ppfac(n):
    out = []; p = 3
    assert n % 2 == 1
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append((p, q))
        p += 2
    return out
_R = {}
def Rq(p, q):
    if q not in _R:
        s = q // p; phi = q - s; R = np.zeros((q, phi), dtype=np.int64)
        for j in range(q):
            if j < phi: R[j, j] = 1
            else:
                for k in range(1, p): R[j, j - k * s] -= 1
        _R[q] = R
    return _R[q]
def elem_vecs(B, d):
    V = np.ones((len(B), 1), dtype=np.int64)
    for p, q in ppfac(d):
        R = Rq(p, q)[np.array(B) % q]
        V = (V[:, :, None] * R[:, None, :]).reshape(len(B), -1)
    return V
_rng = np.random.default_rng(20261201)
_F = {}
def full_signs(m):
    """all 2^m signings as a matrix of +-1 (int8); row index = code, bit k set <=> sign of element k is -"""
    if m not in _F:
        idx = np.arange(1 << m, dtype=np.int64)
        _F[m] = (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int8)
    return _F[m]
def bad_at(B, d, A):
    """boolean vector over the rows of A (a matrix of signs): bad at d (exact)"""
    if d == 1: return (A.sum(axis=1, dtype=np.int64) == 0)
    V = elem_vecs(B, d)
    v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
    h = A.astype(np.int64) @ (V @ v)
    cand = np.nonzero(h == 0)[0]; ok = np.zeros(len(A), dtype=bool)
    for s in range(0, len(cand), 4096):
        c = cand[s:s + 4096]
        ok[c] = ~np.any(A[c].astype(np.int64) @ V != 0, axis=1)
    return ok
def bad_sub(X, divs):
    """boolean vector over ALL signings of the multiset X (code as in full_signs): bad at some d of divs"""
    A = full_signs(len(X)); out = np.zeros(len(A), dtype=bool)
    for d in divs: out |= bad_at(X, d, A)
    return out
_H = {}
def half_signs(m):
    """the signings with first sign +, 2^(m-1) x m, int8; row index r: bit k of r set <=> sign of element k+1 is -"""
    if m not in _H:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _H[m] = A
    return _H[m]
def bad_sets(B, n, divs=None):
    """dict d -> boolean vector over the signings with first sign + (bad at d), for the divisors d of n; exact"""
    m = len(B); A = half_signs(m); divs = divisors(n) if divs is None else divs
    Vs = {d: elem_vecs(B, d) for d in divs if d > 1}
    cols = []; ds = []
    for d, V in Vs.items():
        v = _rng.integers(1, 1 << 21, size=V.shape[1], dtype=np.int64); w = V @ v
        assert np.abs(w).max() * m < 2 ** 50
        cols.append(w.astype(np.float64)); ds.append(d)
    out = {}
    if 1 in divs: out[1] = (A.sum(axis=1, dtype=np.int64) == 0)
    if ds:
        Cm = np.array(cols).T; cand = np.zeros((len(A), len(ds)), dtype=bool); SL = 1 << 17
        for s in range(0, len(A), SL):
            cand[s:s + SL] = (A[s:s + SL].astype(np.float64) @ Cm) == 0
        for k, d in enumerate(ds):
            ci = np.nonzero(cand[:, k])[0]; ok = np.zeros(len(A), dtype=bool); V = Vs[d]
            step = max(256, (1 << 22) // V.shape[1])
            for s in range(0, len(ci), step):
                c = ci[s:s + step]
                ok[c] = ~np.any(A[c].astype(np.int64) @ V != 0, axis=1)
            out[d] = ok
    return out
def count(B, n, detail=False):
    bs = bad_sets(B, n); first = np.zeros(1 << (len(B) - 1), dtype=np.int64)
    for d in sorted(bs): first[(first == 0) & bs[d]] = d
    tot = 2 * int((first > 0).sum())
    if detail: return tot, {d: 2 * c for d, c in sorted(Counter(first[first > 0].tolist()).items())}
    return tot
def classes(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split3(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(range(len(B)))]
def code(Arows, cols):
    """codes (as in full_signs) of the restrictions of the rows to the columns cols"""
    return (((1 - Arows[:, cols].astype(np.int64)) // 2) << np.arange(len(cols))[None, :]).sum(axis=1)
def group5(X, n):
    """if X is one full group at a level i of 5 (X in one class modulo 5^(i-1), five classes modulo 5^i): (i, sorted sizes, classes dict) else None"""
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(x % 5 ** i for x in X)
        if len(cl) > 1:
            return (i, tuple(sorted(cl.values(), reverse=True)), cl) if len(cl) == 5 else None
        i += 1
    return None
if __name__ == '__main__':
    import sys, time
    sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
    sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
    import recount16, exactn
    rr = np.random.default_rng(5); k = 0
    for n in (45, 63, 105, 135, 225, 315, 99, 147, 35, 175, 385):
        for m in (9, 10, 11, 12, 13):
            for _ in range(3):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                a = count(B, n); b = recount16.count(B, n); assert a == b, (B, n, a, b); k += 1
    print('lib22.count = recount16.count on %d random multisets of 9 to 13 elements (asserted)' % k)
    tests = [(93555, [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047], 836930),
             (8505, [15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291], 835916)]
    for n, P, want in tests:
        B = sorted(P + P); t = time.time(); c, det = count(B, n, detail=True); t1 = time.time() - t
        t = time.time(); c2 = exactn.count(B, n)[0]; t2 = time.time() - t
        print('Z_%d %s: lib22.count %d (%.0f s), exactn.count %d (%.0f s), expected %d: %s; by least divisor %s' % (n, B, c, t1, c2, t2, want, 'EQUAL' if c == c2 == want else 'DIFFERENT', det), flush=True)
        assert c == c2 == want
