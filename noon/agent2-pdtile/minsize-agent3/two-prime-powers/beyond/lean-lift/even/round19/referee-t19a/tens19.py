# Referee's exact counter, written from the definition (not from the author's lib19.py, not by slices).
# "Bad at d": sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of unity.
# Method: Z[zeta_d] is the tensor product over the prime powers p^a || d of Z[omega_p], omega_p of order p^a,
# zeta = prod omega_p, zeta^b = tensor of omega_p^(b mod p^a).  Z[omega_p] = Z[residues mod p^a] / (for each class
# s mod p^(a-1): the sum of its p residues = 0); dropping one residue from each such class gives a Z-basis.
# So the coordinates of sum eps_b zeta^b are integer linear forms in eps; the signing is bad at d iff all vanish.
import numpy as np

def factorize(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factorize(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def coord_rows(B, d):
    """distinct integer linear forms (tuples of length len(B)) whose common zeros are the signings bad at d"""
    m = len(B)
    fac = sorted(factorize(d).items(), reverse=True)
    w = [1] * m
    loc = []
    for p, a in fac:
        pa, pa1 = p ** a, p ** (a - 1)
        res = [b % pa for b in B]
        groups = {}
        for j, r in enumerate(res):
            groups.setdefault(r % pa1, {}).setdefault(r, []).append(j)
        vec = [[(r, 1)] for r in res]
        for g, sub in groups.items():
            if len(sub) == p:          # every residue of the class is occupied: one of them must be expanded
                rdrop = min(sub, key=lambda r: (sum(w[j] for j in sub[r]), r))
                others = [r for r in sub if r != rdrop]
                for j in sub[rdrop]:
                    vec[j] = [(r, -1) for r in others]
                    w[j] *= (p - 1)
            # otherwise the dropped residue is one that no element has
        loc.append(vec)
    rows = {}
    for j in range(m):
        terms = [((), 1)]
        for vec in loc:
            terms = [(key + (r,), c * c2) for key, c in terms for r, c2 in vec[j]]
        for key, c in terms:
            row = rows.get(key)
            if row is None:
                row = rows[key] = [0] * m
            row[j] += c
    return set(tuple(r) for r in rows.values() if any(r))

_S = {}
def signs_half(m):
    """all signings with first sign +: row s has sign -1 at element j>=1 iff bit j-1 of s is set"""
    if ('h', m) not in _S:
        s = np.arange(1 << (m - 1), dtype=np.int64)
        M = np.ones((1 << (m - 1), m), dtype=np.int32)
        for j in range(1, m):
            M[:, j] = 1 - 2 * ((s >> (j - 1)) & 1)
        _S[('h', m)] = M
    return _S[('h', m)]

def signs_full(m):
    """all signings: row s has sign -1 at element j iff bit j of s is set"""
    if ('f', m) not in _S:
        s = np.arange(1 << m, dtype=np.int64)
        M = np.ones((1 << m, m), dtype=np.int32)
        for j in range(m):
            M[:, j] = 1 - 2 * ((s >> j) & 1)
        _S[('f', m)] = M
    return _S[('f', m)]

def bad_at(B, d, half=True):
    """sorted array of the indices of the signings (first sign + if half) bad at d"""
    m = len(B)
    S = signs_half(m) if half else signs_full(m)
    rows = sorted(coord_rows(B, d), key=lambda r: (sum(1 for x in r if x), r))
    cands = None
    for r in rows:
        rv = np.array(r, dtype=np.int32)
        if cands is None:
            cands = np.nonzero((S @ rv) == 0)[0]
        else:
            cands = cands[(S[cands] @ rv) == 0]
        if len(cands) == 0:
            break
    if cands is None:
        cands = np.arange(S.shape[0])
    return cands

def crt(residues, moduli):
    x, M = 0, 1
    for r, q in zip(residues, moduli):
        # solve x + M*t = r mod q
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t
        M *= q
    return x % M
