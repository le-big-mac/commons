# mydirect.py -- the referee's own tables for Direct(p, j, m), written from the words of the text
# (Proposition A7, "The three functions"), by enumeration of partitions, not from salib.py.
# Whole numbers only: everything is 2^R (or 2^n) times a probability.
from math import comb
from functools import lru_cache


def bino(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def parts_one_parity(total, k, lo):
    """nondecreasing k-tuples of whole numbers >= lo, all of the parity of lo, with the given sum"""
    if k == 1:
        if total >= lo and (total - lo) % 2 == 0:
            yield (total,)
        return
    n = lo
    while n * k <= total:
        for rest in parts_one_parity(total - n, k - 1, n):
            yield (n,) + rest
        n += 2


@lru_cache(maxsize=None)
def full_cell(p, R):
    """A p-full cell of R elements.  Returns
    (sum over u != 0 of the largest product,  the largest of the sum over u != 0 with its list,
     sum over all u of the largest product,   the largest of the sum over all u with its list).
    A list with parts of two parities has every product 0, so only lists of one parity are run through."""
    lo = 2 if R % 2 == 0 else 1          # p is odd
    best_u = {}
    ex_x = (0, None)
    ex_a = (0, None)
    for ps in parts_one_parity(R, p, lo):
        tot_x = 0
        u0 = 1
        for n in ps:
            u0 *= bino(n, 0)
        if u0 > best_u.get(0, 0):
            best_u[0] = u0
        for u in range(1, ps[0] + 1):
            t = 1
            for n in ps:
                t *= bino(n, u)
            if t:
                tot_x += 2 * t
                if t > best_u.get(u, 0):
                    best_u[u] = t
        if tot_x > ex_x[0]:
            ex_x = (tot_x, ps)
        if tot_x + u0 > ex_a[0]:
            ex_a = (tot_x + u0, ps)
    sx = 2 * sum(v for u, v in best_u.items() if u != 0)
    sa = sx + best_u.get(0, 0)
    return sx, ex_x, sa, ex_a


def X(p, R, exact5=True):
    """the text's X_p(R): sum of maxima; for p = 5 the exact maximum of the whole sum"""
    if R < p:
        return 0
    sx, ex_x, sa, ex_a = full_cell(p, R)
    if p == 5 and exact5:
        return ex_x[0]
    return sx


def A(p, R):
    """the text's A_p(R) = max([R even] C(R, R/2), sum over all u of the largest product)"""
    nonfull = comb(R, R // 2) if (R % 2 == 0 and R >= 2) else 0
    full = full_cell(p, R)[2] if R >= p else 0
    return max(nonfull, full)


@lru_cache(maxsize=None)
def Pi(p, k, n):
    if k == 0:
        return 1 if n == 0 else 0
    best = 0
    for R in range(2, n - 2 * (k - 1) + 1, 2):
        y = A(p, R) * Pi(p, k - 1, n - R)
        if y > best:
            best = y
    return best


@lru_cache(maxsize=None)
def V(p, k, n):
    if n % 2 or n < 2 * k:
        return 0
    if k == 1:
        return X(p, n)
    best = 0
    for R in range(2, n - 2 * (k - 1) + 1, 2):
        y = X(p, R) * Pi(p, k - 1, n - R) + A(p, R) * V(p, k - 1, n - R)
        if y > best:
            best = y
    return best


@lru_cache(maxsize=None)
def PiO(p, k, n, s):
    """largest product of A_p over k cells with R_c >= 2 adding up to n, at least s of them odd"""
    if k == 0:
        return 1 if (n == 0 and s == 0) else 0
    best = 0
    for R in range(2, n - 2 * (k - 1) + 1):
        a = A(p, R)
        if not a:
            continue
        y = a * PiO(p, k - 1, n - R, max(0, s - (R % 2)))
        if y > best:
            best = y
    return best


def Dk(p, k, m):
    return max(V(p, k, m), PiO(p, k, m, 2))


def direct_int(p, j, m):
    """2^m * Direct(p, j, m), with the number of cells where it is taken"""
    G = 1 + (j - 1) * (p - 1)
    best = (0, None)
    for k in range(G, m // 2 + 1):
        v = Dk(p, k, m)
        if v > best[0]:
            best = (v, k)
    return best
