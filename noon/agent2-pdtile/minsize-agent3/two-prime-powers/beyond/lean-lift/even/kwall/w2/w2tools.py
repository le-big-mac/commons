"""Exact tools of role W2, written here from the definitions (nothing imported from other folders).
A decoration is a list of residues modulo L (L odd).  For all 2^r signings, Q_eps(zeta_d) is the remainder of
sum eps_b X^(b mod d) modulo the cyclotomic polynomial Phi_d, in integers; v_d exists iff the remainder is a
constant, and then v_d = -constant."""
import numpy as np
from fractions import Fraction as Fr

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def primes_of(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out
def mobius(n):
    mu = 1
    for p in primes_of(n):
        if (n // p) % p == 0: return 0
        mu = -mu
    return mu
def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] += x * y
    return out
def polydiv_exact(num, den):
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]; q[i] = c
        for j, dj in enumerate(den): num[i + j] -= c * dj
    assert not any(num)
    return q
_phi = {}
def cyclotomic(n):
    """Phi_n = prod over e | n of (X^e - 1)^mu(n/e)"""
    if n not in _phi:
        num = [1]; den = [1]
        for e in divisors(n):
            mu = mobius(n // e); f = [-1] + [0] * (e - 1) + [1]
            if mu == 1: num = polymul(num, f)
            elif mu == -1: den = polymul(den, f)
        _phi[n] = polydiv_exact(num, den)
    return _phi[n]
_red = {}
def redmat(d):
    """row x: the coefficients of X^x mod Phi_d (x = 0..d-1)"""
    if d not in _red:
        ph = cyclotomic(d); f = len(ph) - 1
        assert ph[-1] == 1
        M = np.zeros((d, max(f, 1)), dtype=np.int32)
        if d == 1:
            M[0, 0] = 1
        else:
            cur = [0] * f; cur[0] = 1
            for x in range(d):
                M[x] = cur
                top = cur[-1]; cur = [0] + cur[:-1]
                if top:
                    for j in range(f): cur[j] -= top * ph[j]
        _red[d] = M
    return _red[d]
_sg = {}
def signs(r):
    if r not in _sg:
        idx = np.arange(1 << r, dtype=np.int64)[:, None]
        _sg[r] = (1 - 2 * ((idx >> np.arange(r)) & 1)).astype(np.int32)
    return _sg[r]
def classsums(S, elems, cols, mod, flip=None):
    """S: signings; elems residues, cols their sign columns; returns (2^r x mod) the signed sums by class mod `mod`"""
    C = np.zeros((S.shape[0], mod), dtype=np.int32)
    for b, c in zip(elems, cols):
        if flip is not None and c in flip: C[:, b % mod] -= S[:, c]
        else: C[:, b % mod] += S[:, c]
    return C
def value(S, elems, cols, d, flip=None):
    """(exists, v) arrays over all signings, at the primitive d-th roots"""
    C = classsums(S, elems, cols, d, flip)
    if d == 1: return np.ones(S.shape[0], dtype=bool), -C[:, 0]
    R = C @ redmat(d)
    ex = ~np.any(R[:, 1:] != 0, axis=1) if R.shape[1] > 1 else np.ones(S.shape[0], dtype=bool)
    return ex, -R[:, 0]
def new_at(S, elems, cols, d, flip=None):
    """(new, v): v_d exists and differs from v_(d/p) for every prime p | d"""
    ex, v = value(S, elems, cols, d, flip)
    new = ex.copy()
    for p in primes_of(d):
        e2, v2 = value(S, elems, cols, d // p, flip)
        new &= ~(e2 & (v2 == v))
    return new, v
def crt3(t, y, m):
    """the residue modulo 3m that is t mod 3 and y mod m (3 does not divide m)"""
    for b in range(3 * m):
        if b % 3 == t % 3 and b % m == y % m: return b
if __name__ == "__main__":
    # known values: two triples on Z_9 flat at 9 with probability 5/32, with a nonzero sum 1/32 (e1's `extras.out`)
    T = [1, 4, 7, 1, 4, 7]; S = signs(6)
    C = classsums(S, T, list(range(6)), 9); R = C @ redmat(9); fl = ~np.any(R != 0, axis=1); sg = S.sum(axis=1)
    print("two triples on Z_9: flat", Fr(int(fl.sum()), 64), " flat with nonzero sum", Fr(int((fl & (sg != 0)).sum()), 64))
    # K_same of the fours on Z_3 = 1 + 17/128
    D = [1] * 4 + [2] * 4; S = signs(8); cnt = np.zeros(S.shape[0], dtype=np.int64)
    e1, v1 = value(S, D, list(range(8)), 1); e3, v3 = value(S, D, list(range(8)), 3)
    cnt = ((v1 % 2) == 0).astype(int) + (e3 & ((v3 % 2) == 0) & (v3 != v1)).astype(int)
    print("fours on Z_3: K_same =", Fr(int(cnt.sum()), 256), "(1 + 17/128 =", Fr(145, 128), ")")
    print("Phi_15 =", cyclotomic(15), " Phi_21 degree", len(cyclotomic(21)) - 1, " Phi_105 degree", len(cyclotomic(105)) - 1, " max |coeff| Phi_105:", max(abs(c) for c in cyclotomic(105)))
