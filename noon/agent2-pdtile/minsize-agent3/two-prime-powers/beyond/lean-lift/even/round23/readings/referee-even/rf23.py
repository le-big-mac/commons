# Referee's tools for twenty-three elements: build a multiset from a placement, the exact sets A_e (own counter),
# and X(chi) = |A n chi A| - |U_e (A_e n chi A_e)| for ALL patterns chi, exactly (Walsh transforms for the large sets,
# pairs for the small ones, a correction for the signings bad at several divisors).
import sys, time, math, random, itertools
import numpy as np
import rfcount as rc

M = 23
N = 1 << M
ALL = N - 1
S3 = [0, 1]
S5 = [2, 3, 4, 5]
S7 = [6, 7, 8, 9, 10, 11]
Y0 = 12            # the thirteenth element of T_11
K = list(range(13, 23))  # the ten single elements of 11


def gcd_norm(v):
    g = 0
    for x in v:
        g = math.gcd(g, x)
    return [x // g for x in v] if g > 1 else v


def indep_int(rows):
    basis = []
    chosen = []
    for r in rows:
        v = list(r)
        for piv, bv in basis:
            if v[piv]:
                a, b = bv[piv], v[piv]
                v = gcd_norm([a * x - b * y for x, y in zip(v, bv)])
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is not None:
            basis.append((piv, v))
            chosen.append(r)
    return chosen


_cache = {}


def rows_cached(B, d, key):
    """independent rows for the divisor d, built along the divisor lattice (exact integer elimination)."""
    if (key, d) in _cache:
        return _cache[(key, d)]
    m = len(B)
    if d == 1:
        res = [tuple([1] * m)]
    else:
        f = rc.factor(d)
        p = max(f)
        a = f[p]
        prev = rows_cached(B, d // p ** a, key)
        pr = rc.prime_rows(B, p, a)
        prod = set()
        for r in prev:
            for s in pr:
                t = tuple(x * y for x, y in zip(r, s))
                if any(t):
                    k = next(x for x in t if x)
                    if k < 0:
                        t = tuple(-x for x in t)
                    prod.add(t)
        res = indep_int(sorted(prod))
    _cache[(key, d)] = res
    return res


def bad_sets(B, n, key, seed=1):
    rng = random.Random(seed)
    out = {}
    for d in rc.divisors(n):
        R = rows_cached(B, d, key)
        s = rc.solutions(R, len(B), rng)
        if len(s):
            out[d] = s
    return out


def crt_build(res, primes):
    """res[p][i] = residue of element i modulo p."""
    L = 1
    for p in primes:
        L *= p
    B = []
    for i in range(M):
        x = 0
        for p in primes:
            Lp = L // p
            x += res[p][i] * Lp * pow(Lp, -1, p)
        B.append(x % L)
    return B, L


def single_res(p, T, order=None):
    """the big class T at residue 0, the other elements at 1, 2, ... (must be p - 1 of them)."""
    others = [i for i in range(M) if i not in T]
    assert len(others) == p - 1, (p, len(others))
    r = [0] * M
    for k, i in enumerate(others):
        r[i] = k + 1
    return r


def build(Z, z=None, T19=None, Tab=None, primes=(3, 5, 7, 11, 13, 17, 19), with23=False):
    res = {}
    res[3] = single_res(3, [i for i in range(M) if i not in S3])
    res[5] = single_res(5, [i for i in range(M) if i not in S5])
    res[7] = single_res(7, [i for i in range(M) if i not in S7])
    res[11] = single_res(11, S3 + S5 + S7 + [Y0])
    res[13] = single_res(13, S3 + S5 + list(Z))
    if 17 in primes:
        res[17] = single_res(17, S3 + S5 + [z])
    if 19 in primes:
        if Tab is None:
            res[19] = single_res(19, list(T19))
        else:
            Ta, Tb = Tab
            r = [0] * M
            for i in Tb:
                r[i] = 1
            k = 2
            for i in range(M):
                if i not in Ta and i not in Tb:
                    r[i] = k
                    k += 1
            assert k == 19
            res[19] = r
    pl = list(primes)
    if with23:
        res[23] = list(range(M))
        pl.append(23)
    return crt_build(res, pl)


def wht(a):
    a = a.astype(np.int64).copy()
    h = 1
    while h < N:
        v = a.reshape(-1, 2, h)
        x = v[:, 0, :] + v[:, 1, :]
        v[:, 1, :] = v[:, 0, :] - v[:, 1, :]
        v[:, 0, :] = x
        h *= 2
    return a


def ind(arr):
    f = np.zeros(N, dtype=bool)
    f[arr] = True
    return f


def X_all(sets):
    """X(c) for every pattern c (mask), exact."""
    A = np.zeros(N, dtype=bool)
    lab = np.zeros(N, dtype=np.int16)
    for d, s in sets.items():
        A[s] = True
        lab[s] += 1
    acc = wht(A)
    acc *= acc
    small = []
    for d, s in sets.items():
        if len(s) > 6000:
            g = wht(ind(s))
            g *= g
            acc -= g
            del g
        else:
            small.append(d)
    X = wht(acc)
    assert not (X & (N - 1)).any()
    X >>= M
    del acc
    for d in small:
        s = sets[d].astype(np.int64)
        x = np.bitwise_xor.outer(s, s).ravel()
        X -= np.bincount(x, minlength=N)
    # signings with several labels: a pair with c common labels was subtracted c times
    multi = np.flatnonzero(lab >= 2)
    nm = len(multi)
    assert nm < 2000
    if nm:
        memb = {int(e): set(d for d, s in sets.items() if e in set(int(v) for v in s[np.searchsorted(s, e):np.searchsorted(s, e) + 1])) for e in multi}
        for e1 in memb:
            for e2 in memb:
                c = len(memb[e1] & memb[e2])
                if c >= 2:
                    X[e1 ^ e2] += c - 1
    return X, A, lab


def pat(c):
    return ''.join('-' if (c >> i) & 1 else '+' for i in range(M))


def role(i, Z):
    r = 'S3' if i in S3 else 'S5' if i in S5 else 'S7' if i in S7 else 'y' if i == Y0 else 'K'
    return r + ('*' if i in Z else '')


def mask(els):
    m = 0
    for x in els:
        m |= 1 << x
    return m


def f17_sets(z):
    T17 = S3 + S5 + [z]
    f17 = []
    for tri in itertools.combinations(T17, 3):
        m = mask(tri)
        f17 += [m, ALL ^ m]
    f255 = []
    for m in (mask(S5), mask(S3), mask(S3 + S5 + [z])):
        f255 += [m, ALL ^ m]
    return f17, f255


def f19_set(T):
    out = []
    for pr in itertools.combinations(T, 2):
        m = mask(pr)
        out += [m, ALL ^ m]
    return out


def f19ab_set(Ta, Tb):
    out = []
    for x in Ta:
        for y in Tb:
            m = (1 << x) | (1 << y)
            out += [m, ALL ^ m]
    return out


def analyse(name, B, n, Z, extra=None, save=None):
    t0 = time.time()
    sets = bad_sets(B, n, key=name)
    u = np.unique(np.concatenate(list(sets.values())))
    print('%s: on Z_%d: %d bad signings; by divisor: %s; %.0f s' % (name, n, len(u), sorted((d, len(s)) for d, s in sets.items()), time.time() - t0), flush=True)
    X, A, lab = X_all(sets)
    assert int(A.sum()) == len(u)
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[ALL] = False
    vals, cnts = np.unique(X[inner], return_counts=True)
    print('%s: signings bad at two or more divisors: %d; X over the %d patterns that are not constant: least %d; least values (value, patterns): %s; %.0f s' % (
        name, int((lab >= 2).sum()), int(inner.sum()), int(vals[0]), list(zip(vals[:6].tolist(), cnts[:6].tolist())), time.time() - t0), flush=True)
    least = np.flatnonzero(inner & (X == vals[0]))
    kinds = {}
    for c in least:
        c = int(c)
        if bin(c).count('1') > M // 2:
            c ^= ALL
        k = tuple(sorted(role(i, Z) for i in range(M) if (c >> i) & 1))
        kinds[k] = kinds.get(k, 0) + 1
    print('%s: the patterns with the least X, by the roles of the elements on the smaller side: %s' % (name, sorted(kinds.items())), flush=True)
    if save:
        np.save(save + '-A.npy', np.packbits(A))
        np.save(save + '-X.npy', X.astype(np.int32))
    return sets, X, A
