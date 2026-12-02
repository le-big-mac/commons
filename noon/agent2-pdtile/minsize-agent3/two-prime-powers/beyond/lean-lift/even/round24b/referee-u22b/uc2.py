# Referee u22b: an exact counter of my own, from the definition (uc2: uc.py with a faster meeting of the halves).
# A signing eps of a multiset A of Z_n is bad at d (d | n) if F(z) = sum_b eps_b z^b = 0 at the primitive d-th roots z.
# Criterion used (exact, integers only):  F vanishes at the primitive d-th roots
#   <=>  F(x) * prod_{p | d, p prime} (1 - x^(d/p))  ==  0  in Z[x]/(x^d - 1).
# (The d-th roots of unity are the points of Z[x]/(x^d-1) (x) C; the product vanishes at every root of order e < d,
#  because e divides d/p for some p, and at no primitive root; so the product with F is 0 exactly if F is 0 at the
#  primitive roots.)  The coefficient vector of F * prod is linear in eps: a matrix with one row for each element and
# at most 2^(number of primes of d) entries +-1 in a row.  All signings with first sign + are found by meeting two halves
# (2^10 and 2^11 partial sums, compared as whole integer vectors: no prime, no hashing of a functional).
import sys, itertools
import numpy as np

_FCACHE = {}
def factor(n):
    if n in _FCACHE:
        return _FCACHE[n]
    n0 = n
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    _FCACHE[n0] = f
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def matrix_for(A, d):
    ps = sorted(factor(d))
    pos = {}
    rows = []
    for b in A:
        r = {}
        for k in range(len(ps) + 1):
            for S in itertools.combinations(ps, k):
                q = (b + sum(d // p for p in S)) % d
                r[q] = r.get(q, 0) + (-1) ** k
        rows.append(r)
        for q in r:
            if q not in pos:
                pos[q] = len(pos)
    M = np.zeros((len(A), len(pos)), dtype=np.int16)
    for i, r in enumerate(rows):
        for q, c in r.items():
            M[i, pos[q]] = c
    return M

_SIGNS = {}
_RNG = np.random.default_rng(12345)
def signs(k):
    # all 2^k sign vectors; row index t has sign +1 at place j if bit j of t is 0, else -1
    if k not in _SIGNS:
        t = np.arange(1 << k)
        S = np.empty((1 << k, k), dtype=np.int16)
        for j in range(k):
            S[:, j] = 1 - 2 * ((t >> j) & 1)
        _SIGNS[k] = S
    return _SIGNS[k]

def bad_sets(A, n, only_prime_to_3=True):
    """for every divisor d > 1 of n (prime to 3): the sorted array of the signings with first sign + (as integers:
    bit j set = sign - on element j), sum of signs not 0, that are bad at d.  Returns dict d -> np.array, and the sums."""
    m = len(A)
    h1 = m // 2
    h2 = m - h1
    S1 = signs(h1)[: 1 << (h1 - 1)]          # first sign + : bit 0 clear
    # indices with bit 0 clear are the even ones; take them
    S1 = signs(h1)[0::2]
    idx1 = np.arange(1 << h1)[0::2]
    S2 = signs(h2)
    S1f = S1.astype(np.float64); S2f = S2.astype(np.float64)
    s1 = S1.sum(axis=1).astype(np.int64)
    s2 = S2.sum(axis=1).astype(np.int64)
    out = {}
    for d in divisors(n):
        if d == 1 or (only_prime_to_3 and d % 3 == 0):
            continue
        M = matrix_for([b % d for b in A], d)
        Mf = M.astype(np.float64)
        U = S1f @ Mf[:h1]
        W = -(S2f @ Mf[h1:])
        K = U.shape[1]
        w = _RNG.integers(-(1 << 30), 1 << 30, size=K, dtype=np.int64).astype(np.float64)
        ku = U @ w
        kw = W @ w
        order = np.argsort(kw, kind="stable")
        kws = kw[order]
        lo = np.searchsorted(kws, ku, side="left")
        hi = np.searchsorted(kws, ku, side="right")
        res = []
        for a in np.nonzero(hi > lo)[0]:
            La = order[lo[a]:hi[a]]
            La = La[(W[La] == U[a]).all(axis=1)]
            keep = La[(s2[La] + s1[a]) != 0]
            if keep.size:
                res.append(idx1[a] + (keep.astype(np.int64) << h1))
        out[d] = np.sort(np.concatenate(res)) if res else np.zeros(0, dtype=np.int64)
    return out

def sum_of(mask, m):
    return m - 2 * bin(int(mask)).count("1")

def analyse(A, n):
    """exact data of the multiset A on Z_n (n prime to 3): N', D(eta), M(eta), Exc, A(A), P5 and so on.
    Counts are of ALL signings (the half with first sign +, doubled)."""
    m = len(A)
    bs = bad_sets(A, n)
    D = {}
    for d, arr in bs.items():
        for x in arr.tolist():
            D.setdefault(x, []).append(d)
    info = {}
    exc = []
    for x, ds in D.items():
        ds.sort()
        mins = [d for d in ds if not any(e != d and d % e == 0 for e in ds)]
        info[x] = (ds, mins)
        if len(mins) >= 2:
            exc.append(x)
    return bs, info, exc

def classes(A, q):
    c = {}
    for j, b in enumerate(A):
        c.setdefault(b % q, []).append(j)
    return c

def list_at_5(A, n):
    """(i, sizes) if A lies in one class modulo 5^(i-1) and has five classes modulo 5^i; else (None, None)."""
    a5 = factor(n).get(5, 0)
    for i in range(1, a5 + 1):
        c = classes(A, 5 ** i)
        if len(c) == 1:
            continue
        if len(c) == 5:
            return i, tuple(sorted((len(v) for v in c.values()), reverse=True))
        return None, None
    return None, None

def summary(A, n):
    m = len(A)
    bs, info, exc = analyse(A, n)
    i5, lst = list_at_5(A, n)
    nprime = 2 * len(info)
    a_set = [x for x, (ds, mins) in info.items() if any(d % 5 for d in ds)]
    p5 = [x for x, (ds, mins) in info.items() if any(set(factor(d)) == {5} for d in ds)]
    p7 = [x for x, (ds, mins) in info.items() if any(set(factor(d)) == {7} for d in ds)]
    pairs = {}
    for x in exc:
        key = (tuple(info[x][1]), abs(sum_of(x, m)))
        pairs[key] = pairs.get(key, 0) + 2
    maxmin = max((len(v[1]) for v in info.values()), default=0)
    return dict(nprime=nprime, exc=2 * len(exc), aA=2 * len(a_set), p5=2 * len(p5), p7=2 * len(p7), list5=lst, level5=i5,
                pairs=pairs, maxmin=maxmin, bs=bs, info=info, excl=exc)

def brute(A, n):
    """the definition by floating point, for small multisets only: dict d -> set of masks (first sign +, sum not 0)."""
    import cmath, math
    m = len(A)
    out = {}
    for d in divisors(n):
        if d == 1:
            continue
        zs = [cmath.exp(2j * math.pi * k / d) for k in range(d) if math.gcd(k, d) == 1][:1]
        res = set()
        for x in range(0, 1 << m, 2):
            sg = [1 - 2 * ((x >> j) & 1) for j in range(m)]
            if sum(sg) == 0:
                continue
            if all(abs(sum(s * z ** b for s, b in zip(sg, A))) < 1e-9 for z in zs):
                res.add(x)
        out[d] = res
    return out

if __name__ == "__main__":
    import random
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    # self-test against the definition in floating point on small multisets
    tested = 0
    for trial in range(60):
        n = rnd.choice([35, 55, 77, 175, 245, 385, 275, 65, 91, 25, 49, 125])
        m = rnd.choice([8, 10, 11, 12])
        ds = divisors(n)
        A = sorted(rnd.choice([rnd.randrange(n), rnd.choice(ds) * rnd.randrange(n) % n]) for _ in range(m))
        bs = bad_sets(A, n)
        br = brute(A, n)
        for d in br:
            assert set(bs[d].tolist()) == br[d], (A, n, d)
        tested += 1
    print("self-test: exact counter equal to the floating-point definition on", tested, "small multisets, every divisor")
