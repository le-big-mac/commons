"""Referee's own library (written from the definitions of the text, not from the author's programs).
A signing eps of a multiset B on Z_n is bad at d (d | n) iff sum eps_b X^(b mod d) is divisible by Phi_d(X).
Phi_d by exact integer division; X^j mod Phi_d by integer reduction; the products with the sign matrix are made in
float64 on small integers (exact), the comparison is with 0."""
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def _divexact(a, b):
    a = a[:]; db = len(b) - 1; q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]; q[i - db] = c
        if c:
            for j in range(db + 1): a[i - db + j] -= c * b[j]
    assert all(x == 0 for x in a), 'division not exact'
    return q

_phi = {}
def cyclo(d):
    if d not in _phi:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d: num = _divexact(num, cyclo(e))
        assert num[-1] == 1
        _phi[d] = num
    return _phi[d]

_red = {}
def redmat(d):
    """d x phi(d) integer matrix: row j = coefficients of X^j mod Phi_d."""
    if d not in _red:
        ph = cyclo(d); k = len(ph) - 1
        R = np.zeros((d, k), dtype=np.int64)
        cur = [0] * k; cur[0] = 1
        for j in range(d):
            R[j] = cur
            top = cur[-1]; cur = [0] + cur[:-1]
            if top:
                for t in range(k): cur[t] -= top * ph[t]
        _red[d] = R
    return _red[d]

_signs = {}
def signs(m):
    """all 2^(m-1) signings with first sign +, as an integer matrix of +1, -1"""
    if m not in _signs:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int64)
        A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _signs[m] = A
    return _signs[m]
_signsf = {}
def signsf(m):
    if m not in _signsf: _signsf[m] = signs(m).astype(np.float64)
    return _signsf[m]
_redf = {}
def redf(d):
    if d not in _redf:
        R = redmat(d); assert int(np.abs(R).max()) * 64 < 2 ** 50
        _redf[d] = R.astype(np.float64)
    return _redf[d]

def masks(B, n):
    """dict d -> boolean vector over the half of the signings (first sign +): bad at d.  Exact."""
    m = len(B); A = signsf(m); out = {}
    for d in divisors(n):
        M = np.zeros((m, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1.0
        rem = A @ (M @ redf(d))
        out[d] = ~np.any(rem != 0, axis=1)
    return out

def masks_int(B, n):
    """the same wholly in int64 (slow), for cross-checks"""
    m = len(B); A = signs(m); out = {}
    for d in divisors(n):
        M = np.zeros((m, d), dtype=np.int64)
        for i, b in enumerate(B): M[i, b % d] += 1
        rem = A @ (M @ redmat(d))
        out[d] = ~np.any(rem != 0, axis=1)
    return out

def count(B, n):
    mk = masks(B, n); bad = np.zeros(1 << (len(B) - 1), dtype=bool)
    for d in mk: bad |= mk[d]
    return 2 * int(bad.sum())

def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v

def split3(B, n):
    """(j0, classes): j0 the least j >= 1 with 3^j | n such that B meets more than one class modulo 3^j;
    classes: list of index lists (largest first).  (None, [all]) if B lies in one class modulo the 3-part of n."""
    a = v3(n)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]

def pieces(B, n):
    """sets over the half of the signings: F0, N (bad at some e prime to 3, e = 1 included), LOW (bad at some d with
    0 < v3(d) < j0, or v3(d) > 0 if the split is (m)), II (v3(d) = j0), III (v3(d) > j0), BAD; and the split."""
    m = len(B); A = signs(m); mk = masks(B, n)
    j0, cls = split3(B, n)
    z = lambda: np.zeros(A.shape[0], dtype=bool)
    N, LOW, II, III, BAD = z(), z(), z(), z(), z()
    for d, mm in mk.items():
        v = v3(d); BAD |= mm
        if v == 0: N |= mm
        elif j0 is None or v < j0: LOW |= mm
        elif v == j0: II |= mm
        else: III |= mm
    F0 = A.sum(axis=1) == 0
    assert np.array_equal(F0, mk[1])
    return dict(A=A, F0=F0, N=N, LOW=LOW, II=II, III=III, BAD=BAD, j0=j0, cls=cls, mk=mk)

def crt(res, mods):
    """the residue modulo prod(mods) with the given residues (mods pairwise coprime)"""
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q; x += r * nq * pow(nq, -1, q)
    return x % n
