# Referee's own exact counter (written from the definitions; no routine of the author's).
# A signing eps of a multiset B on Z_n is bad at d | n  iff  sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Criterion A (used for all counts): in Q[Z_d] = sum over e | d of Q(zeta_e), the operator prod_{p | d} (1 - T^(d/p))
#   (T = shift by 1) kills exactly the components e != d and is injective on the component e = d.  So eps is bad at d
#   iff sum_b eps_b w_b = 0, where w_b = prod_p (1 - T^(d/p)) e_(b mod d) is an integer vector with 2^k entries +-1.
# Criterion B (cross-check, small d): reduce sum_b eps_b x^(b mod d) modulo the cyclotomic polynomial Phi_d in integers.
# Criterion C (sanity only): floating point evaluation.
import numpy as np
from math import comb
import cmath

def primes_of(d):
    ps = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            ps.append(p)
            while d % p == 0:
                d //= p
        p += 1
    if d > 1:
        ps.append(d)
    return ps

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

def wmatrix(B, d):
    ps = primes_of(d)
    rows = []
    for b in B:
        vec = {b % d: 1}
        for p in ps:
            s = d // p
            new = {}
            for r, c in vec.items():
                new[r] = new.get(r, 0) + c
                r2 = (r + s) % d
                new[r2] = new.get(r2, 0) - c
            vec = new
        rows.append(vec)
    keys = sorted(set(k for vec in rows for k in vec))
    idx = {k: i for i, k in enumerate(keys)}
    W = np.zeros((len(B), len(keys)), dtype=np.int32)
    for i, vec in enumerate(rows):
        for k, c in vec.items():
            W[i, idx[k]] = c
    # drop zero columns and duplicate columns (exact: same linear conditions)
    W = W[:, np.any(W != 0, axis=0)]
    if W.shape[1] > 1:
        W = np.unique(W, axis=1)
    return W

_signs_cache = {}
def signs(m):
    # row index s, bit i of s set  <=>  eps_i = +1
    if m not in _signs_cache:
        idx = np.arange(1 << m, dtype=np.int64)
        S = (((idx[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int32)
        _signs_cache[m] = S
    return _signs_cache[m]

def bad_at(B, d):
    """boolean array over all 2^m signings (index: bit i <=> sign + on B[i]); m <= 16 direct, larger by halves"""
    m = len(B)
    W = wmatrix(B, d)
    if m <= 16:
        return ~np.any(signs(m) @ W, axis=1)
    h = m // 2
    A = signs(h) @ W[:h]            # low bits
    Bm = -(signs(m - h) @ W[h:])    # high bits, negated
    allrows = np.vstack([A, Bm])
    _, inv = np.unique(allrows, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    ia = inv[:A.shape[0]]
    ib = inv[A.shape[0]:]
    return (ib[:, None] == ia[None, :]).reshape(-1)

# ---- criterion B
_phi_cache = {}
def cyclo(d):
    if d in _phi_cache:
        return _phi_cache[d]
    num = [0] * (d + 1)
    num[0] = -1
    num[d] = 1            # x^d - 1, coefficients low to high
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            # exact division num / den (den monic)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1]
                q[i] = c
                if c:
                    for j, dc in enumerate(den):
                        num[i + j] -= c * dc
            assert not any(num)
            num = q
    _phi_cache[d] = num
    return num

def bad_at_B(B, d):
    m = len(B)
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    need = sorted(set(b % d for b in B))
    vecs = {}
    cur = np.zeros(deg, dtype=np.int64)
    if deg == 0:
        raise ValueError
    cur[0] = 1
    r = 0
    top = max(need)
    while True:
        if r in need:
            vecs[r] = cur.copy()
        if r == top:
            break
        lead = cur[deg - 1]
        nxt = np.zeros(deg, dtype=np.int64)
        nxt[1:] = cur[:deg - 1]
        nxt -= lead * low
        cur = nxt
        r += 1
    M = np.array([vecs[b % d] for b in B], dtype=np.int64)
    return ~np.any(signs(m).astype(np.int64) @ M, axis=1)

def bad_at_C(B, d):
    m = len(B)
    z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
    return np.abs(signs(m) @ z) < 1e-8

def sums_on(m, idxs):
    """sum of the signs on the positions idxs, for all 2^m signings (int8 array)"""
    s = np.zeros(1 << m, dtype=np.int8)
    idx = np.arange(1 << m, dtype=np.int64)
    for i in idxs:
        s += (((idx >> i) & 1) * 2 - 1).astype(np.int8)
    return s

def split3(B, n):
    """(j0, classes as lists of positions sorted by size descending) or (None, [all])"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: (-len(c), c))
            return j, parts
        j += 1
    return None, [list(range(len(B)))]

def nprime(B, n):
    """N'(B): boolean array, signings outside F_0 bad at some e | n prime to 3"""
    m = len(B)
    f0 = bad_at(B, 1)
    acc = np.zeros(1 << m, dtype=bool)
    for e in divisors(n):
        if e % 3 and e > 1:
            acc |= bad_at(B, e)
    return acc & ~f0

def pieces22(B, n):
    """the pieces of a multiset with three classes at its split level, from the definitions"""
    m = len(B)
    j0, parts = split3(B, n)
    assert j0 is not None and len(parts) == 3
    X, Y, Z = parts
    sx, sy, sz = sums_on(m, X), sums_on(m, Y), sums_on(m, Z)
    bad = np.zeros(1 << m, dtype=bool)
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    low = np.zeros(1 << m, dtype=bool)
    f0 = None
    first = {}
    for d in divisors(n):
        bd = bad_at(B, d)
        newly = bd & ~bad
        c = int(newly.sum())
        if c:
            first[d] = c
        bad |= bd
        if d == 1:
            f0 = bd
        v = v3(d)
        if v == 0:
            N |= bd
        elif v < j0:
            low |= bd
        elif v == j0:
            II |= bd
        else:
            III |= bd
    Np = N & ~f0
    alleq = (sx == sy) & (sy == sz)
    E = alleq & (sx != 0)
    Sp = II & ~f0 & ~alleq
    SX = Sp & (sy == sz)
    SY = Sp & (sx == sz)
    SZD = Sp & (sz != sx) & (sz != sy)
    IIIo = III & ~f0 & ~Np
    out = dict(j0=j0, sizes=(len(X), len(Y), len(Z)), X=X, Y=Y, Z=Z, bad=bad, f0=f0, N=N, Np=Np, II=II, III=III,
               low=low, E=E, Sp=Sp, SX=SX, SY=SY, SZD=SZD, IIIo=IIIo, first=first, sx=sx, sy=sy, sz=sz)
    return out
