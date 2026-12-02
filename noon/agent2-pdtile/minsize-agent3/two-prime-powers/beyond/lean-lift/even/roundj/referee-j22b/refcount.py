# Referee's exact counter of bad signings (role referee j22b).  Written from the definition, integers only,
# not from the author's code.
#
# Definition: B a multiset of m elements of Z_n, n odd; a signing eps is bad at d (d | n) if
#   sum_b eps_b z^b = 0 for a primitive d-th root of unity z; bad if bad at some d | n (d = 1: the signs add up to 0).
#
# Criterion: the minimal polynomial of a primitive d-th root over Q is the cyclotomic polynomial Phi_d, so
#   sum_b eps_b z^b = 0   <=>   Phi_d(x) divides sum_b eps_b x^(b mod d) in Q[x]
#                         <=>   sum_b eps_b * (x^(b mod d) mod Phi_d) = 0, an identity of integer vectors of length phi(d)
# (Phi_d is monic with integer coefficients, so the remainders are integer vectors).
# Phi_d is formed as prod_{e | d} (1 - x^e)^(mu(d/e)) for d > 1 (power series, cut at degree phi(d)), Phi_1 = x - 1.
# The remainders x^r mod Phi_d are formed by multiplying by x, step by step, r = 0, 1, ..., d - 1.
# The m remainder vectors are the columns of an integer matrix M (phi(d) rows); a signing is bad at d iff M eps = 0.
# M eps = 0 iff R eps = 0 for a set R of rows of M that spans the row space of M over Q (exact integer elimination).
# Then EVERY signing is tested: eps = (eps1, eps2), R1 eps1 + R2 eps2 == 0 in every row, compared directly
# (no table, no hashing).  Index of a signing: i1 + (i2 << h), sign -1 at place t iff bit t is set.
import sys
from math import gcd
import numpy as np


def prime_factors(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def all_divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def euler_phi(d):
    r = d
    for p in prime_factors(d):
        r = r // p * (p - 1)
    return r


def cyclotomic(d):
    """coefficients of Phi_d, lowest first, as int64 array of length phi(d)+1"""
    if d == 1:
        return np.array([-1, 1], dtype=np.int64)
    N = euler_phi(d) + 1
    ps = prime_factors(d)
    p = np.zeros(N, dtype=np.int64)
    p[0] = 1
    # squarefree s | rad(d), e = d/s, exponent mu(s)
    subs = [(1, 1)]
    for q in ps:
        subs = subs + [(s * q, -mu) for (s, mu) in subs]
    # multiply first, then divide
    for s, mu in subs:
        e = d // s
        if mu == 1 and e < N:
            # multiply by (1 - x^e)
            q2 = p.copy()
            q2[e:] -= p[:-e]
            p = q2
    for s, mu in subs:
        e = d // s
        if mu == -1 and e < N:
            # divide by (1 - x^e): p[i] += p[i-e], going up
            for start in range(e, N, e):
                stop = min(start + e, N)
                p[start:stop] += p[start - e:start - e + (stop - start)]
    assert p[-1] == 1 and p[0] == 1, (d, p[0], p[-1])
    assert (p == p[::-1]).all(), d      # Phi_d is palindromic for d > 1
    return p


def remainders(d, residues):
    """dict r -> integer vector of x^r mod Phi_d, for the residues asked"""
    Phi = cyclotomic(d)
    ph = len(Phi) - 1
    low = Phi[:ph].copy()          # x^ph = -low  (mod Phi_d)
    want = set(residues)
    top = max(want)
    cur = np.zeros(ph, dtype=np.int64)
    out = {}
    if ph == 0:
        raise ValueError
    cur[0] = 1
    if 0 in want:
        out[0] = cur.copy()
    for r in range(1, top + 1):
        t = int(cur[ph - 1])
        nxt = np.empty(ph, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt[0] = 0
        if t:
            nxt -= t * low
        cur = nxt
        if r in want:
            out[r] = cur.copy()
    return out


def row_basis(M):
    """rows of the integer matrix M (list of python-int rows) that span its row space: exact elimination"""
    basis = []      # (pivot column, reduced row)
    chosen = []
    for row in M:
        v = [int(x) for x in row]
        for pc, b in basis:
            if v[pc] != 0:
                a, c = b[pc], v[pc]
                v = [a * x - c * y for x, y in zip(v, b)]
        g = 0
        for x in v:
            g = gcd(g, abs(x))
        if g == 0:
            continue
        v = [x // g for x in v]
        pc = next(i for i, x in enumerate(v) if x != 0)
        basis.append((pc, v))
        chosen.append([int(x) for x in row])
    return chosen


def sign_table(k):
    idx = np.arange(1 << k, dtype=np.int64)[:, None]
    bits = (idx >> np.arange(k, dtype=np.int64)[None, :]) & 1
    return 1 - 2 * bits


def bad_at(B, d, h=None):
    """boolean array over all 2^m signings: bad at d"""
    m = len(B)
    if h is None:
        h = m // 2
    res = [b % d for b in B]
    if d == 1:
        cols = {0: np.array([1], dtype=np.int64)}
    else:
        cols = remainders(d, res)
    M = np.stack([cols[r] for r in res], axis=1)          # phi(d) x m
    U = np.unique(M, axis=0)
    R = row_basis(U.tolist())
    out = np.zeros(1 << m, dtype=bool)
    if not R:
        out[:] = True
        return out
    R = np.array(R, dtype=np.int64)                       # k x m
    V1 = sign_table(h) @ R[:, :h].T                       # 2^h x k
    V2 = sign_table(m - h) @ R[:, h:].T                   # 2^(m-h) x k
    step = 64
    n1 = 1 << h
    for j0 in range(0, 1 << (m - h), step):
        blk = V2[j0:j0 + step]
        z = ((V1[None, :, :] + blk[:, None, :]) == 0).all(axis=2)     # len(blk) x 2^h
        out[j0 * n1:(j0 + len(blk)) * n1] = z.reshape(-1)
    return out


def sign_sums(m, h=None):
    if h is None:
        h = m // 2
    s1 = sign_table(h).sum(axis=1)
    s2 = sign_table(m - h).sum(axis=1)
    return (s1[None, :] + s2[:, None]).reshape(-1)


def first_split(B, n):
    """the sizes of the classes modulo 3^j for the least j (3^j | n) at which B meets more than one class;
    (m) if there is none"""
    j = 1
    while n % (3 ** j) == 0:
        q = 3 ** j
        sizes = {}
        for b in B:
            sizes[b % q] = sizes.get(b % q, 0) + 1
        if len(sizes) > 1:
            return tuple(sorted(sizes.values(), reverse=True)), j
        j += 1
    return (len(B),), None


def count(B, n, keep=False):
    m = len(B)
    assert n % 2 == 1
    B = [b % n for b in B]
    s = sign_sums(m)
    zero = (s == 0)
    tot = np.zeros(1 << m, dtype=bool)
    per = {}
    arrs = {}
    for d in all_divisors(n):
        bd = bad_at(B, d)
        per[d] = int(bd.sum())
        if d == 1:
            assert (bd == zero).all()
        tot |= bd
        if keep:
            arrs[d] = np.packbits(bd)
    out = dict(bad=int(tot.sum()), sum0=int(zero.sum()), sum0_bad=int((tot & zero).sum()),
               outside=int((tot & ~zero).sum()), per=per, ndiv=len(per))
    if keep:
        out["arrs"] = arrs
        out["tot"] = tot
    return out
