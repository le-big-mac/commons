# Referee's own exact counter: bad signings of a multiset B of Z_n (n odd), divisor by divisor.
# Exact: x^b mod Phi_d(x) as integer vectors; a signing is bad at d iff the signed sum of the vectors is 0.
import numpy as np
from math import comb

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def divexact(a, b):
    # integer polynomial division a / b, b monic, coefficients low to high (python ints)
    a = list(a); db = len(b) - 1; q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    assert not any(a), "division not exact"
    return q

_phi = {}
def cyclo_sqfree(m):
    # Phi_m for squarefree m: Phi_{mp}(x) = Phi_m(x^p) / Phi_m(x)
    if m in _phi: return _phi[m]
    if m == 1:
        r = [-1, 1]
    else:
        p = max(factor(m)); m0 = m // p; base = cyclo_sqfree(m0)
        up = [0] * ((len(base) - 1) * p + 1)
        for i, c in enumerate(base): up[i * p] = c
        r = divexact(up, base)
    _phi[m] = r
    return r

_tab = {}
def table(rad):
    # T[q] = y^q mod Phi_rad(y), q = 0..rad-1, int64 array rad x phi
    if rad in _tab: return _tab[rad]
    c = cyclo_sqfree(rad); phi = len(c) - 1
    low = np.array(c[:-1], dtype=np.int64)
    T = np.zeros((rad, phi), dtype=np.int64)
    v = np.zeros(phi, dtype=np.int64); v[0] = 1
    for q in range(rad):
        T[q] = v
        top = v[-1]
        w = np.zeros(phi, dtype=np.int64); w[1:] = v[:-1]
        v = w - top * low
    assert np.abs(T).max() < 2 ** 40
    _tab[rad] = T
    return T

def vecs(B, d):
    # integer matrix len(B) x k: row i = x^(B[i]) mod Phi_d, zero columns dropped, equal columns merged
    f = factor(d); rad = 1
    for p in f: rad *= p
    g = d // rad
    T = table(rad); phi = T.shape[1]
    svals = sorted(set(b % g for b in B)); pos = {s: i for i, s in enumerate(svals)}
    V = np.zeros((len(B), len(svals) * phi), dtype=np.int64)
    for i, b in enumerate(B):
        bm = b % d; s = bm % g; q = bm // g
        V[i, pos[s] * phi:(pos[s] + 1) * phi] = T[q]
    V = V[:, np.any(V != 0, axis=0)]
    V = np.unique(V, axis=1)
    return V

_sm = {}
def sign_matrix(h):
    if h not in _sm:
        idx = np.arange(1 << h, dtype=np.int64)
        _sm[h] = 1 - 2 * ((idx[:, None] >> np.arange(h)[None, :]) & 1)
    return _sm[h]

def bad_sets(B, n, only=None):
    # dict d -> boolean array over signings t (bit i of t set: element i has sign -1), for every divisor d of n
    m = len(B); h = m // 2
    SL = sign_matrix(h); SR = sign_matrix(m - h)
    out = {}
    for d in divisors(n):
        if only is not None and not only(d): continue
        V = vecs(B, d)
        L = SL @ V[:h]; R = -(SR @ V[h:])
        _, inv = np.unique(np.vstack([L, R]), axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        idL = inv[:1 << h]; idR = inv[1 << h:]
        bad = (idR[:, None] == idL[None, :])      # [r, l]; t = l + (r << h)
        out[d] = bad.reshape(-1)
    return out

def signs_of(m):
    # array (2^m, ) of sums is cheap; per-element signs by bit
    t = np.arange(1 << m, dtype=np.int64)
    return t

def subset_sum(m, idxs):
    t = np.arange(1 << m, dtype=np.int64)
    s = np.zeros(1 << m, dtype=np.int64)
    for i in idxs:
        s += 1 - 2 * ((t >> i) & 1)
    return s

def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v

def split3(B):
    # split level j0 and the classes (lists of indices) modulo 3^j0, largest first; None if no split level
    j = 1
    while 3 ** j <= 10 ** 9:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
        if all(b == B[0] for b in B): return None
    return None

def heavy5(B):
    # sizes of the one full group at the first level of 5 where B meets more than one class, else None
    if all(b == B[0] for b in B): return None
    i = 1
    while True:
        cl = {}
        for b in B: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)) if len(cl) == 5 else None
        i += 1
        if 5 ** i > 10 ** 12: return None

def first_live5(A):
    # first live level of 5 for A (some class modulo 5^(i-1) meets all five classes modulo 5^i), or None
    i = 1
    while 5 ** (i - 1) <= max(max(A), 1) * 5:
        groups = {}
        for b in A: groups.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(s) == 5 for s in groups.values()): return i
        if all(len(s) == 1 for s in groups.values()) and len(set(A)) == len(set(b % 5 ** i for b in A)) and i > 12: return None
        i += 1
        if i > 14: return None
    return None

def nprime(A, m):
    # N'(A): signings of A bad at some divisor of m (m prime to 3) with sum not 0; boolean array over 2^|A|
    bs = bad_sets(A, m)
    r = len(A)
    s = subset_sum(r, range(r))
    u = np.zeros(1 << r, dtype=bool)
    for d, b in bs.items():
        if d > 1: u |= b
    return u & (s != 0), bs, s

def sub_index(tarr, pos, flip):
    # index of the signing (eps on pos, sign flipped where flip) in the 2^len(pos) table
    out = np.zeros(len(tarr), dtype=np.int64)
    for k, (p, f) in enumerate(zip(pos, flip)):
        out |= ((((tarr >> p) & 1) ^ f) << k)
    return out

def count_total(B, n):
    bs = bad_sets(B, n)
    u = np.zeros(1 << len(B), dtype=bool)
    for b in bs.values(): u |= b
    return int(u.sum()), bs
