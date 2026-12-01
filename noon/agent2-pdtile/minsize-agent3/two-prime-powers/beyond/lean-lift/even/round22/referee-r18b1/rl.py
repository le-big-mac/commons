# Referee's exact counter, written from the definition (no code of the authors').
# A signing of a multiset B of Z_n is bad at d | n if sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of unity.
# Exact arithmetic: Z[zeta_d] = tensor of the Z[zeta_q], q = p^k || d; in Z[zeta_q] the basis zeta^g * omega^j
# (g < p^(k-1), 1 <= j <= p-1, omega = zeta^(p^(k-1))), with omega^0 = -(omega + ... + omega^(p-1)).
# All signings: meet in the middle; rows compared exactly by np.unique(axis=0).
import numpy as np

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
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def ppvec(r, p, k):
    q1 = p ** (k - 1)
    r %= p ** k
    g = r % q1
    j = r // q1
    v = np.zeros(q1 * (p - 1), dtype=np.int8)
    if j != 0:
        v[g * (p - 1) + j - 1] = 1
    else:
        v[g * (p - 1):(g + 1) * (p - 1)] = -1
    return v

def vec(r, d):
    v = np.ones(1, dtype=np.int8)
    for p, k in sorted(factor(d).items()):
        v = np.kron(v, ppvec(r, p, k))
    return v

def halfsums(vs, phi):
    S = np.zeros((1, phi), dtype=np.int8)
    for v in vs:
        S = np.concatenate([S + v, S - v])
    return S

def sums(m):
    # sigma of every signing index (bit t set: element t has sign -1)
    s = np.zeros(1, dtype=np.int8)
    for t in range(m):
        s = np.concatenate([s + 1, s - 1])
    return s

def subsum(m, idxs):
    # sum of the signs on the positions idxs, for every signing index of m elements
    s = np.zeros(1 << m, dtype=np.int8)
    ar = np.arange(1 << m, dtype=np.int64)
    for t in idxs:
        s += (1 - 2 * ((ar >> t) & 1)).astype(np.int8)
    return s

def bad_at(B, d):
    """boolean array over all signings of B: bad at d (d >= 1)"""
    m = len(B)
    if d == 1:
        return sums(m) == 0
    h1 = m // 2
    vs = [vec(b, d) for b in B]
    phi = len(vs[0])
    L = halfsums(vs[:h1], phi)
    R = halfsums(vs[h1:], phi)
    rows = np.concatenate([L, -R])
    _, inv = np.unique(rows, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    idL = inv[:len(L)]
    idR = inv[len(L):]
    return (idR[:, None] == idL[None, :]).reshape(-1)

def bad_all(B, n, only=None):
    out = {}
    for d in divisors(n):
        if only is not None and not only(d):
            continue
        out[d] = bad_at(B, d)
    return out

def live(B, p, k):
    """level k of p is live for B: some class mod p^(k-1) meets all p classes mod p^k"""
    q1 = p ** (k - 1)
    groups = {}
    for b in B:
        groups.setdefault(b % q1, set()).add(b % (q1 * p))
    return any(len(s) == p for s in groups.values())

def toplive(B, d):
    return all(live(B, p, k) for p, k in factor(d).items())

def crt(res, mods):
    # res[i] mod mods[i], pairwise coprime
    x = 0
    M = 1
    for r, m in zip(res, mods):
        # solve x + M*t = r mod m
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x

def comb_sum(r, w):
    # number of signings of r elements with sum w
    from math import comb
    if (r + w) % 2 or abs(w) > r:
        return 0
    return comb(r, (r + w) // 2)
