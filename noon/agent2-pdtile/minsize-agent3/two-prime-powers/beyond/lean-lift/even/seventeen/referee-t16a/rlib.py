# Referee's library (written from the definitions, not from the author's code).
# A multiset B of m elements of Z_n, n odd; a signing is bad at d | n if
# sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of unity.
# Instrument: (1) necessary condition modulo a prime P = 1 mod n (element of order d),
# (2) every survivor is confirmed by exact integer arithmetic modulo the cyclotomic
# polynomial Phi_d.  So every "bad at d" reported is exact.
import numpy as np
from functools import lru_cache

FALSEPOS = [0]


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


@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return tuple(sorted(ds))


def mobius(n):
    f = factor(n)
    if any(a > 1 for a in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


@lru_cache(None)
def cyclo(d):
    num = [1]
    dens = []
    for e in divisors(d):
        mu = mobius(d // e)
        if mu == 1:
            new = [0] * (len(num) + e)
            for i, c in enumerate(num):
                new[i + e] += c
                new[i] -= c
            num = new
        elif mu == -1:
            dens.append(e)
    for e in dens:
        deg = len(num) - 1
        q = [0] * (deg - e + 1)
        for i in range(deg, e - 1, -1):
            qi = q[i] if i <= deg - e else 0
            q[i - e] = num[i] + qi
        # check the remainder
        chk = [0] * (len(q) + e)
        for i, c in enumerate(q):
            chk[i + e] += c
            chk[i] -= c
        assert chk == num, ('division', d, e)
        num = q
    assert len(num) - 1 == phi(d) and num[-1] == 1
    return tuple(num)


@lru_cache(None)
def powtable(d):
    """row r = coefficients of x^r modulo Phi_d, r = 0..d-1"""
    ph = phi(d)
    c = cyclo(d)
    red = -np.array(c[:ph], dtype=np.int64)
    T = np.zeros((d + 1, ph), dtype=np.int64)
    T[0, 0] = 1 if ph > 0 else 0
    for r in range(1, d + 1):
        prev = T[r - 1]
        top = prev[ph - 1]
        T[r, 1:] = prev[:-1]
        T[r, 0] = 0
        if top:
            T[r] += top * red
    assert T[d, 0] == 1 and not T[d, 1:].any(), ('x^d is not 1', d)
    assert np.abs(T).max() < 2 ** 40
    return T[:d]


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


@lru_cache(None)
def hashparams(n):
    k = (1 << 40) // n
    while True:
        k += 1
        P = k * n + 1
        if is_prime(P):
            break
    h = 2
    while True:
        g = pow(h, (P - 1) // n, P)
        if all(pow(g, n // p, P) != 1 for p in factor(n)):
            break
        h += 1
    assert pow(g, n, P) == 1
    return P, g


@lru_cache(None)
def hashtab(n, d):
    P, g = hashparams(n)
    gd = pow(g, n // d, P)
    t = [1]
    for _ in range(d - 1):
        t.append(t[-1] * gd % P)
    return np.array(t, dtype=np.int64)


@lru_cache(None)
def signs(m):
    """half of the signings: first sign +.  index s = lo + 2^(h-1) * hi"""
    h = m // 2
    nlo = 1 << (h - 1)
    nhi = 1 << (m - h)
    Elo = np.ones((nlo, h), dtype=np.int64)
    for s in range(nlo):
        for j in range(1, h):
            if (s >> (j - 1)) & 1:
                Elo[s, j] = -1
    Ehi = np.ones((nhi, m - h), dtype=np.int64)
    for s in range(nhi):
        for j in range(m - h):
            if (s >> j) & 1:
                Ehi[s, j] = -1
    E = np.zeros((nlo * nhi, m), dtype=np.int64)
    E[:, :h] = np.tile(Elo, (nhi, 1))
    E[:, h:] = np.repeat(Ehi, nlo, axis=0)
    ssum = E.sum(axis=1)
    return E, Elo, Ehi, ssum


def badsets(B, n):
    """dict d -> boolean array over the half of the signings (first sign +); exact."""
    m = len(B)
    E, Elo, Ehi, ssum = signs(m)
    h = m // 2
    P, _ = hashparams(n)
    res = {1: ssum == 0}
    Ba = np.array(B, dtype=np.int64)
    for d in divisors(n)[1:]:
        r = Ba % d
        w = hashtab(n, d)[r]
        lo = Elo @ w[:h]
        hi = Ehi @ w[h:]
        tot = (hi[:, None] + lo[None, :]).ravel()
        mask = (tot % P) == 0
        idx = np.flatnonzero(mask)
        if len(idx):
            M = powtable(d)[r]
            S = E[idx] @ M
            ok = ~S.any(axis=1)
            if not ok.all():
                FALSEPOS[0] += int((~ok).sum())
                mask[idx[~ok]] = False
        res[d] = mask
    return res


def tree(B, p, a):
    """level i -> (tuple of sizes of the full groups, R, list of groups);
    a group is (key, {subclass residue: [indices]})"""
    out = {}
    for i in range(1, a + 1):
        groups = {}
        for idx, b in enumerate(B):
            groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(idx)
        full = []
        R = 0
        for key, subs in groups.items():
            if len(subs) == p:
                full.append(tuple(sorted((len(v) for v in subs.values()), reverse=True)))
            else:
                R += sum(len(v) for v in subs.values())
        full.sort(reverse=True)
        out[i] = (tuple(full), R, groups)
    return out


def crt(res, mods):
    """res[i] modulo mods[i] (pairwise coprime) -> residue modulo the product"""
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n
