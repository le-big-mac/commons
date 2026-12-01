# Referee's own exact counter (written from the definition; not from the author's code).
# A signing eps of a multiset A in Z_n is bad at d (d | n) if sum eps_b zeta^b = 0 for zeta of order d.
# Exact arithmetic: Z[zeta_d] = tensor product of Z[x]/Phi_{p^k}(x) over the prime powers of d, with the basis
# x^0..x^(phi-1) in each factor; the element b goes to the tensor product of the coordinate vectors of x^(b mod p^k).
# A random integer projection finds candidates (a zero vector always projects to 0), every candidate is then
# verified on the full integer vector: no false positives, no false negatives.
import numpy as np
from functools import lru_cache
import random

def factor(n):
    f = {}
    p = 3
    assert n % 2 == 1
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return tuple(sorted(ds))

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

def epart(d):
    while d % 3 == 0:
        d //= 3
    return d

@lru_cache(None)
def ppmat(p, k):
    q = p ** k
    s = q // p
    ph = q - s
    M = np.zeros((q, ph), dtype=np.int64)
    for r in range(q):
        if r < ph:
            M[r, r] = 1
        else:
            t = r - ph
            for i in range(p - 1):
                M[r, i * s + t] = -1
    return M

@lru_cache(None)
def elvec(r, d):
    v = np.ones(1, dtype=np.int64)
    for p, k in sorted(factor(d).items()):
        v = np.kron(v, ppmat(p, k)[r % p ** k])
    return v

@lru_cache(None)
def wvec(d):
    rng = random.Random(1000003 * d + 17)
    ph = len(elvec(0, d))
    return np.array([rng.randrange(-(1 << 28), 1 << 28) for _ in range(ph)], dtype=np.int64)

@lru_cache(None)
def proj(r, d):
    return int(elvec(r, d) @ wvec(d))

@lru_cache(None)
def signs(m):
    idx = np.arange(1 << m)
    S = np.empty((1 << m, m), dtype=np.int64)
    for i in range(m):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    return S

@lru_cache(None)
def sums(m):
    return signs(m).sum(axis=1)

def badsets(A, n):
    """dict d -> sorted numpy array of the indices of the signings of A that are bad at d (exact)."""
    m = len(A)
    S = signs(m)
    out = {}
    for d in divisors(n):
        h = np.array([proj(b % d, d) for b in A], dtype=np.int64)
        cand = np.nonzero((S @ h) == 0)[0]
        if len(cand):
            V = np.stack([elvec(b % d, d) for b in A]).astype(np.float64)
            ok = ~((S[cand].astype(np.float64) @ V).any(axis=1))   # exact: small integers in floating point
            cand = cand[ok]
        out[d] = cand
    return out

def masks(A, n):
    """dict signing index -> bitmask over divisors(n) (bit i for the i-th divisor) for the bad signings."""
    bs = badsets(A, n)
    mk = {}
    for i, d in enumerate(divisors(n)):
        bit = 1 << i
        for s in bs[d].tolist():
            mk[s] = mk.get(s, 0) | bit
    return mk

def split(A, n):
    """(j, sizes sorted descending, classes as lists of positions) or (None, (m,), [all])"""
    a = v3(n)
    for k in range(1, a + 1):
        cl = {}
        for i, b in enumerate(A):
            cl.setdefault(b % 3 ** k, []).append(i)
        if len(cl) > 1:
            cls = sorted(cl.values(), key=lambda c: -len(c))
            return k, tuple(len(c) for c in cls), cls
    return None, (len(A),), [list(range(len(A)))]

def crt(r3, q3, rq, q):
    # element of Z_(q3*q) that is r3 mod q3 and rq mod q
    if q == 1:
        return r3 % q3
    inv = pow(q3, -1, q)
    return (r3 + q3 * (((rq - r3) * inv) % q)) % (q3 * q)

def rand3(m, a, rng, pstay=0.35, ppair=0.5):
    res = [0] * m
    def rec(idx, k):
        if k == a or not idx:
            return
        if len(idx) == 1 or rng.random() < pstay:
            dg = rng.randrange(3)
            for i in idx:
                res[i] += dg * 3 ** k
            rec(idx, k + 1)
            return
        groups = [[], [], []]
        if rng.random() < ppair and len(idx) % 2 == 0:
            for t in range(0, len(idx), 2):
                groups[rng.randrange(3)].extend(idx[t:t + 2])
        else:
            for i in idx:
                groups[rng.randrange(3)].append(i)
        for dg, g in enumerate(groups):
            for i in g:
                res[i] += dg * 3 ** k
            rec(g, k + 1)
    rec(list(range(m)), 0)
    return res

def randq(m, q, rng, fam):
    """residues modulo the part q prime to 3"""
    if q == 1:
        return [0] * m
    if fam == 'free':
        return [rng.randrange(q) for _ in range(m)]
    if fam == 'few':
        pool = [rng.randrange(q) for _ in range(rng.choice([1, 2, 2, 3]))]
        return [rng.choice(pool) for _ in range(m)]
    if fam == 'pairs':
        out = []
        pool = [rng.randrange(q) for _ in range(rng.choice([2, 3, 5]))]
        for t in range(0, m, 2):
            c = rng.choice(pool)
            out += [c, c if rng.random() < 0.8 else rng.choice(pool)]
        return out[:m]
    if fam == 'five':
        # two elements in each class modulo 5 (m = 10): all-plus is bad at 5
        assert m == 10 and q % 5 == 0
        r = q // 5
        base = [rng.randrange(q) for _ in range(rng.choice([1, 1, 2]))]
        cls = [0, 1, 2, 3, 4] * 2
        if rng.random() < 0.5:
            cls = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        else:
            rng.shuffle(cls)
        out = []
        for c in cls:
            b = rng.choice(base)
            # same residue modulo q/5-part as b where possible, class c modulo 5
            out.append(crt5(b, c, q))
        return out
    raise ValueError(fam)

def crt5(b, c, q):
    # residue modulo q that is c modulo 5 and b modulo q' where q = 5^t q' ... keep simple: change b to class c modulo 5
    # by adding a multiple of q/5^t (t = exponent of 5 in q) when q/5^t is prime to 5
    t = 0
    qq = q
    while qq % 5 == 0:
        qq //= 5
        t += 1
    for s in range(5):
        x = (b + s * qq) % q
        if x % 5 == c:
            return x
    return (b - b % 5 + c) % q
