# Role J20.  An exact counter of bad signings, written from the definition.
#
# Definition: a signing eps of the multiset B in Z_n is bad at d (d | n) if  sum_b eps_b z^b = 0  at the primitive d-th
# roots of unity z; it is bad if it is bad at some d | n (d = 1: the signs add up to 0).
#
# Criterion used (integers only): with f(x) = sum_b eps_b x^(b mod d) in Z[x]/(x^d - 1) and
# g_d(x) = prod over the primes p | d of (1 - x^(d/p)):   f vanishes at the primitive d-th roots  <=>  f*g_d = 0 in
# Z[x]/(x^d - 1).   (x^d - 1 has simple roots, the d-th roots of unity; g_d vanishes at exactly those of them that are
# not primitive: a root of order e < d, e | d, has e | d/p for some prime p | d; a primitive one has not.)
# The map eps -> f*g_d is linear: f*g_d = sum_b eps_b v_b with v_b = x^b g_d.  Two halves of the multiset are met:
# all 2^(m/2) partial sums of each half are formed (only on the coordinates that some v_b touches), and a signing is bad
# at d exactly if the two partial sums are opposite.  No floating point, no hashing test: rows are compared as bytes.
import sys, itertools
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(d):
    ps, p, x = [], 2, d
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    return ps


def gpoly(d):
    """g_d as a dict exponent (mod d) -> integer coefficient."""
    g = {0: 1}
    for p in primes_of(d):
        s = d // p
        h = {}
        for e, c in g.items():
            h[e] = h.get(e, 0) + c
            e2 = (e + s) % d
            h[e2] = h.get(e2, 0) - c
        g = {e: c for e, c in h.items() if c != 0}
    return g


def half_sums(V):
    """all 2^k signed sums of the k rows of V; row index i has bit t set <=> sign of row t is -1."""
    k, w = V.shape
    S = np.zeros((1, w), dtype=np.int64)
    for t in range(k):
        S = np.concatenate([S + V[t], S - V[t]], axis=0)
    return S


def bad_masks(B, n):
    """returns (divisor list, dict d -> boolean array over all 2^m signings: bad at d).
    signing index: bit t set <=> eps of element t is -1 (elements in the order given)."""
    m = len(B)
    h = m // 2
    out = {}
    ds = divisors(n)
    for d in ds:
        g = gpoly(d)
        coords = {}
        rows = []
        for b in B:
            r = {}
            for e, c in g.items():
                r[(b + e) % d] = r.get((b + e) % d, 0) + c
            rows.append(r)
            for e in r:
                coords.setdefault(e, len(coords))
        V = np.zeros((m, len(coords)), dtype=np.int64)
        for t, r in enumerate(rows):
            for e, c in r.items():
                V[t, coords[e]] = c
        S1 = half_sums(V[:h])          # 2^h rows
        S2 = half_sums(V[h:])          # 2^(m-h) rows
        idx = {}
        for i in range(S1.shape[0]):
            idx.setdefault(S1[i].tobytes(), []).append(i)
        bad = np.zeros(1 << m, dtype=bool)
        N2 = -S2
        for j in range(S2.shape[0]):
            hit = idx.get(N2[j].tobytes())
            if hit:
                bad[np.array(hit, dtype=np.int64) + (j << h)] = True
        out[d] = bad
    return ds, out


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def first_split(B, n):
    """from the definition: the sizes of the classes modulo 3^j for the least j >= 1 with 3^j | n at which B meets more
    than one class; (m,) if there is no such j.  Returns (sizes sorted downwards, j or None, classes as index lists)."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % (3 ** j), []).append(t)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            return tuple(len(c) for c in parts), j, parts
        j += 1
    return (len(B),), None, [list(range(len(B)))]


def classes_at(B, q):
    cl = {}
    for b in B:
        cl[b % q] = cl.get(b % q, 0) + 1
    return tuple(sorted(cl.values(), reverse=True))


def full_group_levels(B, n, p):
    """levels i >= 1 of p (p^i | n) at which all of B lies in one class modulo p^(i-1): the sizes of its classes
    modulo p^i, as the texts' 'one full group s at level i of p' needs (all p classes met when len == p)."""
    res = []
    i = 1
    while n % (p ** i) == 0:
        if len({b % (p ** (i - 1)) for b in B}) == 1:
            res.append((i, classes_at(B, p ** i)))
        i += 1
    return res


def count(B, n, pieces=True):
    m = len(B)
    ds, bm = bad_masks(B, n)
    total = np.zeros(1 << m, dtype=bool)
    for d in ds:
        total |= bm[d]
    f0 = bm[1]
    res = {"n": n, "m": m, "bad": int(total.sum()), "sum0": int(f0.sum()), "outside": int((total & ~f0).sum())}
    # by the least divisor at which a signing outside sum 0 is bad
    seen = f0.copy()
    least = {}
    for d in ds[1:]:
        new = bm[d] & ~seen
        c = int(new.sum())
        if c:
            least[d] = c
        seen |= bm[d]
    res["least"] = least
    res["at"] = {d: int(bm[d].sum()) for d in ds}
    split, j0, parts = first_split(B, n)
    res["split"], res["j0"] = split, j0
    if pieces:
        # the texts' sets: N = bad at some e prime to 3; II = bad at some d with 3^j0 || d; III = bad at some d with
        # 3^(j0+1) | d.  Low = bad at some d with 0 < v_3(d) < j0.
        N = np.zeros(1 << m, dtype=bool)
        II = np.zeros(1 << m, dtype=bool)
        III = np.zeros(1 << m, dtype=bool)
        Low = np.zeros(1 << m, dtype=bool)
        for d in ds:
            k = v3(d)
            if k == 0:
                N |= bm[d]
            elif j0 is not None and k == j0:
                II |= bm[d]
            elif j0 is not None and k > j0:
                III |= bm[d]
            else:
                Low |= bm[d]
        Np = N & ~f0
        res["Nprime"] = int(Np.sum())
        res["II_out"] = int((II & ~f0).sum())
        res["III_out"] = int((III & ~f0).sum())
        res["III_out_notN"] = int((III & ~f0 & ~Np).sum())
        res["uncovered"] = int((total & ~f0 & ~Np & ~II & ~III).sum())   # (R0): should be 0
        if j0 is not None and len(parts) == 3:
            # class sums of every signing
            idxs = np.arange(1 << m, dtype=np.int64)
            sums = []
            for c in parts:
                s = np.zeros(1 << m, dtype=np.int64)
                for t in c:
                    s += 1 - 2 * ((idxs >> t) & 1)
                sums.append(s)
            eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
            E = eq & ~f0
            res["E"] = int(E.sum())
            res["E_in_II"] = int((E & II).sum())
            Sp = II & ~f0 & ~eq
            res["Sprime"] = int(Sp.sum())
            res["Sprime_notN"] = int((Sp & ~Np).sum())
            res["union_check"] = int((E | Sp | (III & ~f0) | Np).sum())
    res["mod5"] = full_group_levels(B, n, 5)
    res["mod7"] = full_group_levels(B, n, 7)
    return res


# ---------------------------------------------------------------- self-test against long division by Phi_d
def cyclo(d, cache={}):
    """Phi_d as a list of integer coefficients, lowest first: x^d - 1 divided by the Phi_e, e | d, e < d."""
    if d in cache:
        return cache[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            den = cyclo(e)
            num, rem = polydiv(num, den)
            assert not any(rem)
    cache[d] = num
    return num


def polydiv(a, b):
    """a = q*b + r with b monic, integer coefficients, lowest first."""
    a = list(a)
    db = len(b) - 1
    assert b[-1] == 1
    q = [0] * max(1, len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for k in range(db + 1):
                a[i - db + k] -= c * b[k]
    return q, a[:db] if db > 0 else []


def bad_direct(B, n, eps):
    """the set of divisors d of n at which the signing is bad, by long division of sum eps_b x^b by Phi_d."""
    P = [0] * n
    for b, e in zip(B, eps):
        P[b % n] += e
    out = []
    for d in divisors(n):
        _, r = polydiv(P, cyclo(d))
        if not any(r):
            out.append(d)
    return out


def selftest(seed=20, cases=70):
    import random
    rnd = random.Random(seed)
    mods = [9, 15, 21, 27, 33, 35, 45, 63, 75, 81, 105, 135, 147, 165, 189, 225, 315]
    done = 0
    for c in range(cases):
        n = rnd.choice(mods)
        m = rnd.choice([6, 7, 8, 9])
        if rnd.random() < 0.5:
            B = [rnd.randrange(n) for _ in range(m)]
        else:   # built: pairs and classes, so that bad signings outside sum 0 occur
            base = [rnd.randrange(n) for _ in range(3)]
            B = [(rnd.choice(base) + rnd.choice([0, n // 3, 2 * n // 3, n // primes_of(n)[-1]])) % n for _ in range(m)]
        ds, bm = bad_masks(B, n)
        for s in range(1 << m):
            eps = [1 - 2 * ((s >> t) & 1) for t in range(m)]
            direct = set(bad_direct(B, n, eps))
            mine = {d for d in ds if bm[d][s]}
            assert direct == mine, (B, n, eps, direct, mine)
        done += 1
    return done


if __name__ == "__main__":
    k = selftest()
    print("self-test: %d multisets of 6 to 9 elements, every signing, every divisor: the criterion and the long "
          "division by Phi_d agree (asserted)" % k)
