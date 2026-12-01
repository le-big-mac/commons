# Referee's own library: bad signings from the definition, exact integer arithmetic.
# A signing eps of a multiset B on Z_n is bad at d (d | n) iff sum_b eps_b x^(b mod d) = 0 modulo Phi_d(x),
# i.e. the sum vanishes at the primitive d-th roots of unity.
import numpy as np
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def _polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def _polydiv_exact(a, b):
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        if c:
            for j, y in enumerate(b):
                a[i + j] -= c * y
    assert all(x == 0 for x in a), "division not exact"
    return q


@lru_cache(maxsize=None)
def cyclotomic(d):
    """Phi_d as a list of integer coefficients (low degree first): (x^d - 1) / prod_{e | d, e < d} Phi_e."""
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = _polydiv_exact(num, cyclotomic(e))
    return tuple(num)


@lru_cache(maxsize=None)
def powers_mod_phi(d):
    """matrix R (d x phi(d)), row r = coefficients of x^r mod Phi_d (integers)."""
    phi = cyclotomic(d)
    deg = len(phi) - 1
    low = -np.array(phi[:-1], dtype=np.int64)       # x^deg = -sum_{i<deg} phi_i x^i   (Phi_d monic)
    R = np.zeros((d, deg), dtype=np.int64)
    cur = np.zeros(deg, dtype=np.int64)
    cur[0] = 1
    for r in range(d):
        R[r] = cur
        top = cur[-1]
        nxt = np.empty_like(cur)
        nxt[1:] = cur[:-1]
        nxt[0] = 0
        if top:
            nxt += top * low
        cur = nxt
    # x^d = 1 mod Phi_d: a check of the reduction
    chk = np.zeros(deg, dtype=np.int64)
    chk[0] = 1
    assert (cur == chk).all()
    return R


@lru_cache(maxsize=None)
def signs(m):
    idx = np.arange(1 << m)
    S = np.empty((1 << m, m), dtype=np.int64)
    for i in range(m):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    return S


def bad_masks(elems, n, divs=None):
    """dict d -> boolean array over the 2^m signings (index bit i set <=> sign -1 on element i): bad at d."""
    m = len(elems)
    S = signs(m)
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        R = powers_mod_phi(d)
        rows = R[[e % d for e in elems]]
        V = S @ rows
        out[d] = ~V.any(axis=1)
    return out


def three_split(elems, n):
    """(j, sizes) : the first level j >= 1 with 3^j | n at which the multiset meets more than one class
    modulo 3^j, and the sorted sizes; (None, (m,)) if there is none."""
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for e in elems:
            cl.setdefault(e % 3 ** j, []).append(e)
        if len(cl) > 1:
            return j, tuple(sorted((len(c) for c in cl.values()), reverse=True)), list(cl.values())
    return None, (len(elems),), [list(elems)]
