# Referee 1: definitions read from sec-slices.tex and sec-one.tex, exact integer arithmetic only.
# Elements are the indices 0..m-1 (the paper's 1..m); a family is a tuple e of non-negative integers.
from math import comb
from functools import lru_cache
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(None)
def factor(n):
    out = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            v = 0
            while x % p == 0:
                x //= p
                v += 1
            out.append((p, v))
        p += 1
    if x > 1:
        out.append((x, 1))
    return tuple(out)


def pdivmod_monic(num, den):
    """long division of integer polynomials (coefficient lists, low degree first) by a monic den"""
    num = list(num)
    dd = len(den) - 1
    assert den[-1] == 1
    q = [0] * max(len(num) - dd, 1)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            q[i - dd] = c
            for j in range(dd + 1):
                num[i - dd + j] -= c * den[j]
    return q, num[:dd]


@lru_cache(None)
def cyclo(d):
    """Phi_d as a tuple of integers, low degree first: X^d - 1 divided by all Phi_e, e | d, e < d"""
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num, r = pdivmod_monic(num, cyclo(e))
            assert not any(r)
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    assert num[-1] == 1
    return tuple(num)


_xrem = {}


def xrem(d, e):
    """X^e modulo Phi_d (tuple of deg Phi_d integers), by e successive multiplications by X: no use of X^d = 1"""
    tab = _xrem.setdefault(d, [])
    phi = cyclo(d)
    deg = len(phi) - 1
    if not tab:
        r = [0] * deg
        if deg == 1:
            # Phi_1 = X - 1 or Phi_2 = X + 1: the remainder of the constant 1 is 1
            r[0] = 1
        else:
            r[0] = 1
        tab.append(tuple(r))
    while len(tab) <= e:
        prev = tab[-1]
        top = prev[-1]
        new = [0] + list(prev[:-1])
        if top:
            new = [new[i] - top * phi[i] for i in range(deg)]
        tab.append(tuple(new))
    return tab[e]


@lru_cache(None)
def signs(m):
    """all 2^m signings as rows of +1 / -1"""
    E = np.ones((1 << m, m), dtype=np.int64)
    for k in range(m):
        E[:, k] = 1 - 2 * ((np.arange(1 << m) >> k) & 1)
    return E


def badmask(e, d):
    """boolean vector over the signings: Phi_d divides S_eps in Z[X] (the remainder of the division by the monic
    Phi_d is the sum of eps_k times the remainder of X^(e_k), and it must be the zero polynomial)"""
    m = len(e)
    E = signs(m)
    deg = len(cyclo(d)) - 1
    R = np.array([xrem(d, ek) for ek in e], dtype=np.int64).reshape(m, deg)
    V = E @ R
    return ~V.any(axis=1)


def occupied(e, p, j):
    """the occupied classes modulo p^j: dict residue -> list of elements"""
    M = p ** j
    out = {}
    for k, ek in enumerate(e):
        out.setdefault(ek % M, []).append(k)
    return out


def is_live(e, p, i):
    """level i >= 1 of p is live: some class modulo p^(i-1) has all its p subclasses modulo p^i occupied"""
    assert i >= 1
    L = p ** (i - 1)
    M = p ** i
    occ = set(ek % M for ek in e)
    for r in range(L):
        if all(((r + t * L) % M) in occ for t in range(p)):
            return True
    return False


def rank(e, p, i):
    return sum(1 for j in range(1, i + 1) if is_live(e, p, j))


def Dstar(e, n):
    return [d for d in divisors(n) if d > 1 and all(is_live(e, p, v) for p, v in factor(d))]


def flat(e, d):
    f = 1
    for p, v in factor(d):
        f *= p ** rank(e, p, v)
    return f


def mu(t):
    if t == 1:
        return 0
    return max((p - 1) * v for p, v in factor(t))


def is_pivot(e, p, i, J):
    """(P1) the elements of J lie in pairwise different classes modulo p^i;
    (P2) every class modulo p^(i-1) has a subclass modulo p^i that contains no element of J"""
    M = p ** i
    L = p ** (i - 1)
    res = [e[k] % M for k in J]
    if len(set(res)) != len(res):
        return False
    rs = set(res)
    for r in range(L):
        if all(((r + t * L) % M) in rs for t in range(p)):
            return False
    return True


def half(s):
    return comb(s, s // 2)
