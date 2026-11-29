"""Exact counts over all signings for decorations on Z_(p^a).  No floating point except in floatcheck().
Conventions of the texts: Q(X) = sum eps_b X^b; v_1 = -sum of signs; v_(p^i) exists iff Q(zeta_i) is an integer, = -v.
The fast test is the criterion (F1) of the third text (class sums); defcheck() uses the reduction of Q modulo
Phi_(p^i) in the basis 1, zeta, ..., zeta^(phi-1) instead, floatcheck() complex numbers."""
import numpy as np
from fractions import Fraction
from math import comb
import cmath

def signs(r):
    N = 1 << r
    idx = np.arange(N, dtype=np.int64)[:, None]
    bits = (idx >> np.arange(r, dtype=np.int64)[None, :]) & 1
    return (1 - 2 * bits).astype(np.int16)

def class_sums(S, D, m):
    """S: signs (N, r); D: residues; returns (N, m) sums of signs by residue modulo m."""
    r = len(D)
    M = np.zeros((r, m), dtype=np.int16)
    for k, b in enumerate(D):
        M[k, b % m] = 1
    return S @ M

def flat_levels(S, T, p, a, lo=1):
    """bool array (N, a+1): column i (lo <= i <= a) true iff multiset T is flat at level i (Q_T(zeta_i) = 0)."""
    N = S.shape[0]
    out = np.zeros((N, a + 1), dtype=bool)
    for i in range(lo, a + 1):
        cs = class_sums(S, T, p ** i).reshape(N, p, p ** (i - 1))   # x = t*p^(i-1) + c
        out[:, i] = (cs == cs[:, :1, :]).all(axis=(1, 2))
    return out

def values(D, p, a):
    """returns v1 (N,), ex (N, a+1) bool, val (N, a+1): value at p^i where it exists (columns 1..a)."""
    r = len(D)
    S = signs(r)
    N = S.shape[0]
    v1 = -S.sum(axis=1).astype(np.int64)
    ex = np.zeros((N, a + 1), dtype=bool)
    val = np.zeros((N, a + 1), dtype=np.int64)
    for i in range(1, a + 1):
        cs = class_sums(S, D, p ** i).reshape(N, p, p ** (i - 1)).astype(np.int64)
        ok = (cs[:, :, 1:] == cs[:, :1, 1:]).all(axis=(1, 2)) if p ** (i - 1) > 1 else np.ones(N, dtype=bool)
        ok &= (cs[:, 1:, 0] == cs[:, 1:2, 0]).all(axis=1)
        ex[:, i] = ok
        val[:, i] = cs[:, 1, 0] - cs[:, 0, 0]
    return v1, ex, val

def K_of(D, p, a):
    """(K_same, K_other) as Fractions, straight from the values: distinct values over the divisors p^i."""
    r = len(D)
    if r == 0:
        return Fraction(1), Fraction(0)
    v1, ex, val = values(D, p, a)
    N = v1.shape[0]
    same = np.ones(N, dtype=np.int64)       # v_1 always exists and has the parity of r
    other = np.zeros(N, dtype=np.int64)
    for i in range(1, a + 1):
        new = ex[:, i] & (val[:, i] != v1)
        for j in range(1, i):
            new &= ~(ex[:, j] & (val[:, j] == val[:, i]))
        par = ((val[:, i] - r) % 2 == 0)
        same += (new & par)
        other += (new & ~par)
    return Fraction(int(same.sum()), N), Fraction(int(other.sum()), N)

def P(n, w):
    if (n + w) % 2 or abs(w) > n:
        return Fraction(0)
    return Fraction(comb(n, (n + w) // 2), 2 ** n)

def kappa(p):
    return Fraction(2, 4 ** (p - 1)) / (1 - Fraction(1, 2 ** (p - 1)))

def xi(n, p):
    """the bound of Lemma X."""
    if n % 2:
        return Fraction(0) if n < p else Fraction(1, 2 ** (p - 1))
    return Fraction(0) if n < 2 * p else Fraction(1, 4 ** (p - 1))

def X_z(B, p, b):
    """(X, z, h1): P(flat at some level 1..b and sigma != 0), P(flat at some level and sigma = 0), by all signings."""
    n = len(B)
    if n == 0:
        return Fraction(0), Fraction(1)
    S = signs(n)
    N = S.shape[0]
    fl = flat_levels(S, B, p, b).any(axis=1)
    sg = S.sum(axis=1)
    return Fraction(int((fl & (sg != 0)).sum()), N), Fraction(int((fl & (sg == 0)).sum()), N)

def layer(D, p, a):
    """first layer of D on Z_(p^a), a >= 1: returns dict with n_t, P(A_e), P(A_o), P(Z), P(Y_e), P(Y_o), P(N), P(M), W, D'."""
    W = [b for b in D if b % p]
    Dp = [b // p for b in D if b % p == 0]
    nt = [sum(1 for b in W if b % p == t) for t in range(1, p)]
    out = dict(W=W, Dp=Dp, nt=nt)
    z = Fraction(0)
    if not W:
        out.update(Ae=z, Ao=z, Z=Fraction(1) if a >= 2 else z, Ye=z, Yo=z, N=Fraction(1) if a >= 2 else z, M=z)
        return out
    S = signs(len(W))
    N = S.shape[0]
    cs = class_sums(S, W, p)[:, 1:].astype(np.int64)        # s_1..s_(p-1)
    eq = (cs == cs[:, :1]).all(axis=1)
    s1 = cs[:, 0]
    Ae = eq & (s1 % 2 == 0) & (s1 != 0)
    Ao = eq & (s1 % 2 != 0)
    J = flat_levels(S, W, p, a, lo=2)[:, 2:].any(axis=1) if a >= 2 else np.zeros(N, dtype=bool)
    sg = S.sum(axis=1).astype(np.int64)
    assert (sg[J] % p == 0).all()
    g = sg // p
    allzero = (cs == 0).all(axis=1)
    f = lambda m: Fraction(int(m.sum()), N)
    out.update(Ae=f(Ae), Ao=f(Ao), Z=f(J & (g == 0)), Ye=f(J & (g != 0) & (g % 2 == 0)), Yo=f(J & (g % 2 != 0)),
               N=f(J & allzero), M=f(J & ~allzero))
    return out

def defcheck(D, p, a):
    """K_same, K_other by reduction modulo Phi_(p^i) in the power basis (pure Python integers); small r only."""
    from itertools import product
    r = len(D)
    tot_s = tot_o = 0
    for eps in product((1, -1), repeat=r):
        vals = {-sum(eps)}
        for i in range(1, a + 1):
            m = p ** i; q = p ** (i - 1)
            co = [0] * m
            for e, b in zip(eps, D):
                co[b % m] += e
            # zeta^(c+(p-1)q) = -sum_{t<p-1} zeta^(c+tq)
            for c in range(q):
                top = co[c + (p - 1) * q]
                for t in range(p - 1):
                    co[c + t * q] -= top
                co[c + (p - 1) * q] = 0
            if all(x == 0 for x in co[1:]):
                vals.add(-co[0])
        tot_s += sum(1 for v in vals if (v - r) % 2 == 0)
        tot_o += sum(1 for v in vals if (v - r) % 2)
    return Fraction(tot_s, 2 ** r), Fraction(tot_o, 2 ** r)

def floatcheck(D, p, a):
    from itertools import product
    r = len(D)
    L = p ** a
    tot_s = tot_o = 0
    for eps in product((1, -1), repeat=r):
        vals = {-sum(eps)}
        for i in range(1, a + 1):
            zeta = cmath.exp(2j * cmath.pi / p ** i)
            q = sum(e * zeta ** (b % p ** i) for e, b in zip(eps, D))
            if abs(q.imag) < 1e-9 and abs(q.real - round(q.real)) < 1e-9:
                vals.add(-round(q.real))
        tot_s += sum(1 for v in vals if (v - r) % 2 == 0)
        tot_o += sum(1 for v in vals if (v - r) % 2)
    return Fraction(tot_s, 2 ** r), Fraction(tot_o, 2 ** r)

if __name__ == "__main__":
    # known values: chains of pairs (third text, Proposition C)
    for p, k in ((3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1)):
        D = [t * p ** (j - 1) for j in range(1, k + 1) for t in range(1, p) for _ in range(2)]
        if len(D) > 20:
            continue
        Ks, Ko = K_of(D, p, k)
        want = 1 + kappa(p) * (1 - Fraction(1, 2 ** ((p - 1) * k)))
        print("chain p=%d depth %d: K_same=%s K_other=%s formula %s %s" % (p, k, Ks, Ko, want, "OK" if Ks == want else "DIFF"))
    import random
    rng = random.Random(1)
    bad = 0; cnt = 0
    for p, a in ((5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (3, 3)):
        for _ in range(60):
            r = rng.randint(1, 9)
            D = [rng.randrange(p ** a) if rng.random() < .6 else rng.choice([1, 2, p, p + 1, 2 * p, p * p % p ** a]) for _ in range(r)]
            x = K_of(D, p, a); y = defcheck(D, p, a); zf = floatcheck(D, p, a)
            cnt += 1
            if not (x == y == zf):
                bad += 1; print("DIFF", p, a, D, x, y, zf)
    print("three programs (class sums / power basis / floating point) on %d random decorations: %d differences" % (cnt, bad))
    print("K_other of {1,2,3,4} on Z_5:", K_of([1, 2, 3, 4], 5, 1), " of {1..6} on Z_7:", K_of([1, 2, 3, 4, 5, 6], 7, 1))
    print("{1,6,11,16,21} with 5*{1,2,3,4} on Z_25:", K_of([1, 6, 11, 16, 21, 5, 10, 15, 20], 5, 2))
