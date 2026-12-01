# Referee's own library (written from the definitions, not from the authors' code).
# "bad at d": sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.  Exact: integer coordinates in the tensor basis
# prod_i zeta_{q_i}^{r_i}, r_i < phi(q_i), of Q(zeta_d), d = prod q_i (prime powers).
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
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

_axis = {}
def axis_vec(r, p, a):
    q = p ** a
    r %= q
    key = (r, p, a)
    v = _axis.get(key)
    if v is None:
        phi = (p - 1) * p ** (a - 1)
        v = np.zeros(phi, dtype=np.int8)
        if r < phi:
            v[r] = 1
        else:
            s = r - phi
            for k in range(p - 1):
                v[s + k * p ** (a - 1)] = -1
        _axis[key] = v
    return v

_fac = {}
def vec(b, d):
    f = _fac.get(d)
    if f is None:
        f = sorted(factor(d).items())
        _fac[d] = f
    v = np.ones(1, dtype=np.int8)
    for p, a in f:
        v = np.kron(v, axis_vec(b % (p ** a), p, a))
    return v

_signs = {}
def signs(h):
    # row i: sign of element k is -1 if bit k of i is set
    s = _signs.get(h)
    if s is None:
        idx = np.arange(1 << h)
        s = np.empty((1 << h, h), dtype=np.float32)
        for k in range(h):
            s[:, k] = 1 - 2 * ((idx >> k) & 1)
        _signs[h] = s
    return s

def badmask(B, d):
    """boolean mask over the 2^m signings of the list B (index bit k set = sign -1 on B[k]): bad at d."""
    m = len(B)
    h1 = m // 2
    h2 = m - h1
    V = np.array([vec(b, d) for b in B], dtype=np.float32)
    L = (signs(h1) @ V[:h1]).astype(np.int8)
    R = (-(signs(h2) @ V[h1:])).astype(np.int8)
    mask = np.zeros(1 << m, dtype=bool)
    dl = {}
    for i in range(1 << h1):
        dl.setdefault(L[i].tobytes(), []).append(i)
    dr = {}
    for j in range(1 << h2):
        k = R[j].tobytes()
        if k in dl:
            dr.setdefault(k, []).append(j)
    for k, js in dr.items():
        ia = np.array(dl[k], dtype=np.int64)
        ja = np.array(js, dtype=np.int64) << h1
        mask[np.add.outer(ia, ja).ravel()] = True
    return mask

def allmasks(B, n):
    return {d: badmask(B, d) for d in divisors(n)}

def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k

def split3(B, n):
    """(split level, sorted sizes, list of classes as index lists) ; level None if B never splits"""
    for j in range(1, v3(n) + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            cs = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in cs), cs
    return None, (len(B),), [list(range(len(B)))]

def sumsmask(m, idxs):
    """array over the 2^m signings: the sum of the signs on the positions idxs"""
    idx = np.arange(1 << m)
    s = np.zeros(1 << m, dtype=np.int8)
    for k in idxs:
        s += (1 - 2 * ((idx >> k) & 1)).astype(np.int8)
    return s

def zmask(B, n, j=0, masks=None):
    """Z_j(B) from the definition: outside F_0, and for some d = 3^v e (v > j, 3 does not divide e):
    bad at d and at no divisor of e."""
    if masks is None:
        masks = allmasks(B, n)
    k3 = v3(n)
    n0 = n // 3 ** k3
    z = np.zeros(1 << len(B), dtype=bool)
    for e in divisors(n0):
        nb = np.zeros(1 << len(B), dtype=bool)
        for g in divisors(e):
            nb |= masks[g]
        nb = ~nb
        for v in range(j + 1, k3 + 1):
            z |= masks[3 ** v * e] & nb
    z &= ~masks[1]
    return z

def pieces14(B, n, masks=None):
    """for a multiset B: split, |II \\ F_0|, |III \\ F_0|, |N'|, |Bad|, |Z_0|"""
    if masks is None:
        masks = allmasks(B, n)
    j0, sizes, cs = split3(B, n)
    M = 1 << len(B)
    F0 = masks[1]
    k3 = v3(n)
    n0 = n // 3 ** k3
    N = np.zeros(M, dtype=bool)
    for e in divisors(n0):
        N |= masks[e]
    II = np.zeros(M, dtype=bool)
    III = np.zeros(M, dtype=bool)
    bad = np.zeros(M, dtype=bool)
    for d in masks:
        bad |= masks[d]
        if j0 is not None:
            if v3(d) == j0:
                II |= masks[d]
            elif v3(d) > j0:
                III |= masks[d]
    z = zmask(B, n, 0, masks)
    return dict(j0=j0, sizes=sizes, II=int((II & ~F0).sum()), III=int((III & ~F0).sum()),
                IIo=int((II & ~N).sum()), IIIo=int((III & ~N).sum()),
                Np=int((N & ~F0).sum()), bad=int(bad.sum()), Z=int(z.sum()))

# T14's table (Theorem A14): 3-split -> (second column, third column); for two classes the second is the bracket
T14 = {
    (14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (12, 1, 1): (330, 0), (11, 3): (0, 468),
    (11, 2, 1): (0, 0), (10, 4): (12, 240), (10, 3, 1): (276, 0), (10, 2, 2): (436, 160),
    (9, 5): (52, 570), (9, 4, 1): (254, 0), (9, 3, 2): (176, 252), (8, 6): (0, 316), (8, 5, 1): (260, 0),
    (8, 4, 2): (460, 96), (8, 3, 3): (276, 172), (7, 7): (64, 462), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256),
    (7, 4, 3): (312, 216), (6, 6, 2): (450, 120), (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192),
}

def zcap(sizes):
    if sizes == (10, 2, 2):
        return 580
    if len(sizes) == 1:
        return 0
    if len(sizes) == 2:
        return T14[sizes][1]
    return T14[sizes][0] + T14[sizes][1]
