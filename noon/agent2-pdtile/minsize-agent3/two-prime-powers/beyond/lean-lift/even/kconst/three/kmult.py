"""K_same and K_other of a decoration given with multiplicities; exact (integers), written from the definitions.

A decoration on Z_L: list of (residue, multiplicity).  A residue with multiplicity k has a signed sum t in
{-k, -k+2, ..., k} with weight C(k, (k+t)/2); the states are the tuples of sums.  For a divisor d > 1 of L the number
Q(zeta_d) = sum_j t_j zeta_d^(b_j) is first computed in floating point for every state (a filter: no state with an
integer value can be lost, the error is of the order 1e-12 against a threshold 1e-6), and every state that passes is
then checked exactly: sum_j t_j zeta_d^(b_j) is written in the tensor basis of Z[zeta_d] (rows_tensor; integers), and the
state counts only if every coordinate but that of 1 vanishes; -(that coordinate) is the value v_d.  (red(d), the plain
reduction modulo Phi_d, is kept for the selftest.)  v_1 = -sum t_j.
K_same = E #{distinct values congruent to r mod 2}, K_other likewise; a new value is credited to the smallest
divisor at which it is met.  The weights are integers, the result is an exact fraction with denominator 2^r.

usage: kmult.py L b1^k1,b2^k2,...   (b alone means multiplicity 1; repeated residues are merged)
"""
import sys, math
from fractions import Fraction
from math import comb
import numpy as np


def cyclotomic(d):
    """Phi_d as a list of integer coefficients, lowest first (by exact division of X^d - 1)."""
    def polydiv(a, b):
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            c = a[i + len(b) - 1] // b[-1]
            q[i] = c
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
        assert all(x == 0 for x in a)
        return q
    p = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            p = polydiv(p, cyclotomic(e))
    return p


_red = {}


def red(d):
    """integer matrix R (d x phi): row x = coefficients of X^x mod Phi_d."""
    if d in _red:
        return _red[d]
    phi = cyclotomic(d)
    k = len(phi) - 1
    R = np.zeros((d, k), dtype=np.int64)
    cur = [0] * k
    cur[0] = 1
    if k == 0:
        raise ValueError
    for x in range(d):
        R[x] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(k):
                cur[j] -= top * phi[j]
    _red[d] = R
    return R


def factor_pp(d):
    out = []
    q = 3
    while d > 1:
        if d % q == 0:
            e = 0
            while d % q == 0:
                d //= q; e += 1
            out.append((q, e))
        q += 2
    return out


def rows_tensor(d, residues):
    """rows of X^b in the basis {prod_p X_p^(x_p) : 0 <= x_p < phi(p^e)} of Z[zeta_d] = tensor of the Z[zeta_(p^e)]
    (X_p = zeta_d^(c_p), c_p = 1 mod p^e and 0 mod d/p^e); X_p^x for x >= phi(p^e) is reduced by
    X^((p-1)p^(e-1) + y) = -sum_(t < p-1) X^(t p^(e-1) + y).  Coordinate 0 belongs to the element 1."""
    rows = []
    for b in residues:
        v = np.ones(1, dtype=np.int64)
        for (q, e) in factor_pp(d):
            pe = q ** e; phi = (q - 1) * q ** (e - 1); x = b % pe
            w = np.zeros(phi, dtype=np.int64)
            if x < phi:
                w[x] = 1
            else:
                y = x - phi
                for t in range(q - 1):
                    w[y + t * q ** (e - 1)] = -1
            v = np.kron(v, w)
        rows.append(v)
    return np.array(rows, dtype=np.int64)


def selftest():
    """the tensor rows against the plain reduction modulo Phi_d, on random integer combinations"""
    import random
    rng = random.Random(5)
    n = 0
    for d in (3, 5, 9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 225, 315):
        R = red(d)
        for _ in range(400):
            k = rng.randint(1, 8)
            res = [rng.randrange(d) for _ in range(k)]
            if rng.random() < 0.5:                        # make an integer on purpose: cosets of a prime with equal weights
                q = rng.choice([q for q, e in factor_pp(d)])
                x = rng.randrange(d); c = rng.randint(-2, 2)
                res = [(x + t * d // q) % d for t in range(q)] + [0]
                t = np.array([c] * q + [rng.randint(-3, 3)], dtype=np.int64)
            else:
                t = np.array([rng.randint(-3, 3) for _ in res], dtype=np.int64)
            a = t @ R[res]
            b = t @ rows_tensor(d, res)
            ia = not np.any(a[1:] != 0); ib = not np.any(b[1:] != 0)
            assert ia == ib and (not ia or a[0] == b[0]), (d, res, t)
            n += 1
    print(f"selftest: {n} combinations, the two reductions agree (integer or not, and the value)")


def divisors(L):
    return [d for d in range(1, L + 1) if L % d == 0]


def merge(D):
    m = {}
    for b, k in D:
        m[b] = m.get(b, 0) + k
    return sorted((b, k) for b, k in m.items() if k > 0)


def analyse(L, D, chunk=1 << 19, want_div=True):
    """returns (K_same, K_other, {d: (same, other)}) as Fractions."""
    D = merge([(b % L, k) for b, k in D])
    res = [b for b, k in D]
    mult = [k for b, k in D]
    r = sum(mult)
    assert r <= 60
    nres = len(D)
    radix = [k + 1 for k in mult]
    nstates = 1
    for x in radix:
        nstates *= x
    ds = [d for d in divisors(L) if d > 1]
    zs = {d: np.exp(2j * np.pi * np.array(res) / d) for d in ds}
    Rm = {d: rows_tensor(d, res) for d in ds}
    wtab = [np.array([comb(k, i) for i in range(k + 1)], dtype=np.int64) for k in mult]
    same = {d: 0 for d in [1] + ds}
    other = {d: 0 for d in [1] + ds}
    BIG = 10 ** 6
    for start in range(0, nstates, chunk):
        idx = np.arange(start, min(nstates, start + chunk), dtype=np.int64)
        n = len(idx)
        T = np.empty((n, nres), dtype=np.int64)
        W = np.ones(n, dtype=np.int64)
        rem = idx.copy()
        for j in range(nres):
            dig = rem % radix[j]
            rem //= radix[j]
            T[:, j] = 2 * dig - mult[j]
            W *= wtab[j][dig]
        v1 = -T.sum(axis=1)
        same[1] += int(W.sum())
        vals = [v1]
        Tf = T.astype(np.float64)
        for d in ds:
            q = Tf @ zs[d]
            cand = (np.abs(q.imag) < 1e-6) & (np.abs(q.real - np.round(q.real)) < 1e-6)
            v = np.full(n, BIG, dtype=np.int64)
            ci = np.nonzero(cand)[0]
            if len(ci):
                redv = T[ci] @ Rm[d]
                ok = ~np.any(redv[:, 1:] != 0, axis=1) if redv.shape[1] > 1 else np.ones(len(ci), dtype=bool)
                v[ci[ok]] = -redv[ok, 0]
            new = v != BIG
            for u in vals:
                new &= (u != v)
            par = ((v - r) % 2 == 0)
            same[d] += int(W[new & par].sum())
            other[d] += int(W[new & ~par].sum())
            vals.append(v)
    den = 2 ** r
    ks = Fraction(sum(same.values()), den)
    ko = Fraction(sum(other.values()), den)
    per = {d: (Fraction(same[d], den), Fraction(other[d], den)) for d in [1] + ds if same[d] or other[d]}
    return ks, ko, per


def parse(s):
    D = []
    for tok in s.split(','):
        if '^' in tok:
            b, k = tok.split('^')
            D.append((int(b), int(k)))
        else:
            D.append((int(tok), 1))
    return D


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--selftest':
        selftest(); a = []
    for i in range(0, len(a), 2):
        L = int(a[i])
        D = parse(a[i + 1])
        ks, ko, per = analyse(L, D)
        r = sum(k for b, k in D)
        print(f"Z_{L} D={merge(D)} r={r}: K_same = {ks} = {float(ks):.8f}  K_other = {ko} = {float(ko):.8f}")
        print("   " + "; ".join(f"d={d}: same {s}, other {o}" for d, (s, o) in per.items()))
