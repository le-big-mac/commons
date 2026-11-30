# Referee's own library (written from the definitions, not from the authors' code).
# A signing eps of a multiset B in Z_n is bad at d (d | n) if  sum_b eps_b zeta^b = 0  for a primitive d-th root zeta.
# Exact arithmetic: Q(zeta_d) is the tensor product of the Q(zeta_q), q the prime powers of d, and
# zeta_d := prod_q zeta_q is a primitive d-th root; zeta_d^b = tensor of zeta_q^(b mod q); each zeta_q^r is written in
# the basis 1, x, ..., x^(phi(q)-1) modulo Phi_q(x) = 1 + x^s + ... + x^((p-1)s), s = q/p.  All entries are integers.
import numpy as np, functools, itertools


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
    return [d for d in range(1, n + 1) if n % d == 0]


@functools.lru_cache(maxsize=None)
def table(p, a):
    q = p ** a
    s = q // p
    ph = q - s
    T = np.zeros((q, ph), dtype=np.int64)
    v = np.zeros(ph, dtype=np.int64)
    v[0] = 1
    for r in range(q):
        T[r] = v
        c = int(v[ph - 1])
        w = np.zeros(ph, dtype=np.int64)
        w[1:] = v[:-1]
        if c:
            for t in range(p - 1):
                w[t * s] -= c          # x^ph = -(1 + x^s + ... + x^((p-2)s))
        v = w
    assert v[0] == 1 and not v[1:].any(), "x^q is not 1"
    return T


def vecs(els, d):
    """len(els) x phi(d) integer matrix: row b = zeta_d^b in the tensor basis (d = 1: the column of ones)."""
    M = np.ones((len(els), 1), dtype=np.int64)
    for p, a in sorted(factor(d).items()):
        q = p ** a
        rows = table(p, a)[[b % q for b in els]]
        M = (M[:, :, None] * rows[:, None, :]).reshape(len(els), -1)
    return M


@functools.lru_cache(maxsize=None)
def signs(m):
    """2^m x m matrix of +-1; bit k of the row index set means sign -1 on element k."""
    idx = np.arange(1 << m)
    S = np.ones((1 << m, m), dtype=np.float64)
    for k in range(m):
        S[:, k] = 1 - 2 * ((idx >> k) & 1)
    return S


def bad_at(els, d):
    """boolean array over the 2^m signings: bad at d (exact: small integers in float64)."""
    M = vecs(els, d)
    M = M[:, M.any(axis=0)]
    if M.shape[1] == 0:
        return np.ones(1 << len(els), dtype=bool)
    M = np.unique(M, axis=1).astype(np.float64)
    V = signs(len(els)) @ M
    return ~V.any(axis=1)


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def split3(els, n):
    """(split level j, sizes of the classes modulo 3^j, largest first, the classes as index lists) or (None, (m,), [all])."""
    for j in range(1, v3(n) + 1):
        cl = {}
        for i, b in enumerate(els):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in parts), parts
    return None, (len(els),), [list(range(len(els)))]


def pieces(els, n):
    """From the definition, for a multiset of at most ~16 elements: dict with the 3-split and the numbers of signings
    F0, N' (bad at some e prime to 3, sum not 0), II\\F0, III\\F0, O* = (II u III)\\F0, bad, and the boolean arrays."""
    m = len(els)
    j, sizes, parts = split3(els, n)
    S = signs(m)
    f0 = (S.sum(axis=1) == 0)
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    below = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        if d == 1:
            N |= f0
            continue
        b = bad_at(els, d)
        v = v3(d)
        if v == 0:
            N |= b
        elif j is not None and v == j:
            II |= b
        elif j is not None and v > j:
            III |= b
        else:
            below |= b      # 0 < v < j, or no split level: Lemma T's first case says these are bad at d / 3^v
    out = dict(j=j, split=sizes, parts=parts, F0=int(f0.sum()), Np=int((N & ~f0).sum()),
               II=int((II & ~f0).sum()), III=int((III & ~f0).sum()), O=int(((II | III) & ~f0).sum()),
               a_f0=f0, a_N=N, a_II=II, a_III=III, below_not_in_N=int((below & ~N).sum()))
    return out


def all_bad(els, n):
    """boolean array: bad at some divisor of n (every divisor, from the definition)."""
    m = len(els)
    bad = (signs(m).sum(axis=1) == 0)
    for d in divisors(n):
        if d > 1:
            bad |= bad_at(els, d)
    return bad


def crt(res, mods):
    """the x modulo prod(mods) with x = res[i] modulo mods[i] (pairwise coprime)."""
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n
