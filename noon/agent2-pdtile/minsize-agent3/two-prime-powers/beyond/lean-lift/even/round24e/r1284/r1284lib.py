"""R1284, library: R1084's library (round22/r1084/r1084lib.py), copied unchanged below this line of the head.
R1084, library.  Exact badness by a criterion of my own (integers only), different from the one of exactn.py:
a signing eps of B is bad at d iff Phi_d divides c(x) = sum_b eps_b x^(b mod d), and that holds iff
c(x) * prod over the primes p | d of (x^(d/p) - 1) = 0 modulo x^d - 1
(every Phi_d' with d' | d, d' < d divides some x^(d/p) - 1, and Phi_d is prime to each of them).
Signings are numbers 0 .. 2^m - 1; bit i set means sign -1 on element i."""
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


def signs(m):
    """array (2^m, m) of the signs"""
    ar = np.arange(1 << m, dtype=np.int64)
    return (1 - 2 * ((ar[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int16)


def sums(m):
    return signs(m).sum(axis=1)


def bad_at(B, d, sg=None):
    """boolean array over the 2^m signings: bad at d"""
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
