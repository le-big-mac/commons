"""Exact values of a decoration, written from the definitions (no code of the brief is used).

A decoration is a list D of residues modulo an odd L.  For every signing eps and every divisor d of L the program
decides in integers whether Q_eps(zeta_d) is an integer (reduction of X^x modulo Phi_d; the remainder must be a
constant) and, if so, the value v_d = -Q_eps(zeta_d).

values(L, D) -> (ds, ok, val): ds the divisors in increasing order, ok[i] a boolean array over the 2^r signings,
val[i] the integer v_d where ok.  Signings are listed as itertools.product((1,-1), repeat=r): the first element of D
is the slowest index.
K(L, D) -> (K_same, K_other, new) with new[d] = (same, other): the share of signings at which v_d exists and is
different from v_d'' for every smaller divisor d'' of L at which a value exists.
"""
import itertools
from fractions import Fraction
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(a, b):
    """a / b for integer polynomials (lists, low degree first), b monic, remainder must be 0."""
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, bj in enumerate(b): a[i + j] -= c * bj
    assert not any(a), "inexact division"
    return q

_cyc = {}
def cyclo(n):
    if n not in _cyc:
        p = [-1] + [0] * (n - 1) + [1]
        for d in divisors(n):
            if d < n: p = polydiv_exact(p, cyclo(d))
        _cyc[n] = p
    return _cyc[n]

_red = {}
def redmat(L, d):
    """k x L integer matrix: column x holds X^x modulo Phi_d (low degree first), k = deg Phi_d."""
    if (L, d) not in _red:
        phi = cyclo(d); k = len(phi) - 1
        M = np.zeros((k, L), dtype=np.int64)
        r = [1] + [0] * (k - 1)
        for x in range(L):
            M[:, x] = r
            top = r[-1]; r = [0] + r[:-1]
            if top:
                for j in range(k): r[j] -= top * phi[j]
        _red[(L, d)] = M
    return _red[(L, d)]

_E = {}
def signs(r):
    if r not in _E:
        if r == 0: _E[r] = np.zeros((0, 1), dtype=np.int64)
        else: _E[r] = np.array(list(itertools.product((1, -1), repeat=r)), dtype=np.int64).T
    return _E[r]

def values(L, D, E=None):
    D = [x % L for x in D]; r = len(D)
    if E is None: E = signs(r)
    ds = divisors(L); ok = []; val = []
    for d in ds:
        W = redmat(L, d)[:, D] @ E if r else np.zeros((redmat(L, d).shape[0], 1), dtype=np.int64)
        o = ~np.any(W[1:] != 0, axis=0) if W.shape[0] > 1 else np.ones(W.shape[1], dtype=bool)
        ok.append(o); val.append(-W[0])
    return ds, ok, val

def newmasks(ds, ok, val):
    """new[i]: v_d exists and differs from every value at a smaller divisor."""
    new = []
    for i in range(len(ds)):
        nw = ok[i].copy()
        for j in range(i): nw &= ~(ok[j] & (val[j] == val[i]))
        new.append(nw)
    return new

def K(L, D):
    r = len(D); ds, ok, val = values(L, D); n2 = ok[0].shape[0]
    new = newmasks(ds, ok, val); out = {}; ks = Fraction(0); ko = Fraction(0)
    for i, d in enumerate(ds):
        par = (val[i] - r) % 2 == 0
        s = Fraction(int((new[i] & par).sum()), n2); o = Fraction(int((new[i] & ~par).sum()), n2)
        ks += s; ko += o; out[d] = (s, o)
    return ks, ko, out

def vsets(L, D):
    """list over the signings of the frozenset V_eps(D)."""
    ds, ok, val = values(L, D); n2 = ok[0].shape[0]
    res = []
    for s in range(n2):
        res.append(frozenset(int(val[i][s]) for i in range(len(ds)) if ok[i][s]))
    return res

if __name__ == '__main__':
    import sys
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        L = int(a[i]); D = [int(x) for x in a[i + 1].split(',')] if a[i + 1] != '-' else []
        ks, ko, new = K(L, D)
        print(f"Z_{L} D={D} r={len(D)}: K_same = {ks} = {float(ks):.8f}  K_other = {ko} = {float(ko):.8f}  new: "
              + "; ".join(f"d={d}: {s}, {o}" for d, (s, o) in new.items() if s or o))
