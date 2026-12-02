"""R20b's counter, written from the definition (no other counter is imported).
A signing eps of B (elements of Z_n) is bad at d exactly if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
Take zeta = product over the prime powers q = p^k exactly dividing d of a primitive q-th root zeta_q; then
zeta^b = product of zeta_q^(b mod q).  Z[zeta_q] has the Z-basis zeta_q^r, 0 <= r < phi(q), and
zeta_q^(phi(q)+s) = -sum_{t=0}^{p-2} zeta_q^(t*q/p+s) for 0 <= s < q/p (from 1 + Y + ... + Y^(p-1) = 0, Y = zeta_q^(q/p));
the products of these basis elements over the prime powers are a Q-basis of Q(zeta_d).  So the signing is bad at d exactly
if every coefficient, an integer linear form in the signs, is 0.  forms_at gives these forms (the nonzero different ones).
bad_set: the set of the signings at which all forms vanish, EXACT: a random integer combination of the forms is evaluated
on all 2^m signings (low half + high half), and every signing that passes is then tested with every form in integers.
Signings are numbers: bit j set means the sign of element j is -1.
usage: import cnt24b"""
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items(): ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

def forms_at(B, d):
    m = len(B)
    if d == 1: return np.ones((1, m), dtype=np.int64)
    pp = sorted(factor(d).items()); cols = []
    for b in B:
        v = {(): 1}
        for p, k in pp:
            q = p ** k; phi = q - q // p; r = b % q
            comp = {r: 1} if r < phi else {t * (q // p) + (r - phi): -1 for t in range(p - 1)}
            v = {key + (i,): c * ci for key, c in v.items() for i, ci in comp.items()}
        cols.append(v)
    keys = {}
    for v in cols:
        for key in v: keys.setdefault(key, len(keys))
    F = np.zeros((len(keys), m), dtype=np.int64)
    for j, v in enumerate(cols):
        for key, c in v.items(): F[keys[key], j] += c
    F = np.unique(F, axis=0)
    return F[np.any(F != 0, axis=1)]

_signs = {}
def signs(h):
    if h not in _signs:
        idx = np.arange(2 ** h, dtype=np.int64)
        _signs[h] = np.stack([1 - 2 * ((idx >> j) & 1) for j in range(h)], axis=1)
    return _signs[h]

_rng = np.random.default_rng(20261202)
def bad_set(B, d):
    """sorted int64 array of the signings of B bad at d (exact)"""
    m = len(B); F = forms_at(B, d); hl = m // 2; hh = m - hl
    FL = F[:, :hl] @ signs(hl).T; FH = F[:, hl:] @ signs(hh).T          # forms x 2^hl, forms x 2^hh
    r = _rng.integers(1, 2 ** 36, size=F.shape[0], dtype=np.int64)
    gL = r @ FL; gH = r @ FH
    out = []; step = 256
    for a in range(0, len(gH), step):
        ih, il = np.nonzero((gH[a:a + step, None] + gL[None, :]) == 0)
        if len(ih): out.append(((ih.astype(np.int64) + a) << hl) | il.astype(np.int64))
    if not out: return np.zeros(0, dtype=np.int64)
    idx = np.concatenate(out); hi = idx >> hl; lo = idx & (2 ** hl - 1)
    FL = FL.astype(np.int16); FH = FH.astype(np.int16)
    ok = np.ones(len(idx), dtype=bool)
    for k in range(F.shape[0]):
        ok &= (FH[k, hi] + FL[k, lo]) == 0
    idx = idx[ok]; idx.sort()
    return idx

def bad_sets(B, n, ds=None):
    return {d: bad_set(B, d) for d in (divisors(n) if ds is None else ds)}

def brute_bad(B, d, idx):
    """for a test of the counter itself: is the signing idx bad at d, by floating point (abs < 1e-9)"""
    import cmath
    z = sum((1 - 2 * ((idx >> j) & 1)) * cmath.exp(2j * cmath.pi * (b % d) / d) for j, b in enumerate(B))
    return abs(z) < 1e-9

_pc = {}
def popcount(idx, bits):
    """number of set bits of idx (array) among its lowest `bits` bits"""
    if 12 not in _pc:
        t = np.zeros(4096, dtype=np.int64)
        for j in range(12): t += (np.arange(4096) >> j) & 1
        _pc[12] = t
    t = _pc[12]; idx = idx & (2 ** bits - 1); s = np.zeros(len(idx), dtype=np.int64); sh = 0
    while sh < bits:
        s += t[(idx >> sh) & 4095]; sh += 12
    return s

def crt(res, mods):
    x = 0; M = 1
    for r, q in zip(res, mods):
        # solve x + M t = r (mod q)
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
