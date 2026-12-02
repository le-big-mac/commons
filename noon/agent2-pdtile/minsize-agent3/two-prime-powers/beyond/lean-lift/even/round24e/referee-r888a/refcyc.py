# Referee's exact counter, from the definition: a signing is bad at d if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact arithmetic: for d = prod q_j (prime powers), zeta = prod zeta_(q_j), and zeta^b is written in the basis
# prod_j zeta_(q_j)^(i_j), 0 <= i_j < phi(q_j), of Q(zeta_d) (the tensor product of the fields Q(zeta_(q_j))), with
# x^r reduced modulo Phi_(p^k)(x) = 1 + x^s + ... + x^((p-1)s), s = p^(k-1).  All entries are integers.
# A multiset is given by its residues: R[b][j] = b modulo p_j^(a_j), for the modulus n = prod p_j^(a_j).
import itertools
import numpy as np

_T = {}
def table(p, k):
    key = (p, k)
    if key not in _T:
        q = p ** k; s = q // p; phi = q - s
        T = np.zeros((q, phi), dtype=np.int64)
        for r in range(phi):
            T[r, r] = 1
        for j in range(s):
            r = (p - 1) * s + j
            for t in range(p - 1):
                T[r, t * s + j] = -1
        _T[key] = T
    return _T[key]

def divisors(primes):
    # primes: list of (p, a); yields exponent tuples, the tuple of zeros (d = 1) left out
    for ks in itertools.product(*[range(a + 1) for p, a in primes]):
        if any(ks):
            yield ks

def dval(primes, ks):
    d = 1
    for (p, a), k in zip(primes, ks):
        d *= p ** k
    return d

def vecs(R, primes, ks):
    # R: integer array (m, len(primes)); returns V (m, phi(d)) with V[b] = coordinates of zeta_d^b
    m = R.shape[0]
    V = np.ones((m, 1), dtype=np.int64)
    for j, ((p, a), k) in enumerate(zip(primes, ks)):
        if k == 0:
            continue
        T = table(p, k)[R[:, j] % (p ** k)]            # (m, phi_j)
        V = (V[:, :, None] * T[:, None, :]).reshape(m, -1)
    return V

_idx8 = np.arange(256, dtype=np.int64)
S8 = (1 - 2 * ((_idx8[:, None] >> np.arange(8)) & 1)).astype(np.int64)       # (256, 8): sign of element e is +1 if bit e is 0
SUM8 = S8.sum(axis=1)
_rng = np.random.default_rng(20261202)
_W = {}
def weights(n):
    if n not in _W:
        _W[n] = _rng.integers(1, 1 << 38, size=n, dtype=np.int64)
    return _W[n]

def bad8(R, primes, ks):
    # eight elements: boolean (256,), exact
    V = vecs(R, primes, ks)
    return ~((S8 @ V).any(axis=1))

def bad16(R, primes, ks):
    # sixteen elements: boolean (256, 256) indexed [h1 (elements 0..7), h2 (elements 8..15)], exact:
    # candidates by one integer linear form (a zero vector always gives 0), every candidate verified on the full vector
    V = vecs(R, primes, ks)
    pr = V @ weights(V.shape[1])
    a1 = S8 @ pr[:8]; a2 = S8 @ pr[8:]
    c1, c2 = np.nonzero(a1[:, None] == -a2[None, :])
    out = np.zeros((256, 256), dtype=bool)
    if len(c1):
        ok = np.ones(len(c1), dtype=bool)
        step = max(1, 4000000 // V.shape[1])
        for s in range(0, len(c1), step):
            sl = slice(s, s + step)
            ok[sl] = ~((S8[c1[sl]] @ V[:8] + S8[c2[sl]] @ V[8:]).any(axis=1))
        out[c1[ok], c2[ok]] = True
    return out

def bad24(R, primes, ks):
    # twenty-four elements: boolean (65536, 256) indexed [h1 + 256*h2, h3], exact (candidates by a linear form, then verified)
    V = vecs(R, primes, ks)
    pr = V @ weights(V.shape[1])
    a1 = S8 @ pr[:8]; a2 = S8 @ pr[8:16]; a3 = S8 @ pr[16:]
    s12 = (a1[:, None] + a2[None, :]).T.reshape(-1)          # index h1 + 256*h2
    order = np.argsort(s12, kind='stable'); srt = s12[order]
    lo = np.searchsorted(srt, -a3, side='left'); hi = np.searchsorted(srt, -a3, side='right')
    out = np.zeros((65536, 256), dtype=bool)
    for h3 in range(256):
        if hi[h3] > lo[h3]:
            c = order[lo[h3]:hi[h3]]
            h1 = c & 255; h2 = c >> 8
            step = max(1, 4000000 // V.shape[1])
            for s in range(0, len(c), step):
                sl = slice(s, s + step)
                ok = ~((S8[h1[sl]] @ V[:8] + S8[h2[sl]] @ V[8:16] + S8[h3] @ V[16:]).any(axis=1))
                out[c[sl][ok], h3] = True
    return out

def residues(elems, primes):
    return np.array([[b % (p ** a) for p, a in primes] for b in elems], dtype=np.int64)

def crt(R, primes):
    # the elements in Z_n from their residues
    n = 1
    for p, a in primes:
        n *= p ** a
    out = []
    for row in R:
        x = 0
        for (p, a), r in zip(primes, row):
            q = p ** a; m = n // q
            x = (x + int(r) * m * pow(m, -1, q)) % n
        out.append(x)
    return n, out
