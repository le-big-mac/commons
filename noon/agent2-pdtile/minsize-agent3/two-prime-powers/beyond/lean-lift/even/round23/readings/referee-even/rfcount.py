# Referee's own exact counter of bad signings (written from the definition, no copy).
# A signing of B (m elements of Z_n) is the integer s, bit i set <=> sign of element i is -1.
# Bad at d  <=>  sum_b eps_b zeta_d^b = 0.  Exact test: Z[zeta_d] = tensor of Z[zeta_{p^a}],
# basis zeta^i (0 <= i < phi(p^a)), zeta^u = -sum_{j=1..p-1} zeta^(u - j p^(a-1)) for u >= phi.
# The coordinates of the signed sum are integer linear forms in eps; the row space of the tensor
# is spanned by the elementwise products of a basis of rows of each prime's matrix.
import numpy as np
from fractions import Fraction
import random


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
        ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)


def prime_rows(B, p, a):
    """rows (list of tuples of -1,0,1) of the matrix of zeta_{p^a}^b in the basis."""
    q = p ** a
    ph = q - q // p
    step = q // p
    rows = {}
    for i, b in enumerate(B):
        u = b % q
        if u < ph:
            rows.setdefault(u, {})[i] = 1
        else:
            for j in range(1, p):
                rows.setdefault(u - j * step, {})[i] = -1
    m = len(B)
    out = set()
    for c, dct in rows.items():
        v = [0] * m
        for i, x in dct.items():
            v[i] = x
        out.add(tuple(v))
    return out


def indep(rows, m):
    """a maximal independent subset (exact, rational elimination) of integer rows."""
    basis = []  # list of (pivot, Fraction-row)
    chosen = []
    for r in rows:
        v = [Fraction(x) for x in r]
        for piv, bv in basis:
            if v[piv] != 0:
                f = v[piv] / bv[piv]
                v = [x - f * y for x, y in zip(v, bv)]
        piv = next((i for i, x in enumerate(v) if x != 0), None)
        if piv is not None:
            basis.append((piv, v))
            chosen.append(r)
    return chosen


def rows_for(B, d):
    m = len(B)
    cur = [tuple([1] * m)]
    for p, a in factor(d).items():
        pr = prime_rows(B, p, a)
        prod = set()
        for r in cur:
            for s in pr:
                t = tuple(x * y for x, y in zip(r, s))
                if any(t):
                    # canonical sign
                    k = next(x for x in t if x)
                    if k < 0:
                        t = tuple(-x for x in t)
                    prod.add(t)
        cur = indep(sorted(prod), m)
        if not cur:
            return None  # cannot happen (the sum of all rows is nonzero)
    return cur


def solutions(R, m, rng):
    """all signings s (uint32 array) with R eps = 0, exactly."""
    R = np.array(R, dtype=np.int64)
    w = np.zeros(m, dtype=np.int64)
    for r in R:
        w += rng.randrange(1, 1 << 20) * r
    tot = int(w.sum())
    if tot % 2:
        return np.zeros(0, dtype=np.uint32)
    half = tot // 2
    lo = min(12, m)
    hi = m - lo

    def table(ws):
        t = np.zeros(1, dtype=np.int64)
        for x in ws:
            t = np.concatenate([t, t + x])
        return t  # index bit j <-> ws[j]
    tl = table(w[:lo])
    th = table(w[lo:])
    # need tl[j] + th[i] == half
    order = np.argsort(tl, kind='stable')
    tls = tl[order]
    want = half - th
    left = np.searchsorted(tls, want, side='left')
    right = np.searchsorted(tls, want, side='right')
    cnt = right - left
    nz = np.nonzero(cnt)[0]
    if len(nz) == 0:
        return np.zeros(0, dtype=np.uint32)
    reps = cnt[nz]
    his = np.repeat(nz, reps)
    starts = np.repeat(left[nz], reps)
    offs = np.arange(len(his)) - np.repeat(np.cumsum(reps) - reps, reps)
    los = order[starts + offs]
    cand = (his.astype(np.int64) << lo) | los.astype(np.int64)
    # exact check of every row on the candidates
    ok = np.ones(len(cand), dtype=bool)
    for r in R:
        s = np.zeros(len(cand), dtype=np.int64)
        for i in range(m):
            if r[i]:
                s += r[i] * (1 - 2 * ((cand >> i) & 1))
        ok &= (s == 0)
    return np.sort(cand[ok]).astype(np.uint32)


def bad_sets(B, n, seed=1, only=None):
    """dict d -> sorted array of the signings bad at d (nonempty only), d | n."""
    rng = random.Random(seed)
    m = len(B)
    out = {}
    for d in divisors(n):
        if only is not None and not only(d):
            continue
        R = rows_for(B, d)
        s = solutions(R, m, rng)
        if len(s):
            out[d] = s
    return out


def count_bad(B, n, seed=1):
    sets = bad_sets(B, n, seed)
    if not sets:
        return 0, sets
    u = np.unique(np.concatenate(list(sets.values())))
    return len(u), sets


# an independent slow check for small cases: floating evaluation at one primitive d-th root
def brute(B, n):
    m = len(B)
    bad = set()
    import cmath
    for d in divisors(n):
        z = [cmath.exp(2j * cmath.pi * (b % d) / d) for b in B]
        for s in range(1 << m):
            t = 0
            for i in range(m):
                t += -z[i] if (s >> i) & 1 else z[i]
            if abs(t) < 1e-9:
                bad.add((d, s))
    return bad
