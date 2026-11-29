# Copy B of the referee.  Values of a decoration from the definition, all signings, exact integers.
# v_d exists iff the remainder of sum eps_b X^(b mod d) modulo the cyclotomic polynomial Phi_d is a constant c; then v_d = -c.
import numpy as np
from fractions import Fraction
from math import gcd

def divisors(L):
    return [d for d in range(1, L + 1) if L % d == 0]

def polydiv_exact(num, den):
    # integer polynomials, lowest degree first; den monic; exact division
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert all(x == 0 for x in num), "not exact"
    return q

_phi = {}
def cyclo(d):
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclo(e))
    _phi[d] = num
    return num

_rem = {}
def remtable(d):
    # rows j = 0..d-1: coefficients of X^j modulo Phi_d (length phi(d))
    if d in _rem: return _rem[d]
    ph = cyclo(d); n = len(ph) - 1
    T = np.zeros((d, n), dtype=np.int64)
    cur = [0] * n; cur[0] = 1
    if n == 1 and d == 1:
        # Phi_1 = X - 1: X^j = 1
        T[:, 0] = 1
        _rem[d] = T; return T
    for j in range(d):
        T[j] = cur
        top = cur[n - 1]
        nxt = [0] + cur[:n - 1]
        if top:
            for i in range(n):
                nxt[i] -= top * ph[i]
        cur = nxt
    _rem[d] = T
    return T

def all_values(D, L, chunk=1 << 15):
    """D: list of residues modulo L.  Returns divs, EX (2^r x ndiv bool), VV (2^r x ndiv int16).
    Signing index: bit k of the index is 1 iff the sign of D[k] is +1."""
    r = len(D); divs = divisors(L)
    N = 1 << r
    EX = np.zeros((N, len(divs)), dtype=bool); VV = np.zeros((N, len(divs)), dtype=np.int16)
    mats = [remtable(d)[[b % d for b in D]].astype(np.float64) for d in divs]   # r x phi(d); entries small integers: exact in float64
    ar = np.arange(r)
    for s in range(0, N, chunk):
        idx = np.arange(s, min(N, s + chunk))
        S = (((idx[:, None] >> ar) & 1) * 2 - 1).astype(np.float64)
        for k, M in enumerate(mats):
            R = S @ M
            if M.shape[1] > 1:
                EX[idx, k] = ~np.any(R[:, 1:] != 0, axis=1)
            else:
                EX[idx, k] = True
            VV[idx, k] = (-R[:, 0]).astype(np.int16)
    return divs, EX, VV

BIG = 30000
def counts(EX, VV, r):
    """per signing: number of distinct values of the parity of r, and of the other parity"""
    A = np.where(EX, VV, BIG).astype(np.int32); A.sort(axis=1)
    new = np.ones(A.shape, dtype=bool); new[:, 1:] = A[:, 1:] != A[:, :-1]
    valid = A != BIG
    same = ((A - r) % 2) == 0
    return (new & valid & same).sum(1), (new & valid & ~same).sum(1)

def K(D, L):
    divs, EX, VV = all_values(D, L)
    ns, no = counts(EX, VV, len(D))
    N = 1 << len(D)
    return Fraction(int(ns.sum()), N), Fraction(int(no.sum()), N)

def kappa(p):
    return Fraction(2, 2 ** (p - 1) * (2 ** (p - 1) - 1))

if __name__ == "__main__":
    # self-checks from the definition by floating point roots of unity on small cases
    import cmath, random, itertools
    random.seed(5)
    bad = 0; n = 0
    for L in (5, 7, 15, 25, 35, 45, 21, 49, 105):
        for _ in range(12):
            r = random.randint(1, 8)
            D = [random.randrange(L) for _ in range(r)]
            divs, EX, VV = all_values(D, L)
            for idx in range(1 << r):
                eps = [1 if (idx >> k) & 1 else -1 for k in range(r)]
                for k, d in enumerate(divs):
                    z = cmath.exp(2j * cmath.pi / d)
                    q = sum(e * z ** (b % d) for e, b in zip(eps, D))
                    ex = abs(q.imag) < 1e-9 and abs(q.real - round(q.real)) < 1e-9
                    n += 1
                    if ex != bool(EX[idx, k]) or (ex and round(-q.real) != int(VV[idx, k])):
                        bad += 1
    print("self-check against floating point: triples (decoration, signing, divisor) compared:", n, "differences:", bad)
    # chains of pairs: K_same = 1 + kappa_p(1 - 2^(-(p-1)k))
    for p, k in ((3, 1), (3, 2), (5, 1), (7, 1), (5, 2)):
        D = [t * p ** (j - 1) for j in range(1, k + 1) for t in range(1, p) for _ in range(2)]
        ks, ko = K(D, p ** k)
        want = 1 + kappa(p) * (1 - Fraction(1, 2 ** ((p - 1) * k)))
        print("chain", p, k, ks, ko, "formula", want, ks == want)
