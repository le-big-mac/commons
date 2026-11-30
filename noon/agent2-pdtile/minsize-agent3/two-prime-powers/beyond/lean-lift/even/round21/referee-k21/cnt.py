# Referee's counter, from the definition.  A signing eps of the multiset B (elements of Z_n) is bad at d (d | n) when
# sum_b eps_b zeta^b = 0 at the primitive d-th roots zeta.  Exact criterion used (integers only): with
# f = sum_b eps_b [b mod d] in Z[Z_d], the image in Z[zeta_d] is 0 if and only if  prod_{p | d} (1 - tau_{d/p}) f = 0
# (a function on Z_d is killed by the primitive characters exactly when this product of difference operators kills
# it).  So "bad at d" is a set of integer linear forms in the signs, one for each point of Z_d met by a shift of B.
# No matrix of the size of the modulus is built: the forms are kept in a dictionary by point.
# check_small() compares this criterion with the reduction of sum eps_b X^b modulo the cyclotomic polynomial.
import itertools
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
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


class Signs:
    """All signings of m elements with first sign +, as rows of a float32 matrix (entries +1, -1)."""

    def __init__(self, m):
        self.m = m
        N = 1 << (m - 1)
        idx = np.arange(N, dtype=np.int64)
        M = np.ones((N, m), dtype=np.float32)
        for j in range(1, m):
            M[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
        self.M = M
        self.N = N


def forms_at(B, d):
    ps = sorted(factor(d))
    m = len(B)
    forms = {}
    for j, b in enumerate(B):
        for r in range(len(ps) + 1):
            for S in itertools.combinations(ps, r):
                x = (b + sum(d // p for p in S)) % d
                v = forms.get(x)
                if v is None:
                    v = [0] * m
                    forms[x] = v
                v[j] += (-1) ** r
    uniq = set()
    for v in forms.values():
        if any(v):
            k = next(c for c in v if c)
            t = tuple(v) if k > 0 else tuple(-c for c in v)
            uniq.add(t)
    return sorted(uniq, key=lambda t: (-sum(1 for c in t if c), t))


def bad_at(sg, B, d):
    """Indices (rows of sg.M) of the signings with first sign + that are bad at d.  Exact."""
    F = forms_at(B, d)
    if not F:
        return np.arange(sg.N, dtype=np.int64)
    for t in F:
        if sum(t) % 2:
            return np.zeros(0, dtype=np.int64)
    c0 = np.array(F[0], dtype=np.float32)
    vals = sg.M @ c0
    surv = np.flatnonzero(vals == 0)
    k = 1
    while k < len(F) and len(surv):
        step = 8 if len(surv) > 4096 else 4096
        C = np.array(F[k:k + step], dtype=np.float32).T
        V = sg.M[surv] @ C
        surv = surv[np.all(V == 0, axis=1)]
        k += step
    return surv


def count_all(sg, B, n, want_sets=False, ds=None):
    """(number of bad signings of all 2^m, dictionary d -> indices bad at d) over every divisor d > 1 of n, and d = 1."""
    bad = np.zeros(sg.N, dtype=bool)
    per = {}
    for d in (divisors(n) if ds is None else ds):
        s = bad_at(sg, [b % d for b in B], d) if d > 1 else np.flatnonzero((sg.M.sum(axis=1)) == 0)
        if len(s):
            bad[s] = True
            if want_sets:
                per[d] = s
    return 2 * int(bad.sum()), per, bad


# ---------------------------------------------------------------------------------------------------------------------
def cyclo(d):
    """Cyclotomic polynomial of d, integer coefficients, lowest degree first (by exact division)."""
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = num[i + len(den) - 1] // den[-1]
                for j, c in enumerate(den):
                    num[i + j] -= q[i] * c
            assert not any(num)
            num = q
    return num


def bad_def(B, eps, d):
    """The definition: sum eps_b X^b reduced modulo the cyclotomic polynomial of d is 0."""
    phi = cyclo(d)
    deg = len(phi) - 1
    pol = [0] * d
    for b, e in zip(B, eps):
        pol[b % d] += e
    for i in range(d - 1, deg - 1, -1):
        c = pol[i]
        if c:
            for j, a in enumerate(phi):
                pol[i - deg + j] -= c * a
    return not any(pol[:deg])


def check_small(seed, cases):
    import random
    rnd = random.Random(seed)
    done = 0
    pairs = 0
    nonempty = 0
    for _ in range(cases):
        n = rnd.choice([9, 15, 21, 27, 33, 45, 63, 75, 105, 135, 165, 195, 225, 315, 385])
        m = rnd.randint(2, 10)
        if rnd.random() < 0.5:
            B = [rnd.randrange(n) for _ in range(m)]
        else:
            # structured: many coincidences
            base = [rnd.randrange(n) for _ in range(3)]
            steps = [n // p for p in factor(n)]
            B = [(rnd.choice(base) + rnd.choice(steps) * rnd.randrange(7)) % n for _ in range(m)]
        sg = Signs(m)
        for d in divisors(n):
            if d == 1:
                continue
            got = set(bad_at(sg, [b % d for b in B], d).tolist())
            want = set()
            for i in range(sg.N):
                eps = [int(x) for x in sg.M[i]]
                if bad_def(B, eps, d):
                    want.add(i)
            assert got == want, (B, n, d, sorted(got), sorted(want))
            pairs += 1
            nonempty += bool(want)
        done += 1
    print(f"seed {seed}: the criterion of cnt.py against the definition (reduction modulo the cyclotomic polynomial): "
          f"{done} multisets, {pairs} pairs (multiset, divisor), the sets EQUAL in every one (ASSERTED); nonempty: {nonempty}")


if __name__ == "__main__":
    import sys
    check_small(int(sys.argv[1]), int(sys.argv[2]))
