# Referee's library (own code, from the definitions of the text; shares nothing with the author's programs).
# "Bad at d": a signing eps of B is bad at d iff sum_b eps_b z^b = 0 at the primitive d-th roots z.
# Exact criterion used: with a(x) = sum_b eps_b x^(b mod d) and g(x) = prod over primes p | d of (1 - x^(d/p)),
# a(z) = 0 at the primitive d-th roots  <=>  a*g = 0 in Z[x]/(x^d - 1)
# (Q[x]/(x^d-1) is the product of the fields Q(z_d'), d' | d; g vanishes at z_d' exactly for d' < d.)
# The map eps -> a*g is integer and linear, with at most m * 2^(number of primes of d) nonzero rows.
import numpy as np
import itertools

def factor(n):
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
    for p, k in factor(n).items():
        ds = [x * p ** i for x in ds for i in range(k + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v, d

def conv_rows(B, d):
    """integer matrix M (rows x m): eps is bad at d  <=>  M eps = 0."""
    m = len(B)
    ps = list(factor(d).keys())
    rows = {}
    for k, b in enumerate(B):
        r = b % d
        for t in range(len(ps) + 1):
            for S in itertools.combinations(ps, t):
                pos = (r + sum(d // p for p in S)) % d
                v = rows.get(pos)
                if v is None:
                    v = [0] * m
                    rows[pos] = v
                v[k] += (-1) ** t
    arr = np.array(list(rows.values()), dtype=np.int16).reshape(-1, m)
    nz = arr.any(axis=1)
    arr = arr[nz]
    if arr.shape[0] == 0:
        return np.zeros((0, m), dtype=np.int16)
    # a row and its negative say the same: make the first nonzero entry positive, then drop repeats
    first = np.argmax(arr != 0, axis=1)
    sg = np.sign(arr[np.arange(arr.shape[0]), first]).astype(np.int16)
    arr = arr * sg[:, None]
    arr = np.unique(arr, axis=0)
    return arr

_SIGNS = {}
def signs(k):
    """(2^k x k) matrix: sign of element i under index a is +1 if bit i of a is 0, else -1."""
    if k not in _SIGNS:
        a = np.arange(1 << k, dtype=np.int64)
        _SIGNS[k] = (1 - 2 * ((a[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int16)
    return _SIGNS[k]

def bad_direct(B, d):
    """boolean array over all 2^m signings (m <= 16): bad at d."""
    m = len(B)
    M = conv_rows(B, d)
    S = signs(m)
    if M.shape[0] == 0:
        return np.ones(1 << m, dtype=bool)
    V = S.astype(np.int32) @ M.T.astype(np.int32)
    return ~V.any(axis=1)

def bad_mitm(B, d, hl):
    """indices (a + (b << hl)) of the signings bad at d; a over the first hl elements, b over the rest. Exact."""
    m = len(B)
    M = conv_rows(B, d).astype(np.int32)
    nL = 1 << hl
    nR = 1 << (m - hl)
    if M.shape[0] == 0:
        return np.arange(1 << m, dtype=np.int64)
    L = signs(hl).astype(np.int32) @ M[:, :hl].T
    R = -(signs(m - hl).astype(np.int32) @ M[:, hl:].T)
    allv = np.ascontiguousarray(np.vstack([L, R]).astype(np.int16))
    # exact grouping of equal rows: view each row as one opaque record
    rec = allv.view(np.dtype((np.void, allv.dtype.itemsize * allv.shape[1]))).ravel()
    u, inv = np.unique(rec, return_inverse=True)
    idL = inv[:nL]
    idR = inv[nL:]
    order = np.argsort(idL, kind='stable')
    sL = idL[order]
    lo = np.searchsorted(sL, idR, 'left')
    hi = np.searchsorted(sL, idR, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    rj = np.repeat(np.arange(nR, dtype=np.int64), cnt)
    offs = np.cumsum(cnt) - cnt
    pos = np.arange(tot, dtype=np.int64) - np.repeat(offs, cnt) + np.repeat(lo, cnt)
    li = order[pos]
    return li.astype(np.int64) + (rj << hl)

def bad_complex(B, d, eps):
    """the definition with complex numbers (a check only)."""
    import cmath
    z = cmath.exp(2j * cmath.pi / d)
    s = sum(e * z ** (b % d) for e, b in zip(eps, B))
    return abs(s) < 1e-7

def popc(k):
    a = np.arange(1 << k)
    c = np.zeros(1 << k, dtype=np.int16)
    for i in range(k):
        c += (a >> i) & 1
    return c

def sumtab(k):
    return (k - 2 * popc(k)).astype(np.int16)

def total_bad(B, n, hl=None):
    """number of bad signings of B on Z_n (all divisors), exact."""
    m = len(B)
    if hl is None:
        hl = m // 2
    bm = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        bm[bad_mitm(B, d, hl)] = True
    return int(bm.sum())

def split3(B, n):
    """split level j0 and the classes modulo 3^j0 (lists of positions), or (None, None)."""
    K = factor(n).get(3, 0)
    for j in range(1, K + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, list(cl.values())
    return None, None

def live_levels(A, n, p):
    K = factor(n).get(p, 0)
    out = []
    for i in range(1, K + 1):
        groups = {}
        for a in A:
            groups.setdefault(a % p ** (i - 1), set()).add(a % p ** i)
        if any(len(s) == p for s in groups.values()):
            out.append(i)
    return out
