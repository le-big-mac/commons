"""Own tools for decorations (written from the definitions of the brief; nothing imported from other folders).
A decoration D is a list of residues modulo an odd L.  For each divisor d of L and each signing, Q(zeta_d) is
computed as the remainder of sum eps_b X^b modulo Phi_d (integer vector of length phi(d)); it is an integer iff the
coefficients of X^1.. vanish, and then -v_d is the constant coefficient."""
import itertools
from fractions import Fraction as Fr
from functools import lru_cache
import numpy as np

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def prime_factors(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
def rad(n):
    r = 1
    for p in prime_factors(n): r *= p
    return r
def polydivmod(a, b):
    a = a[:]; q = [0] * max(1, len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1] // b[-1]          # b monic
        q[i] = c
        for j, bj in enumerate(b): a[i + j] -= c * bj
    return q, a[:len(b) - 1]
@lru_cache(None)
def cyclo(n):
    """coefficients (low to high) of Phi_n"""
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            a, rem = polydivmod(a, list(cyclo(d)))
            assert not any(rem)
            while a[-1] == 0: a.pop()
    return tuple(a)
@lru_cache(None)
def redmat(L, d):
    """phi(d) x L integer matrix: column b = X^b mod Phi_d"""
    phi = list(cyclo(d)); k = len(phi) - 1
    M = np.zeros((k, L), dtype=np.int64)
    for b in range(L):
        a = [0] * (b % d) + [1]
        if len(a) > k: _, a = polydivmod(a, phi)
        a = a + [0] * (k - len(a))
        M[:, b] = a[:k]
    return M
@lru_cache(None)
def signs(r):
    return np.array(list(itertools.product((1, -1), repeat=r)), dtype=np.int64).T      # r x 2^r
NOV = 10**6
def values(L, D):
    """dict d -> array over the 2^r signings of v_d (NOV where Q(zeta_d) is not an integer)"""
    r = len(D); E = signs(r); out = {}
    for d in divisors(L):
        V = redmat(L, d)[:, D] @ E
        ok = ~np.any(V[1:] != 0, axis=0) if V.shape[0] > 1 else np.ones(E.shape[1], dtype=bool)
        v = np.full(E.shape[1], NOV, dtype=np.int64); v[ok] = -V[0][ok]
        out[d] = v
    return out
def K(L, D):
    """(K_same, K_other, {d: (same, other)}) with a new value credited to the smallest divisor where it is met"""
    r = len(D); val = values(L, D); n2 = 2**r
    ds = divisors(L); same = Fr(0); other = Fr(0); per = {}
    for i, d in enumerate(ds):
        v = val[d]; new = v != NOV
        for e in ds[:i]: new &= val[e] != v
        par = (v - r) % 2 == 0
        s = Fr(int((new & par).sum()), n2); o = Fr(int((new & ~par).sum()), n2)
        same += s; other += o; per[d] = (s, o)
    return same, other, per
def cells(L, D, d):
    """number of cells of d for D with one 0 added: classes modulo d/rad(d)"""
    d0 = d // rad(d)
    return len({b % d0 for b in D} | {0})
def new_share(L, D, d, val=None):
    """(share of signings with v_d existing and different from v_(d/p) for every prime p of d,
        share of those among them with v_d = r mod 2)"""
    if val is None: val = values(L, D)
    r = len(D); v = val[d]; new = v != NOV
    for p in prime_factors(d): new &= val[d // p] != v
    par = (v - r) % 2 == 0
    return Fr(int(new.sum()), 2**r), Fr(int((new & par).sum()), 2**r)
def weight(L, D, d):
    """the bound of the composite lemma: 2^-(k-1) * prod_p 2^-(p-2)"""
    k = cells(L, D, d); e = (k - 1) + sum(p - 2 for p in prime_factors(d))
    return Fr(1, 2**e)
if __name__ == '__main__':
    # the brief's examples
    for L, D in [(3, [1,1,1,1,2,2,2,2]), (15, [3,5,6,9,10,12]), (105, [15,30,45,60,75,90,21,42,63,84,35,70]),
                 (15, [1,1,2,2,4,4,8,8]), (9, [1,4,7,3,6]), (9, [1,4,7,2,5,8]), (9, [1,1,2,2,3,3,3,3,6,6,6,6])]:
        s, o, per = K(L, D)
        print(L, D, "K_same", s, "K_other", o, {d: (str(a), str(b)) for d, (a, b) in per.items() if a or b})
