"""Exact evaluator of my own for K_same / K_other of a decoration given as slots (residue b, multiplicity m) on Z_L.

Criterion used (proved in result.md, section 1): for d | L and f(x) = sum of the signs of the elements = x (mod d),
Q(zeta_d) = -v  iff  Delta_d * (f + v*delta_0) = 0 in Z[Z_d],  Delta_d = prod_{p | d} (1 - X^(d/p)).
All arithmetic is in integers; weights are products of binomials over 2^r.
"""
import sys, itertools
from fractions import Fraction
from math import comb
import numpy as np


def factor(n):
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


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [x * p ** i for x in ds for i in range(a + 1)]
    return sorted(ds)


def constraints(d, bs):
    """rows of the linear test at d: returns (val_row, list of constraint rows); v_d exists iff every constraint row
    vanishes on the vector of slot sums, and then v_d = -(val_row . sums)."""
    ps = list(factor(d).keys())
    n = len(bs)
    rows = {}
    u = {}
    for S in itertools.product((0, 1), repeat=len(ps)):
        sh = sum(d // p for p, e in zip(ps, S) if e) % d
        sg = -1 if sum(S) % 2 else 1
        u[sh] = u.get(sh, 0) + sg
        for i, b in enumerate(bs):
            x = (b + sh) % d
            if x not in rows:
                rows[x] = [0] * n
            rows[x][i] += sg
    assert u.get(0, 0) == 1
    r0 = rows.get(0, [0] * n)
    cons = set()
    for x in set(rows) | set(u):
        if x == 0:
            continue
        rx = rows.get(x, [0] * n)
        c = tuple(a - u.get(x, 0) * b for a, b in zip(rx, r0))
        if any(c):
            # normalise the sign
            for a in c:
                if a:
                    if a < 0:
                        c = tuple(-y for y in c)
                    break
            cons.add(c)
    return r0, sorted(cons)


def states(ms):
    """all vectors of slot sums and their integer weights (product of binomials)."""
    grids = [np.arange(-m, m + 1, 2, dtype=np.int16) for m in ms]
    wts = [np.array([comb(m, j) for j in range(m + 1)], dtype=np.int64) for m in ms]
    N = 1
    for m in ms:
        N *= m + 1
    T = np.empty((N, len(ms)), dtype=np.int16)
    W = np.ones(N, dtype=np.int64)
    rep = N
    for i, (g, w) in enumerate(zip(grids, wts)):
        rep //= len(g)
        T[:, i] = np.tile(np.repeat(g, rep), N // (rep * len(g)))
        W *= np.tile(np.repeat(w, rep), N // (rep * len(g)))
    return T, W


def analyse(L, slots, want_states=False):
    """slots: list of (b, m).  Returns (K_same, K_other, per) with per[d] = (same, other): expected number of values
    credited to d (a value is credited to the least divisor at which it is met)."""
    bs = [b % L for b, m in slots]
    ms = [m for b, m in slots]
    r = sum(ms)
    T, W = states(ms)
    N = T.shape[0]
    ds = divisors(L)
    SENT = np.int32(10 ** 6)
    vals = np.full((N, len(ds)), SENT, dtype=np.int32)
    for k, d in enumerate(ds):
        r0, cons = constraints(d, [b % d for b in bs])
        idx = np.arange(N)
        for c in cons:
            if idx.size == 0:
                break
            cv = np.array(c, dtype=np.int32)
            nz = np.nonzero(cv)[0]
            val = T[idx][:, nz].astype(np.int32) @ cv[nz]
            idx = idx[val == 0]
        if idx.size:
            vals[idx, k] = -(T[idx].astype(np.int32) @ np.array(r0, dtype=np.int32))
    per = {}
    ks = Fraction(0)
    ko = Fraction(0)
    den = 2 ** r
    newmask = np.zeros((N, len(ds)), dtype=bool)
    for k, d in enumerate(ds):
        ex = vals[:, k] != SENT
        new = ex.copy()
        for k2 in range(k):
            new &= vals[:, k2] != vals[:, k]
        newmask[:, k] = new
        same = new & (((vals[:, k] - r) % 2) == 0)
        oth = new & ~same
        a = Fraction(int(W[same].sum()), den)
        b = Fraction(int(W[oth].sum()), den)
        per[d] = (a, b)
        ks += a
        ko += b
    if want_states:
        return ks, ko, per, (T, W, vals, newmask, ds)
    return ks, ko, per


def crt(res):
    """res: dict modulus -> residue (pairwise coprime moduli); returns (L, x)."""
    L = 1
    x = 0
    for m, a in res.items():
        # solve x = a (mod m) keeping x mod L
        t = ((a - x) * pow(L, -1, m)) % m
        x = x + L * t
        L *= m
    return L, x % L


def show(name, L, slots):
    ks, ko, per = analyse(L, slots)
    print(f"{name}: Z_{L} r={sum(m for b, m in slots)} slots={len(slots)} D=" + ",".join(f"{b}^{m}" for b, m in sorted(slots)))
    print(f"   K_same = {ks} = {float(ks):.10f}   K_other = {ko}")
    print("   same: " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s))
    if ko:
        print("   other: " + "; ".join(f"{d}:{o}" for d, (s, o) in per.items() if o))
    sys.stdout.flush()
    return ks, ko, per


if __name__ == '__main__':
    # known values
    show('fours on Z_3', 3, [(1, 4), (2, 4)])
    show('{3,5,6,9,10,12} on Z_15', 15, [(3, 1), (5, 1), (6, 1), (9, 1), (10, 1), (12, 1)])
    show('chain depth 3 on Z_27', 27, [(1, 2), (2, 2), (3, 2), (6, 2), (9, 2), (18, 2)])
    show('Z_405 row', 405, [(b, 2) for b in (6, 18, 27, 164, 244, 246, 297, 333)])
    show('record Z_127575', 127575, [(b, 2) for b in (5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550)])
