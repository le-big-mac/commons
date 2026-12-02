"""R10104, library.  The exact criterion and the routines signs, bad_at, bad_table, split, pairs are those of R1084's
library (round22/r1084/r1084lib.py), copied and read line by line; the criterion in its author's words:
a signing eps of B is bad at d iff Phi_d divides c(x) = sum_b eps_b x^(b mod d), and that holds iff
c(x) * prod over the primes p | d of (x^(d/p) - 1) = 0 modulo x^d - 1
(every Phi_d' with d' | d, d' < d divides some x^(d/p) - 1, and Phi_d is prime to each of them).
Signings are numbers 0 .. 2^m - 1; bit i set means sign -1 on element i.  Integers only."""
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** e for d in ds for e in range(k + 1)]
    return sorted(ds)


def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k


_SG = {}


def signs(m):
    """array (2^m, m) of the signs"""
    if m not in _SG:
        ar = np.arange(1 << m, dtype=np.int64)
        _SG[m] = (1 - 2 * ((ar[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int16)
    return _SG[m]


def sums(m):
    return signs(m).sum(axis=1)


def bad_at(B, d, sg=None):
    """boolean array over the 2^m signings: bad at d (dense; for small d)"""
    m = len(B)
    if sg is None: sg = signs(m)
    C = np.zeros((1 << m, d), dtype=np.int16)
    for i, b in enumerate(B):
        C[:, b % d] += sg[:, i]
    for p in factor(d):
        C = np.roll(C, d // p, axis=1) - C
    return ~C.any(axis=1)


def bad_table(B, n, ds=None):
    sg = signs(len(B))
    return {d: bad_at(B, d, sg) for d in (ds or divisors(n))}


def split(B, n):
    """(split level j, classes as lists of indices, largest first) of the multiset B of Z_n; (None, [all]) if B lies in
    one class modulo the full power of 3 in n"""
    k = v3(n)
    for j in range(1, k + 1):
        cls = {}
        for i, b in enumerate(B): cls.setdefault(b % 3 ** j, []).append(i)
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]


def pairs(X, Y, n, tx=None, ty=None):
    """the boolean matrix (signings of X) x (signings of Y) of the set Pi(X, Y): sum(eta) + sum(kappa) != 0 and for some
    d = 3^v e (3 not dividing e, v >= 1) both are bad at d and not both are bad at e"""
    ds = divisors(n)
    tx = tx or bad_table(X, n, ds); ty = ty or bad_table(Y, n, ds)
    acc = np.zeros((1 << len(X), 1 << len(Y)), dtype=bool)
    for d in ds:
        v = v3(d)
        if v == 0: continue
        e = d // 3 ** v
        acc |= np.outer(tx[d], ty[d]) & ~np.outer(tx[e], ty[e])
    acc &= (sums(len(X))[:, None] + sums(len(Y))[None, :]) != 0
    return acc


def crt(res, mods):
    """the number below the product of the pairwise coprime mods with the given residues"""
    x, M = 0, 1
    for r, m in zip(res, mods):
        while x % m != r % m: x += M
        M *= m
    return x


def lmatrix(B, d):
    """my own sparse form of the same criterion: the integer matrix M (len(B) x number of positions) with
    (signs @ M) = the coefficients of c(x) * prod_p (x^(d/p) - 1) modulo x^d - 1 at the positions that can be met
    (b + a sum of some of the d/p, modulo d); a signing eps is bad at d iff eps @ M = 0.  The map is linear in the signs."""
    ps = list(factor(d))
    terms = []                                   # (position, element, coefficient)
    for i, b in enumerate(B):
        cur = [(b % d, 1)]
        for p in ps:
            cur = [((pos + d // p) % d, c) for pos, c in cur] + [(pos, -c) for pos, c in cur]
        terms += [(pos, i, c) for pos, c in cur]
    poss = sorted(set(t[0] for t in terms)); col = {p: k for k, p in enumerate(poss)}
    M = np.zeros((len(B), len(poss)), dtype=np.int64)
    for pos, i, c in terms: M[i, col[pos]] += c
    return M


def bad_at_sparse(B, d, sg=None):
    if sg is None: sg = signs(len(B))
    return ~(sg.astype(np.int64) @ lmatrix(B, d)).any(axis=1)


def bad_table_sparse(B, n, ds=None):
    sg = signs(len(B)).astype(np.int64)
    return {d: ~(sg @ lmatrix(B, d)).any(axis=1) for d in (ds or divisors(n))}
