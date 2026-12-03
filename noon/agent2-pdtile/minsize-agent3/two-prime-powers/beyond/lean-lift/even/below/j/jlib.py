# Exact counter, written from the definitions (role J).  Integers only.
#   bad at d  <=>  Phi_d divides S_eps(X) = sum_b eps_b X^b  <=>  sum_b eps_b (X^b mod Phi_d) = 0 in Z[X]/Phi_d.
import numpy as np
from math import comb


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydiv_exact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]          # b is monic
        q[i] = c
        for j, bj in enumerate(b):
            a[i + j] -= c * bj
    assert all(x == 0 for x in a)
    return q


_cyc = {}


def cyclo(d):
    """integer coefficients of Phi_d, lowest degree first"""
    if d not in _cyc:
        num = [0] * (d + 1)
        num[0] = -1
        num[d] = 1
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        assert num[-1] == 1
        _cyc[d] = num
    return _cyc[d]


_pv = {}


def powvecs(d):
    """array (d, phi(d)): row b = X^b mod Phi_d"""
    if d not in _pv:
        phi = cyclo(d)
        k = len(phi) - 1
        rows = []
        v = [0] * k
        v[0] = 1
        for b in range(d):
            rows.append(v[:])
            top = v[-1]
            v = [0] + v[:-1]
            if top:
                for j in range(k):
                    v[j] -= top * phi[j]
        _pv[d] = np.array(rows, dtype=np.int64)
    return _pv[d]


_sg = {}


def signs(m):
    """array (2^m, m) of +1/-1: every signing"""
    if m not in _sg:
        s = np.arange(1 << m, dtype=np.int64)
        _sg[m] = np.stack([1 - 2 * ((s >> i) & 1) for i in range(m)], axis=1) if m else np.zeros((1, 0), dtype=np.int64)
    return _sg[m]


def bad_by_divisor(B, n):
    """dict d -> boolean array over all signings of B: bad at d (every divisor d of n)"""
    S = signs(len(B))
    out = {}
    for d in divisors(n):
        V = powvecs(d)[[b % d for b in B]]
        out[d] = ~np.any(S @ V, axis=1)
    return out


def prime_to_3_part(n):
    while n % 3 == 0:
        n //= 3
    return n


def decoration_values(D, L):
    """For every signing of the decoration D on Z_L: for every divisor d of L (1 first) whether the integer value
    v_d exists (Q(zeta_d) = -v_d) and what it is.  Returns (divs, exists[j], val[j])."""
    S = signs(len(D))
    divs = divisors(L)
    ex, va = [], []
    for d in divs:
        V = powvecs(d)[[b % d for b in D]] if len(D) else np.zeros((0, powvecs(d).shape[1]), dtype=np.int64)
        R = S @ V
        ex.append(~np.any(R[:, 1:], axis=1))
        va.append(-R[:, 0])
    return divs, ex, va


def new_values(divs, ex, va):
    """new[j] (j >= 1): v_d exists and differs from v_1 and from every v_e that exists for an earlier divisor e;
    so the values v_d with new[j] true are, for each signing, the DISTINCT elements of V other than v_1."""
    new = [None]
    for j in range(1, len(divs)):
        f = ex[j] & (va[j] != va[0])
        for i in range(1, j):
            f &= ~(ex[i] & (va[i] == va[j]))
        new.append(f)
    return new


def weight_table(h, r):
    """w[v + r] = number of signings of h signs with sum v, for |v| <= r"""
    w = np.zeros(2 * r + 1, dtype=np.int64)
    for v in range(-r, r + 1):
        if abs(v) <= h and (h + v) % 2 == 0:
            w[v + r] = comb(h, (h + v) // 2)
    return w


def M(h):
    return comb(h, h // 2)
