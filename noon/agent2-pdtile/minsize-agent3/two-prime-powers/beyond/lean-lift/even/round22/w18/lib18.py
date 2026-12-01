"""T18's library (written for this text; shares no code with the earlier programs).
Exact counts of bad signings of a multiset B on Z_n, n odd, from the definition, without matrices of size n x phi(n):
Z[zeta_d] is the tensor product of the Z[zeta_q] over the prime powers q exactly dividing d; in Z[zeta_q], q = p^a,
s = p^(a-1), the powers zeta^j, j < phi(q), are a basis and zeta^j = -(zeta^(j-s) + ... + zeta^(j-(p-1)s)) for
phi(q) <= j < q.  An element b of Z_d is sent to the tensor of the zeta_q^(b mod q) (this is zeta^b for ONE primitive
d-th root zeta; badness at d does not depend on the root).  A signing is bad at d iff its signed sum of these integer
vectors is the zero vector.  To save time a signing is first tested by ONE random integer functional of the vector
(zero vector => zero value, always); only signings that pass are then tested with the whole vector.  So the count is
exact: nothing depends on the random numbers except the running time."""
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
    """len(B) x phi(d) integer matrix: the vector of each element at the divisor d"""
    V = np.ones((len(B), 1), dtype=np.int64)
    for p, q in ppfac(d):
        R = Rq(p, q)[np.array(B) % q]
        V = (V[:, :, None] * R[:, None, :]).reshape(len(B), -1)
    return V
_A = {}
def signs(m):
    """all signings with first sign +, as a (2^(m-1)) x m matrix of +-1 (int8)"""
    if m not in _A:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _A[m] = A
    return _A[m]
_rng = np.random.default_rng(20261129)
def bad_at(B, d, A=None):
    """boolean vector over the signings with first sign +: bad at d (exact)"""
    m = len(B); A = signs(m) if A is None else A
    V = elem_vecs(B, d)
    if d == 1: return (A.sum(axis=1, dtype=np.int64) == 0)
    v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
    h = A.astype(np.int64) @ (V @ v)
    cand = np.nonzero(h == 0)[0]; ok = np.zeros(len(A), dtype=bool)
    for s in range(0, len(cand), 4096):
        c = cand[s:s + 4096]
        ok[c] = ~np.any(A[c].astype(np.int64) @ V != 0, axis=1)
    return ok
def count(B, n, detail=False, ret_first=False):
    """the number of bad signings of B on Z_n (all 2^m signings); with detail: by the least divisor"""
    m = len(B); A = signs(m); first = np.zeros(len(A), dtype=np.int64)
    for d in divisors(n):
        bad = bad_at(B, d, A); first[(first == 0) & bad] = d
    tot = 2 * int((first > 0).sum())
    if ret_first: return tot, first
    if detail:
        byd = Counter(first[first > 0].tolist())
        return tot, {d: 2 * c for d, c in sorted(byd.items())}
    return tot
def classes(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
if __name__ == '__main__':
    import sys
    sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
    import recount16
    tests = [([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, 57604),
             ([12, 12, 140, 140, 153, 153, 241, 241, 248, 248, 304, 304, 340, 340, 356, 356, 384, 384], 405, 57572),
             ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135, 15210),
             ([76, 76, 159, 159, 176, 176, 320, 320, 433, 537, 653, 653, 655, 655, 672, 703], 945, 15208),
             ([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, 4046)]
    for B, n, want in tests:
        c, det = count(B, n, detail=True)
        print(n, c, want, 'EQUAL' if c == want else 'DIFFERENT', det, flush=True)
        assert c == want
    rr = np.random.default_rng(5)
    for n in (45, 63, 105, 135, 225, 315, 99, 147):
        for m in (9, 10, 11, 12):
            for _ in range(3):
                B = [int(x) for x in rr.integers(0, n, size=m)]
                if rr.random() < 0.5: B = [B[i // 2 * 2] for i in range(m)]
                a = count(B, n); b = recount16.count(B, n)
                assert a == b, (B, n, a, b)
    print('lib18.count agrees with recount16.count on the random multisets tried (asserted)')
