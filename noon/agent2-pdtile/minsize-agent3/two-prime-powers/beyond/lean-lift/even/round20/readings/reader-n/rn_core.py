# Reader's own counter of bad signings, from the definition.
# A signing eps of the multiset B on Z_n is bad at the divisor d of n if  sum_b eps_b zeta^b = 0  for the primitive
# d-th roots of unity zeta.  Exact criterion used here: with f(x) = sum_b eps_b x^(b mod d) in Z[x]/(x^d - 1),
#   f(zeta_d) = 0   <=>   f(x) * prod_{p prime, p | d} (1 - x^(d/p)) = 0  in Z[x]/(x^d - 1)
# (over Q the group ring splits into the fields Q(zeta_e), e | d; the product is non-zero in the component e = d only).
# For d = 1 the product is empty and the criterion is: the signs add up to 0.
# The count is exact: a random integer projection of the coefficient vector is only a FILTER (a zero vector projects to 0,
# so no bad signing is lost), and every signing that passes the filter is then tested on the whole integer vector.
import numpy as np


def factorint(n):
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
    for p, a in factorint(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def kernel_matrix(B, d):
    primes = list(factorint(d).keys())
    shifts = [(0, 1)]
    for p in primes:
        shifts = [((s + t) % d, c * e) for (s, c) in shifts for (t, e) in ((0, 1), (d // p, -1))]
    cols = {}
    rows = []
    for b in B:
        row = {}
        for s, c in shifts:
            r = (b + s) % d
            row[r] = row.get(r, 0) + c
        rows.append(row)
        for r in row:
            cols.setdefault(r, len(cols))
    V = np.zeros((len(B), len(cols)), dtype=np.int64)
    for i, row in enumerate(rows):
        for r, c in row.items():
            V[i, cols[r]] = c
    return V


def bad_set(B, n, rng):
    """Boolean array over all 2^m signings (bit i of the index set <=> element i has sign -1); per-divisor report."""
    m = len(B)
    N = 1 << m
    bad = np.zeros(N, dtype=bool)
    per = []
    ar = np.arange(m, dtype=np.int64)
    for d in divisors(n):
        V = kernel_matrix(B, d)
        R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
        h = V @ R
        s = np.zeros(1, dtype=np.int64)
        for i in range(m):
            s = np.concatenate((s + h[i], s - h[i]))
        cand = np.flatnonzero((s == 0) & ~bad)
        del s
        ok = np.zeros(len(cand), dtype=bool)
        step = 200000
        for start in range(0, len(cand), step):
            idx = cand[start:start + step]
            E = 1 - 2 * ((idx[:, None] >> ar) & 1)
            T = E @ V
            ok[start:start + len(idx)] = ~T.any(axis=1)
        bad[cand[ok]] = True
        per.append((d, int(len(cand)), int(ok.sum())))
    return bad, per


def first_split(B, n):
    """Sizes of the classes modulo 3^j at the first level j (3^j dividing n) at which the elements part; (m,) if never."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return j, tuple(sorted(cl.values(), reverse=True))
        j += 1
    return None, (len(B),)


def class_sizes_levels(B, n, p):
    """For the prime p: at each level j with p^j | n, the sorted sizes of the classes modulo p^j."""
    out = []
    j = 1
    while n % (p ** j) == 0:
        cl = {}
        for b in B:
            cl[b % p ** j] = cl.get(b % p ** j, 0) + 1
        out.append((j, tuple(sorted(cl.values(), reverse=True))))
        j += 1
    return out
