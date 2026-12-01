"""Referee's exact counter, written from the definition.
A signing eps of a multiset B in Z_n is bad at d (d | n) iff  sum_b eps_b zeta^b = 0  for a primitive d-th root zeta.
Exact test used: with g(x) = sum_b eps_b x^(b mod d) in Z[x]/(x^d - 1) and h(x) = prod_{p | d} (1 - x^(d/p)),
g(zeta_d) = 0  iff  h*g = 0 in Z[x]/(x^d - 1)   (h vanishes at every d-th root of unity that is not primitive and at no
primitive one; x^d - 1 has no repeated root).  h*g is linear in eps: each coefficient is an integer row (entries -1, 0, 1)
dotted with eps.  Rows are reduced to a maximal independent set by elimination modulo P = 2^61 - 1, which is exact here:
a minor of a matrix with entries in {-1,0,1} and at most 22 columns is at most 22^11 < P in absolute value.
Signing index i: bit j set  <=>  eps_j = +1.
"""
import numpy as np

P61 = (1 << 61) - 1


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(d):
    ps, q, x = [], 2, d
    while q * q <= x:
        if x % q == 0:
            ps.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        ps.append(x)
    return ps


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def rows_at(B, d):
    """independent integer rows r (tuples of length m) with: eps bad at d  <=>  r . eps = 0 for all r"""
    m = len(B)
    ps = primes_of(d)
    coef = {}
    for j, b in enumerate(B):
        terms = [(b % d, 1)]
        for p in ps:
            terms = terms + [((pos + d // p) % d, -s) for pos, s in terms]
        for pos, s in terms:
            row = coef.get(pos)
            if row is None:
                row = [0] * m
                coef[pos] = row
            row[j] += s
    cand = set()
    for row in coef.values():
        if any(row):
            t = tuple(row)
            k = next(x for x in t if x)
            if k < 0:
                t = tuple(-x for x in t)
            cand.add(t)
    cand = sorted(cand, key=lambda t: (-sum(1 for x in t if x), t))
    # elimination modulo P61 (exact for these matrices)
    basis = []   # (pivot column, reduced row mod P)
    chosen = []
    for t in cand:
        r = [x % P61 for x in t]
        for pc, br in basis:
            if r[pc]:
                f = r[pc]
                r = [(x - f * y) % P61 for x, y in zip(r, br)]
        pc = next((c for c, x in enumerate(r) if x), None)
        if pc is None:
            continue
        inv = pow(r[pc], P61 - 2, P61)
        r = [(x * inv) % P61 for x in r]
        basis.append((pc, r))
        chosen.append(t)
        if len(chosen) == m:
            break
    return chosen


def half_sums(c):
    arr = np.zeros(1, dtype=np.int8)
    for x in c:
        arr = np.concatenate([arr - np.int8(x), arr + np.int8(x)])
    return arr


def bad_at(B, d):
    """sorted index array of the signings of B bad at d"""
    m = len(B)
    lo_n = m // 2
    rows = rows_at(B, d)
    idx = None
    for t in rows:
        lo = half_sums(t[:lo_n])
        hi = half_sums(t[lo_n:])
        if idx is None:
            s = (hi[:, None] + lo[None, :]).ravel()
            idx = np.flatnonzero(s == 0)
        else:
            s = hi[idx >> lo_n] + lo[idx & ((1 << lo_n) - 1)]
            idx = idx[s == 0]
        if idx.size == 0:
            break
    if idx is None:      # no condition at all (cannot happen: d = 1 gives the row of ones)
        idx = np.arange(1 << m)
    return idx


def class_sum(m, members):
    """int8 array over all signings: the sum of the signs on the elements whose positions are in members"""
    c = [1 if j in members else 0 for j in range(m)]
    lo_n = m // 2
    lo = half_sums(c[:lo_n])
    hi = half_sums(c[lo_n:])
    return (hi[:, None] + lo[None, :]).ravel()


def nprime(B, n, divs=None):
    """N'(B): signings outside sum 0 that are bad at some divisor e of n prime to 3.  Returns a boolean mask."""
    m = len(B)
    mask = np.zeros(1 << m, dtype=bool)
    for e in (divs if divs is not None else divisors(n)):
        if e % 3 == 0 or e == 1:
            continue
        mask[bad_at(B, e)] = True
    f0 = bad_at(B, 1)
    mask[f0] = False
    return mask


def count_bad(B, n):
    """number of bad signings and histogram by the least divisor"""
    m = len(B)
    seen = np.zeros(1 << m, dtype=bool)
    hist = {}
    for d in divisors(n):
        idx = bad_at(B, d)
        new = idx[~seen[idx]]
        if new.size:
            hist[d] = int(new.size)
            seen[new] = True
    return int(seen.sum()), hist


def brute_bad_at(B, d):
    """slow, independent: floating check then exact check through integer polynomial reduction; for self-test only"""
    import itertools
    from sympy import cyclotomic_poly, Poly, symbols
    x = symbols('x')
    phi = Poly(cyclotomic_poly(d, x), x)
    m = len(B)
    out = []
    for i in range(1 << m):
        coeffs = {}
        for j, b in enumerate(B):
            e = 1 if (i >> j) & 1 else -1
            coeffs[b % d] = coeffs.get(b % d, 0) + e
        g = Poly(sum(c * x**k for k, c in coeffs.items()), x) if any(coeffs.values()) else Poly(0, x)
        if g.is_zero or g.rem(phi).is_zero:
            out.append(i)
    return np.array(out, dtype=np.int64)


if __name__ == '__main__':
    import random, sys
    rnd = random.Random(5)
    # self-test against the cyclotomic-polynomial definition on small multisets
    nt = 0
    for n in (15, 45, 105, 35, 75, 9, 27, 63):
        for _ in range(4):
            m = rnd.choice((5, 6, 7, 8))
            B = [rnd.randrange(n) for _ in range(m)]
            if rnd.random() < 0.5:   # pairs, more bad signings
                B = [b for b in B[:m // 2] for _ in (0, 1)]
            for d in divisors(n):
                a = bad_at(B, d)
                b = brute_bad_at(B, d)
                assert a.size == b.size and (a == b).all(), (n, B, d)
                nt += 1
    print('self-test: bad_at equals the cyclotomic-polynomial test in', nt, 'cases (multiset, divisor)')
