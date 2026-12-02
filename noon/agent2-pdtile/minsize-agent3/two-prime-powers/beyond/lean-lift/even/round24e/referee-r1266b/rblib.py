# Referee's own exact counter. From the definition: a signing eps of the multiset B (elements of Z_n)
# is bad at d (d | n) if sum_b eps_b zeta^b = 0 for the primitive d-th roots zeta.
# Exact integer arithmetic: Z[zeta_d] is the tensor product of the Z[zeta_q], q the prime powers of d,
# with basis 1, zeta_q, ..., zeta_q^(phi(q)-1); zeta_q^r is reduced by Phi_q(x) = sum_j x^(j q/p).
# Meet of two halves; no matrix of the size of the modulus.
import numpy as np

def factor(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p; a += 1
            f.append((p, a))
        p += 1
    if n > 1: f.append((n, 1))
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p**k for d in ds for k in range(a + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v

def vec_pp(r, p, a):
    q = p**a; q1 = q // p; phi = q - q1
    r %= q
    if r < phi:
        return {r: 1}
    r0 = r - phi            # 0 <= r0 < q1
    return {r0 + j * q1: -1 for j in range(p - 1)}

def vmat(B, d):
    fac = factor(d)
    cols = {}; rows = []
    for b in B:
        vec = {(): 1}
        for p, a in fac:
            comp = vec_pp(b % p**a, p, a)
            vec = {k + (kk,): c * cc for k, c in vec.items() for kk, cc in comp.items()}
        rows.append(vec)
        for k in vec:
            if k not in cols: cols[k] = len(cols)
    V = np.zeros((len(B), len(cols)), dtype=np.int16)
    for i, vec in enumerate(rows):
        for k, c in vec.items():
            V[i, cols[k]] += c
    V = np.unique(V, axis=1)      # equal columns are equal conditions
    return V

_sg = {}
def signs(h):
    if h not in _sg:
        idx = np.arange(1 << h, dtype=np.int64)
        _sg[h] = ((((idx[:, None] >> np.arange(h)) & 1) * 2) - 1).astype(np.int16)
    return _sg[h]

def bad_at(B, d, h=None):
    """boolean matrix [i, j]: the signing (signs(h)[i] on B[:h], signs(m-h)[j] on B[h:]) is bad at d"""
    m = len(B)
    if h is None: h = m // 2
    V = vmat(B, d)
    H = signs(h) @ V[:h]
    L = -(signs(m - h) @ V[h:])
    allrows = np.ascontiguousarray(np.vstack([H, L]))
    _, inv = np.unique(allrows, axis=0, return_inverse=True)
    inv = np.asarray(inv).ravel()
    return inv[: 1 << h, None] == inv[None, 1 << h:]

def sums(h):
    return signs(h).sum(axis=1).astype(np.int64)

def crt(res, mods):
    # res[i] modulo mods[i], pairwise coprime
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n
