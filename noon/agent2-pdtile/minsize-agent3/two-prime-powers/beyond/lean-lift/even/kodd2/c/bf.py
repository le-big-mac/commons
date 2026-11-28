"""Values of a decoration from the definition, all signings (first sign +; the other half by the symmetry eps -> -eps,
which maps V to -V and keeps the number of values of each parity).  Written from the definitions; nothing imported
from other folders.  Q_eps(zeta_d) is the remainder of the signed mask modulo the cyclotomic polynomial Phi_d
(small integers, carried exactly in float64: every entry is an integer of absolute value far below 2^53)."""
import numpy as np
from fractions import Fraction as Fr
from functools import lru_cache
BIG = 10**9
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def prime_factors(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out
def rad(n):
    x = 1
    for p in prime_factors(n): x *= p
    return x
@lru_cache(None)
def cyclo(n):
    """integer coefficients of Phi_n, lowest degree first: (x^n - 1) divided by the Phi_d, d | n, d < n"""
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d == n: continue
        den = cyclo(d); q = [0] * (len(num) - len(den) + 1); num = num[:]
        for i in range(len(q) - 1, -1, -1):
            c = num[i + len(den) - 1]          # den is monic
            q[i] = c
            for j, a in enumerate(den): num[i + j] -= c * a
        assert not any(num); num = q
    return tuple(num)
@lru_cache(None)
def table(L):
    """list of (d, R) with R[b] = coefficients of x^b mod Phi_d, b = 0..L-1"""
    out = []
    for d in divisors(L):
        ph = cyclo(d); m = len(ph) - 1
        R = np.zeros((L, m)); v = [0] * m; v[0] = 1
        for b in range(d):
            R[b] = v
            top = v[-1]; v = [0] + v[:-1]
            if top:
                for j in range(m): v[j] -= top * ph[j]
        for b in range(d, L): R[b] = R[b % d]
        out.append((d, R))
    return out
@lru_cache(None)
def signs(r):
    """2^(r-1) x r matrix of signs, first column +1"""
    N = 1 << (r - 1); k = np.arange(N)
    S = np.ones((N, r))
    for j in range(1, r): S[:, j] = 1 - 2 * ((k >> (j - 1)) & 1)
    return S
def values(L, D, S=None):
    """dict d -> integer array over the signings (rows of S): v_d, or BIG where there is none"""
    D = [b % L for b in D]
    if S is None: S = signs(len(D))
    out = {}
    for d, R in table(L):
        Q = S @ R[D]
        v = -np.rint(Q[:, 0]).astype(np.int64)
        if Q.shape[1] > 1:
            ex = ~np.any(Q[:, 1:] != 0, axis=1)
            v = np.where(ex, v, BIG)
        out[d] = v
    return out
def canon(A):
    """rows = divisors, columns = signings: sort each column, turn repeats into BIG, sort again"""
    A = np.sort(A, axis=0)
    dup = np.zeros(A.shape, bool); dup[1:] = A[1:] == A[:-1]
    A = np.where(dup, BIG, A)
    return np.sort(A, axis=0)
def counts(vals, r):
    """(K_same, K_other) as Fractions from the dict of values"""
    A = canon(np.array(list(vals.values())))
    ok = A != BIG
    same = int((ok & ((A - r) % 2 == 0)).sum()); oth = int((ok & ((A - r) % 2 != 0)).sum())
    N = A.shape[1]
    return Fr(same, N), Fr(oth, N)
def K(L, D):
    return counts(values(L, D), len(D))
def shape(L, D):
    D = [b % L for b in D]
    while L % 3 == 0 and all(b % 3 == 0 for b in D):
        D = [b // 3 for b in D]; L //= 3
    if L % 3: return "N"
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    a, b = sorted((n1, n2))
    if a == 1 and b == 1: return "S11"
    if a == 1 and b % 2 == 1: return "S1n"
    if a % 2 == 1 and b % 2 == 1: return "OO"
    if a == 0 and b % 2 == 1: return "M0"
    if (a % 2) != (b % 2): return "M2"
    if a == 0: return "E0"
    return "EE"
def family(ps):
    L = 1
    for p in ps: L *= p
    return L, [(L // p) * t for p in ps for t in range(1, p)]
if __name__ == "__main__":
    print("{1,2} on Z_3:", K(3, [1, 2]))
    print("fours on Z_3 {1,1,2,2}:", K(3, [1, 1, 2, 2]))
    print("{3,5,6,9,10,12} on Z_15:", K(15, [3, 5, 6, 9, 10, 12]))
    print("{1,2,3,7,9,11} on Z_15:", K(15, [1, 2, 3, 7, 9, 11]))
    L, D = family([3, 5, 7]); print("family 3,5,7 on Z_105:", K(L, D), shape(L, D))
    print("referee A's strict example on Z_105:", K(105, [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72]))
    print("referee A's (OO) example on Z_315:", K(315, [95, 283, 250, 195, 209, 55, 116, 237]))
