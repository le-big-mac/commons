"""Reader of the numbers, section 34 (30 November 2026).  My own counter; shares nothing with the author's programs.

Exact method.  A signing e of B = (b_1..b_m) on Z_n is bad at the divisor d of n iff  sum_j e_j zeta^(b_j) = 0  for a
primitive d-th root of unity zeta.  Write a = sum_j e_j x^(b_j mod d) in the group ring Z[Z_d] = Z[x]/(x^d - 1).
Q[Z_d] is the product of the fields Q(zeta_e), e | d, and the element  P_d = prod_{p prime, p | d} (1 - x^(d/p))  is zero
in the factor e exactly when e | d/p for some p, that is exactly when e != d.  Hence
        a vanishes at the primitive d-th roots   <=>   P_d * a = 0 in Z[Z_d].
P_d * a is a sparse integer vector: its coordinate at a position c of Z_d is a linear form  sum_j r_c[j] e_j  with small
integer coefficients.  So "bad at d" is: every one of these linear forms vanishes on the sign vector.  All integer arithmetic.

A second, independent method (a TEST, floating point): |sum_j e_j exp(2 pi i b_j / d)| < 1e-7 at one primitive root.

Index of a signing: an integer 0 <= t < 2^m; bit j set means the sign of element j is -1.
"""
import numpy as np


def primes_of(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def divisors(n):
    ds = [1]
    for p in primes_of(n):
        k = 0
        q = n
        while q % p == 0:
            q //= p
            k += 1
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)


def forms(B, d):
    """the distinct nonzero linear forms (rows) of P_d * a, as tuples of length m"""
    m = len(B)
    sh = [(0, 1)]
    for p in primes_of(d):
        sh = sh + [((s + d // p) % d, -c) for s, c in sh]
    assert len(set(s for s, c in sh)) == len(sh)
    tab = {}
    for j, b in enumerate(B):
        for s, c in sh:
            pos = (b + s) % d
            r = tab.get(pos)
            if r is None:
                r = tab[pos] = [0] * m
            r[j] += c
    out = set()
    for r in tab.values():
        nz = [x for x in r if x]
        if not nz:
            continue
        if nz[0] < 0:
            r = [-x for x in r]
        out.add(tuple(r))
    return sorted(out, key=lambda r: (-sum(1 for x in r if x), r))


def eval_all(r, m, dtype=np.int32):
    v = np.zeros(1, dtype=dtype)
    for j in range(m):
        v = np.concatenate([v + r[j], v - r[j]])
    return v


_SG = {}


def signs(m):
    if m not in _SG:
        t = np.arange(1 << m, dtype=np.int64)
        _SG[m] = (1 - 2 * ((t[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int8)
    return _SG[m]


def bad_at(B, d):
    """sorted indices of the signings bad at d: exact"""
    m = len(B)
    R = forms(B, d)
    assert R, 'no form: cannot happen'
    v = eval_all(R[0], m)
    idx = np.flatnonzero(v == 0)
    SG = signs(m)
    for r in R[1:]:
        if idx.size == 0:
            break
        w = SG[idx].astype(np.int32) @ np.array(r, dtype=np.int32)
        idx = idx[w == 0]
    return idx


def bad_at_float(B, d, tol=1e-7):
    """a TEST: floating point at one primitive d-th root"""
    m = len(B)
    v = np.zeros(1, dtype=np.complex128)
    for j in range(m):
        z = np.exp(2j * np.pi * ((B[j] % d) / d))
        v = np.concatenate([v + z, v - z])
    return np.flatnonzero(np.abs(v) < tol)


def bad_mask(B, n, want=None, use_float=False):
    """mask of the bad signings of B on Z_n (every divisor of n), and a dict divisor -> indices for the divisors
    that have a bad signing"""
    m = len(B)
    mask = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in divisors(n):
        idx = bad_at_float(B, d) if use_float else bad_at(B, d)
        if idx.size:
            per[d] = idx
            mask[idx] = True
    return mask, per


def sign_sums(m):
    t = np.arange(1 << m, dtype=np.int64)
    pc = np.zeros(1 << m, dtype=np.int64)
    for j in range(m):
        pc += (t >> j) & 1
    return m - 2 * pc


def wht(a):
    a = a.astype(np.int64).copy()
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def overlaps(mask):
    """ov[t] = number of signings e with e in Bad and e*t in Bad (t a pattern of signs as an index): exact, int64"""
    w = wht(mask)
    ov = wht(w * w)
    n = mask.size
    assert np.all(ov % n == 0)
    return ov // n
