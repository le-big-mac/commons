# Referee's own counter, written from the definition (not from the author's code).
# A signing eta of a multiset (b_1..b_m) of Z_n is "bad at d" (d | n) if  sum eta_i x^(b_i) = 0 mod Phi_d(x),
# i.e. the signed sum vanishes at the primitive d-th roots of unity.  Exact integer arithmetic.
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3
        j += 1
    return j


def _polydiv_exact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    lb = len(b)
    assert b[-1] == 1
    for i in range(len(a) - lb, -1, -1):
        c = a[i + lb - 1]
        q[i] = c
        if c:
            for j in range(lb):
                a[i + j] -= c * b[j]
    assert all(x == 0 for x in a)
    return q


_cyc = {}


def cyclo(d):
    if d not in _cyc:
        rad = 1
        for p in range(2, d + 1):
            if d % p == 0 and all(p % q for q in range(2, p)):
                rad *= p
        if rad < d:
            # Phi_d(x) = Phi_rad(x^(d/rad))
            base = cyclo(rad)
            st = d // rad
            num = [0] * ((len(base) - 1) * st + 1)
            for i, c in enumerate(base):
                num[i * st] = c
            _cyc[d] = num
            return num
        num = [0] * (d + 1)
        num[0] = -1
        num[d] = 1
        for dp in divisors(d):
            if dp < d:
                num = _polydiv_exact(num, cyclo(dp))
        _cyc[d] = num
    return _cyc[d]


_pw = {}


def powvecs(d):
    """array (d, phi(d)): row b = coordinates of x^b modulo Phi_d(x) in the basis 1, x, ..., x^(phi-1)."""
    if d not in _pw:
        P = np.array(cyclo(d), dtype=np.int64)
        phi = len(P) - 1
        low = P[:phi].copy()
        out = np.zeros((d, phi), dtype=np.int64)
        v = np.zeros(phi, dtype=np.int64)
        v[0] = 1
        for b in range(d):
            out[b] = v
            top = v[-1]
            v = np.roll(v, 1)
            v[0] = 0
            if top:
                v -= top * low
        # check: x^d = 1
        assert v[0] == 1 and not v[1:].any()
        assert np.abs(out).max() < 10 ** 6
        _pw[d] = out
    return _pw[d]


_signs = {}


def signs(m):
    """(2^m, m) array, entry [s, i] = +1 if bit i of s is 0, -1 if it is 1."""
    if m not in _signs:
        s = np.arange(1 << m)[:, None]
        _signs[m] = (1 - 2 * ((s >> np.arange(m)) & 1)).astype(np.int64)
    return _signs[m]


def allsums(w):
    """signed sums of the vector w over all signings, index s as in signs()."""
    s = np.zeros(1, dtype=np.int64)
    for x in w:
        s = np.concatenate([s + x, s - x])
    return s


_func = {}


def bad_at(els, n, d):
    """boolean array of length 2^m: which signings of the multiset els (residues mod n) are bad at d. Exact."""
    m = len(els)
    V = powvecs(d)[[b % d for b in els]]  # m x phi
    if d not in _func:
        rng = np.random.default_rng(1000 + d)
        _func[d] = rng.integers(-(1 << 20), 1 << 20, size=V.shape[1])
    w = V @ _func[d]
    h = m // 2
    A = allsums(w[:h])
    B = allsums(w[h:])
    tot = (B[:, None] + A[None, :]).ravel()  # index = hi * 2^h + lo
    cand = np.flatnonzero(tot == 0)
    res = np.zeros(1 << m, dtype=bool)
    if len(cand):
        phi = V.shape[1]
        step = max(1, 4000000 // phi)
        ar = np.arange(m)
        for st in range(0, len(cand), step):
            c = cand[st:st + step]
            sg = 1 - 2 * ((c[:, None] >> ar) & 1)
            full = sg @ V
            ok = ~full.any(axis=1)
            res[c[ok]] = True
    return res


def bad_all(els, n):
    """dict d -> boolean array over signings."""
    return {d: bad_at(els, n, d) for d in divisors(n)}


def split_of(els, n):
    """(split level j0, list of classes as lists of positions) ; (None, None) if never split at 3."""
    k = v3(n)
    for j in range(1, k + 1):
        q = 3 ** j
        r = [b % q for b in els]
        if len(set(r)) > 1:
            cl = {}
            for i, x in enumerate(r):
                cl.setdefault(x, []).append(i)
            return j, list(cl.values())
    return None, None


def crt(r3, q3, rm, m):
    """the residue mod q3*m that is r3 mod q3 and rm mod m."""
    if m == 1:
        return r3 % q3
    inv = pow(q3, -1, m)
    return (r3 + q3 * (((rm - r3) * inv) % m)) % (q3 * m)
