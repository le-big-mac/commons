"""Referee copy B: an engine written from the definitions (not from the author's eng.py).

A decoration D is a multiset of residues modulo L (L odd).  A signing gives Q(X) = sum of eps_b X^b.
v_d exists iff Q(zeta_d) = -v for an integer v, i.e. iff Phi_d(X) divides Q(X) + v, i.e. iff the remainder of
Q(X) modulo Phi_d(X) (exact integers, Phi_d monic) is the constant -v.

Two ways of going through the signings, both exact:
  * all signings one by one (rows of +-1), in blocks:   mode 'signs';
  * by the sums at the distinct residues: a residue held m times has the sum s in {-m, -m+2, ..., m} in
    binom(m, (m+s)/2) signings; the polynomial depends on the signing only through these sums, so the count of
    signings with a property is the sum of the products of binomials over the vectors of sums:   mode 'sums'.
For every signing: the set of values V = {v_d : d | L, v_d exists}; K_same = mean number of v in V with
v = r (mod 2); N_d = {v_d exists, v_d = r mod 2, and for every prime p | d: v_(d/p) does not exist or differs}
("new at d" of the first text, with the parity); C_d = {v_d exists, = r mod 2, differs from every existing
v_d' for the proper divisors d' of d} (the text's M_d)."""
import itertools, math
from fractions import Fraction as Fr
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out


def polydiv_exact(num, den):
    """num, den integer coefficient lists (lowest degree first), den monic; returns quotient, asserts remainder 0"""
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den): num[i + j] -= c * dj
    assert not any(num), "inexact division"
    return q


_cyc = {}
def cyclo(n):
    """Phi_n by (X^n - 1) / product of Phi_d, d | n, d < n"""
    if n in _cyc: return _cyc[n]
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: num = polydiv_exact(num, cyclo(d))
    _cyc[n] = num
    return num


_red = {}
def redmat(d):
    """integer matrix R (phi(d) x d): column j holds the coefficients of X^j modulo Phi_d"""
    if d in _red: return _red[d]
    phi = cyclo(d); deg = len(phi) - 1
    R = np.zeros((deg, d), dtype=np.int64)
    cur = [0] * deg
    if deg == 0:
        _red[d] = R; return R
    cur[0] = 1
    for j in range(d):
        R[:, j] = cur
        # multiply by X and reduce
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for i in range(deg): cur[i] -= top * phi[i]
    _red[d] = R
    return R


def state_blocks(D, L, mode, block=1 << 16):
    """yields (S, w, cols): S an integer matrix (states x columns), column c belonging to the residue cols[c];
    w the number of signings of each state (python-int safe: int64, total 2^r <= 2^40 assumed)"""
    if mode == 'signs':
        cols = [b % L for b in D]; r = len(cols); n = 1 << r
        for start in range(0, n, block):
            idx = np.arange(start, min(n, start + block), dtype=np.int64)
            S = np.empty((len(idx), r), dtype=np.int64)
            for c in range(r): S[:, c] = 1 - 2 * ((idx >> c) & 1)
            yield S, np.ones(len(idx), dtype=np.int64), cols
    else:
        mult = {}
        for b in D: mult[b % L] = mult.get(b % L, 0) + 1
        cols = sorted(mult)
        vals = [np.array(range(-mult[b], mult[b] + 1, 2), dtype=np.int64) for b in cols]
        wts = [np.array([math.comb(mult[b], (mult[b] + s) // 2) for s in range(-mult[b], mult[b] + 1, 2)], dtype=np.int64) for b in cols]
        sizes = [len(v) for v in vals]; n = 1
        for s in sizes: n *= s
        for start in range(0, n, block):
            idx = np.arange(start, min(n, start + block), dtype=np.int64)
            S = np.empty((len(idx), len(cols)), dtype=np.int64); w = np.ones(len(idx), dtype=np.int64)
            rem = idx.copy()
            for c in range(len(cols)):
                k = rem % sizes[c]; rem //= sizes[c]
                S[:, c] = vals[c][k]; w *= wts[c][k]
            yield S, w, cols


def analyse(D, L, mode='sums'):
    """returns dict: r, K_same, K_other, N[d], C[d], E[d] (share of v_d existing), Epar[d] (existing with parity of r)"""
    r = len(D); divs = divisors(L); total = 1 << r
    cnt_same = 0; cnt_other = 0
    N = {d: 0 for d in divs}; C = {d: 0 for d in divs}; E = {d: 0 for d in divs}; Ep = {d: 0 for d in divs}
    for S, w, cols in state_blocks(D, L, mode):
        ex = {}; val = {}
        for d in divs:
            A = np.zeros((d, len(cols)), dtype=np.int64)
            for c, b in enumerate(cols): A[b % d, c] = 1
            M = redmat(d) @ A                       # phi(d) x columns
            rem = S @ M.T                           # states x phi(d): the remainder of Q modulo Phi_d
            ex[d] = ~np.any(rem[:, 1:] != 0, axis=1)
            val[d] = -rem[:, 0]
        same_par = {d: ((val[d] - r) % 2 == 0) for d in divs}
        nsame = np.zeros(len(w), dtype=np.int64); nother = np.zeros(len(w), dtype=np.int64)
        for i, d in enumerate(divs):
            first = ex[d].copy()
            for d2 in divs[:i]:
                first &= ~(ex[d2] & (val[d2] == val[d]))       # a value met at two divisors counts once
            nsame += (first & same_par[d]); nother += (first & ~same_par[d])
            crd = ex[d] & same_par[d]
            for d2 in divs:
                if d2 < d and d % d2 == 0: crd &= ~(ex[d2] & (val[d2] == val[d]))
            C[d] += int((w * crd).sum())
            new = ex[d] & same_par[d]
            for p in primes_of(d): new &= ~(ex[d // p] & (val[d // p] == val[d]))
            N[d] += int((w * new).sum())
            E[d] += int((w * ex[d]).sum()); Ep[d] += int((w * (ex[d] & same_par[d])).sum())
        cnt_same += int((w * nsame).sum()); cnt_other += int((w * nother).sum())
    f = lambda x: Fr(x, total)
    return dict(r=r, K_same=f(cnt_same), K_other=f(cnt_other), N={d: f(N[d]) for d in divs if d > 1},
                C={d: f(C[d]) for d in divs if d > 1}, E={d: f(E[d]) for d in divs}, Epar={d: f(Ep[d]) for d in divs})


def float_check(D, L, trials=200, seed=5):
    """the divisibility criterion against floating point: Q(zeta) for every primitive d-th root, random signings"""
    rng = np.random.default_rng(seed); r = len(D); bad = 0; pos = 0
    for _ in range(trials):
        eps = rng.choice([-1, 1], size=r)
        for d in divisors(L):
            c = np.zeros(d, dtype=np.int64)
            for e, b in zip(eps, D): c[b % d] += e
            rem = redmat(d) @ c
            ex = not np.any(rem[1:] != 0)
            roots = [np.exp(2j * np.pi * t / d) for t in range(1, d + 1) if math.gcd(t, d) == 1]
            vals = [sum(e * z ** b for e, b in zip(eps, D)) for z in roots]
            v0 = vals[0]
            ex_f = abs(v0.imag) < 1e-9 and abs(v0.real - round(v0.real)) < 1e-9 and all(abs(x - v0) < 1e-9 for x in vals)
            if ex != ex_f or (ex and round(-v0.real) != -rem[0]): bad += 1
            pos += ex
    return bad, pos


# ---- the property NS(p, a) of the text, from its words in section 1 ----
def NS(D, L, p, a):
    """blocks of p^a: classes modulo p^(a-1) occupied by B = D + {0}; subclasses: the p classes modulo p^a.
    (1) every block other than the zero block: the p subclasses hold numbers of elements of D of one parity;
    (2) the p-1 subclasses of the zero block other than the class of 0 hold numbers = F_o (mod 2),
        F_o the number of blocks other than the zero block with an odd number of elements."""
    pa = p ** a; pb = p ** (a - 1)
    assert L % pa == 0
    cnt = {}
    for b in D: cnt[b % pa] = cnt.get(b % pa, 0) + 1
    blocks = set(b % pb for b in D) | {0}
    Fo = 0
    for c in blocks:
        if c == 0: continue
        sub = [cnt.get(c + pb * t, 0) for t in range(p)]
        if len(set(x % 2 for x in sub)) > 1: return False
        Fo += sum(sub) % 2
    return all(cnt.get(pb * t, 0) % 2 == Fo % 2 for t in range(1, p))
