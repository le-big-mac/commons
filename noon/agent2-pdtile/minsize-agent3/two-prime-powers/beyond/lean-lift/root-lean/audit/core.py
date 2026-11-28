# Shared helpers for the audit, written from the Lean definitions (Pnq/SignDefs.lean, Pnq/SignAll.lean).
# Exact integer arithmetic throughout (numpy int64 only for sums of small integers).
import numpy as np
from functools import lru_cache
from math import comb


def polydivmod(a, b):
    """exact division of the integer polynomial a by the MONIC integer polynomial b (lists, low degree first)"""
    a = list(a)
    db = len(b) - 1
    assert b[-1] == 1
    q = [0] * max(len(a) - db, 1)
    for k in range(len(a) - 1, db - 1, -1):
        c = a[k]
        if c:
            q[k - db] = c
            for j in range(db + 1):
                a[k - db + j] -= c * b[j]
    return q, a[:db]


@lru_cache(None)
def cyclo(d):
    """the cyclotomic polynomial Phi_d over Z, by exact division of X^d - 1 by the Phi_c, c | d, c < d.
    Phi_0 = 1 as in Mathlib (Polynomial.cyclotomic_zero)."""
    if d == 0:
        return (1,)
    num = [-1] + [0] * (d - 1) + [1]
    for c in range(1, d):
        if d % c == 0:
            num, r = polydivmod(num, list(cyclo(c)))
            assert not any(r)
            while len(num) > 1 and num[-1] == 0:
                num.pop()
    return tuple(num)


_remtab = {}


def rem_pow(a, D):
    """the remainder of X^a (the exponent a NOT reduced) on division by Phi_D, as a tuple of deg(Phi_D) integers;
    computed by a -> a+1: multiply by X and subtract the top coefficient times Phi_D (this is long division)."""
    tab = _remtab.setdefault(D, [])
    phi = cyclo(D)
    deg = len(phi) - 1
    if not tab:
        if deg == 0:
            tab.append(())
        else:
            tab.append(tuple([1] + [0] * (deg - 1)))
    while len(tab) <= a:
        r = tab[-1]
        if deg == 0:
            tab.append(())
            continue
        top = r[-1]
        s = [0] + list(r[:-1])
        if top:
            for j in range(deg):
                s[j] -= top * phi[j]
        tab.append(tuple(s))
    return tab[a]


@lru_cache(None)
def signs(m):
    """all 2^m signings as a (2^m, m) matrix of +1/-1; row index bit k set <-> element k has the sign +"""
    idx = np.arange(1 << m, dtype=np.int64)
    cols = [((idx >> k) & 1) * 2 - 1 for k in range(m)]
    return np.stack(cols, axis=1).astype(np.int64) if m else np.zeros((1, 0), dtype=np.int64)


def bad_mask(e, D):
    """boolean vector over all signings: Phi_D divides P e eps = sum of +-X^(e k).
    Since Phi_D is monic, it divides P iff the remainder of P is 0, and the remainder is linear in P."""
    m = len(e)
    deg = len(cyclo(D)) - 1
    if deg == 0:
        return np.ones(1 << m, dtype=bool)
    R = np.array([rem_pow(x, D) for x in e], dtype=np.int64).reshape(m, deg)
    S = signs(m) @ R
    return ~S.any(axis=1)


def bad_literal(e, eps, D):
    """BadAt e eps D read literally: build P with the exponents not reduced, divide by Phi_D, is the remainder 0?"""
    P = [0] * (max(e) + 1 if e else 1)
    for x, s in zip(e, eps):
        P[x] += s
    phi = list(cyclo(D))
    if len(phi) == 1:
        return True
    if len(P) < len(phi):
        return not any(P)
    _, r = polydivmod(P, phi)
    return not any(r)


def factorization(n):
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


def mu(t):
    """mu t = sup over the primes p of t of (p - 1) * v_p(t); 0 for t = 0, 1"""
    if t <= 1:
        return 0
    return max((p - 1) * v for p, v in factorization(t).items())


def live(e, p, i):
    """live e p i, literally: exists c < p^(i-1), for all t < p exists k with e k % p^i = c + t * p^(i-1)
    (i - 1 is the truncated subtraction of N)"""
    q = p ** max(i - 1, 0)
    M = p ** i
    res = set(x % M for x in e)
    return any(all((c + t * q) in res for t in range(p)) for c in range(q))


def rank(e, p, i):
    return sum(1 for j in range(1, i + 1) if live(e, p, j))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def Dstar(e, n):
    """the divisors d > 1 of n (n != 0) with live e p (v_p d) for every prime p of d"""
    out = []
    for d in divisors(n):
        if d > 1 and all(live(e, p, v) for p, v in factorization(d).items()):
            out.append(d)
    return out


def flat(e, d):
    r = 1
    for p, v in factorization(d).items():
        r *= p ** rank(e, p, v)
    return r


def cmid(s):
    return comb(s, s // 2)
