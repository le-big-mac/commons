# zcore.py -- referee z20ba's own counter, written from the definitions (not the author's lib3.py, not Z20's zcnt.py).
# A signing of a multiset (b_1..b_m) of Z_n is bad at d | n if  sum_b eps_b zeta_d^b = 0  (zeta_d a primitive d-th root).
# Exact: zeta_d := product over prime powers q || d of zeta_q;  zeta_d^b = prod zeta_q^(b mod q); Z[zeta_d] is the tensor
# product of the Z[zeta_q], with the Z-basis prod zeta_q^(r_q), 0 <= r_q < phi(q).  The vector of zeta_d^b is the Kronecker
# product of the vectors of zeta_q^(b mod q); for q = p^a, r >= phi(q): zeta^r = - sum_{t<p-1} zeta^(r-phi(q)+t*q/p).
# For each d: V = (m x phi(d)) integer matrix; a signing eps is bad at d  iff  eps.V = 0  iff  eps.V_J = 0 for a set J of
# columns that spans the column space over Q (exact elimination in Python integers).  All 2^m signings are filtered by one
# exact integer functional of the columns J (a necessary condition), and the survivors are checked exactly on all of J.
# Signing index s: bit t of s set  <=>  sign of element t is -1.
import math
import numpy as np

def factorize(n):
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
    for p, a in factorize(n):
        ds = [d * p**k for d in ds for k in range(a + 1)]
    return sorted(ds)

def ppvec(p, a, r):
    q = p**a; phi = q - q // p; r %= q
    v = np.zeros(phi, dtype=np.int64)
    if r < phi:
        v[r] = 1
    else:
        s = r - phi; step = q // p
        for t in range(p - 1):
            v[s + t * step] = -1
    return v

def vecs(d, elems):
    fac = factorize(d)
    rows = []
    for b in elems:
        v = np.ones(1, dtype=np.int64)
        for p, a in fac:
            v = np.kron(v, ppvec(p, a, b))
        rows.append(v)
    return np.array(rows, dtype=np.int64)

def colbasis(V):
    m = V.shape[0]
    U = np.unique(V, axis=1)
    piv = []; basis = []
    for j in range(U.shape[1]):
        w0 = [int(x) for x in U[:, j]]
        w = w0
        for lead, p in piv:
            b = w[lead]
            if b:
                a = p[lead]
                w = [a * x - b * y for x, y in zip(w, p)]
        g = 0
        for x in w: g = math.gcd(g, x)
        if g:
            w = [x // g for x in w]
            lead = next(i for i, x in enumerate(w) if x)
            piv.append((lead, w)); basis.append(w0)
            if len(piv) == m: break
    return basis

_rng = np.random.default_rng(20261202)

def badset(d, elems):
    """boolean array over the 2^m signings: bad at d (exact); None if no signing is bad at d"""
    m = len(elems)
    V = vecs(d, elems)
    B = colbasis(V)
    r = len(B)
    if r == m: return None
    Bm = np.array(B, dtype=np.int64).T.reshape(m, r)
    coef = _rng.integers(1, 1 << 28, size=r, dtype=np.int64)
    w = Bm @ coef
    h = np.zeros(1, dtype=np.int64)
    for t in range(m):
        h = np.concatenate([h + w[t], h - w[t]])
    cand = np.flatnonzero(h == 0)
    out = np.zeros(1 << m, dtype=bool)
    if len(cand):
        signs = 1 - 2 * ((cand[:, None] >> np.arange(m)) & 1)
        ok = ~np.any(signs @ Bm, axis=1)
        out[cand[ok]] = True
    return out

def badmask(n, elems, divs=None):
    """uint64 array over signings: bit k set iff bad at divs[k]"""
    if divs is None: divs = divisors(n)
    assert len(divs) <= 64
    m = len(elems)
    mask = np.zeros(1 << m, dtype=np.uint64)
    for k, d in enumerate(divs):
        bs = badset(d, elems)
        if bs is not None:
            mask |= (bs.astype(np.uint64) << np.uint64(k))
    return divs, mask

def subsum(m, idxs):
    """array over signings: sum of the signs on the elements idxs"""
    s = np.zeros(1, dtype=np.int8)
    S = set(idxs)
    for t in range(m):
        if t in S: s = np.concatenate([s + 1, s - 1])
        else: s = np.concatenate([s, s])
    return s

def bits(divs, pred):
    b = 0
    for k, d in enumerate(divs):
        if pred(d): b |= (1 << k)
    return np.uint64(b)

def v3(d):
    j = 0
    while d % 3 == 0: d //= 3; j += 1
    return j

def split(n, elems):
    """(j1, list of classes (lists of indices) modulo 3^j1), or (None, [all]) if there is no split level"""
    j = 1
    while n % 3**j == 0:
        cl = {}
        for t, b in enumerate(elems): cl.setdefault(b % 3**j, []).append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(range(len(elems)))]

def zsets(n, elems):
    """from the definitions (W18's words): Z, Z_II, Z_III, E, S', Y, N', F0-complement, witness table"""
    m = len(elems)
    divs, mask = badmask(n, elems)
    sig = subsum(m, range(m))
    j1, classes = split(n, elems)
    N = 1 << m
    Z = np.zeros(N, dtype=bool); ZII = np.zeros(N, dtype=bool); ZIII = np.zeros(N, dtype=bool); Zlow = np.zeros(N, dtype=bool)
    wit = {}
    for k, d in enumerate(divs):
        j = v3(d)
        if j == 0: continue
        e = d // 3**j
        dm = bits(divs, lambda x: e % x == 0)
        w = ((mask >> np.uint64(k)) & np.uint64(1)).astype(bool) & ((mask & dm) == 0)
        if w.any():
            wit[(j, e)] = w
            Z |= w
            if j1 is not None and j == j1: ZII |= w
            elif j1 is not None and j > j1: ZIII |= w
            else: Zlow |= w
    res = dict(n=n, elems=elems, divs=divs, mask=mask, sig=sig, j1=j1, classes=classes, Z=Z, ZII=ZII, ZIII=ZIII, Zlow=Zlow, wit=wit)
    p3 = bits(divs, lambda x: x > 1 and x % 3 != 0)
    res['Np'] = (sig != 0) & ((mask & p3) != 0)
    if j1 is not None and len(classes) == 3:
        cs = [subsum(m, c) for c in classes]
        alleq = (cs[0] == cs[1]) & (cs[1] == cs[2])
        res['cs'] = cs
        res['E'] = alleq & (cs[0] != 0)
        IIm = bits(divs, lambda x: v3(x) == j1)
        II = (mask & IIm) != 0
        res['Sp'] = II & (sig != 0) & ~alleq
        res['Y'] = res['Sp'] & ZII
    return res

def nprime_exc(n, elems):
    """N'(A) and Exc(A) from R16a's definitions: D(eta) = divisors e > 1 prime to 3 at which eta is bad;
    Exc(A) = the eta in N'(A) for which no member of D(eta) divides all the others.  Returns (set of indices of N', set of Exc, dict eta -> D)"""
    m = len(elems)
    divs = [d for d in divisors(n) if d % 3 != 0]
    divs, mask = badmask(n, elems, divs)
    sig = subsum(m, range(m))
    p3 = bits(divs, lambda x: x > 1)
    idx = np.flatnonzero((sig != 0) & ((mask & p3) != 0))
    Dm = {}
    exc = set()
    for s in idx:
        mk = int(mask[s])
        D = [d for k, d in enumerate(divs) if d > 1 and (mk >> k) & 1]
        Dm[int(s)] = D
        if not any(all(e % g == 0 for e in D) for g in D):
            exc.add(int(s))
    return set(int(s) for s in idx), exc, Dm
