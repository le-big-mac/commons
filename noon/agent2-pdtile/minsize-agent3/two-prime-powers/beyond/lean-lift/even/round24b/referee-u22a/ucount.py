# Referee u22a: an exact count from the definition, written without the author's code.
# A signing eps of the multiset A (22 elements of Z_n) is bad at d (d | n) iff  f(z) = sum_b eps_b z^b = 0
# at the primitive d-th roots z, iff  f(x) * prod_{p | d} (1 - x^(d/p)) = 0  in  Z[x]/(x^d - 1)
# (the product vanishes exactly at the d-th roots of unity that are NOT primitive).
# So each element b gives the sparse integer vector w_b = x^b * prod_p (1 - x^(d/p)) in Z^d, and eps is bad at d iff
# sum_b eps_b w_b = 0 in Z^d.  All signings with first sign + are found by meeting two halves on ONE random
# 64-bit functional of Z^d (a filter: every true zero passes), and every candidate is then tested on the whole
# integer vector (exact).  The other half are the negatives.
import numpy as np

NB = 22
_PC = None


def popc():
    global _PC
    if _PC is None:
        a = np.zeros(1, dtype=np.int8)
        for _ in range(NB - 1):
            a = np.concatenate([a, a + 1])
        _PC = a
    return _PC


def primes_of(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def divisors_gt1(n):
    return [d for d in range(2, n + 1) if n % d == 0]


def gterms(d):
    terms = {0: 1}
    for p in primes_of(d):
        new = dict(terms)
        for o, s in terms.items():
            pos = (o + d // p) % d
            new[pos] = new.get(pos, 0) - s
        terms = new
    return [(o, s) for o, s in terms.items() if s != 0]


def bad_at(A, d, rng):
    """indices (21 bits: bit k-1 set <=> element k has sign -, element 0 has sign +) of the signings bad at d"""
    assert len(A) == NB
    terms = gterms(d)
    rows = []
    cols = {}
    for b in A:
        c = b % d
        row = {}
        for o, s in terms:
            pos = (c + o) % d
            row[pos] = row.get(pos, 0) + s
        row = {k: v for k, v in row.items() if v != 0}
        for k in row:
            if k not in cols:
                cols[k] = len(cols)
        rows.append(row)
    r = [int(x) for x in rng.integers(0, 2**62, size=len(cols))]
    r = [x * 4 + 1 for x in r]
    W = np.zeros((NB, len(cols)), dtype=np.int32)
    h = []
    for i, row in enumerate(rows):
        t = 0
        for k, v in row.items():
            W[i, cols[k]] = v
            t += r[cols[k]] * v
        h.append(np.uint64(t % 2**64))
    H1 = np.array([h[0]], dtype=np.uint64)
    for k in range(1, 11):
        H1 = np.concatenate([H1 + h[k], H1 - h[k]])
    H2 = np.array([0], dtype=np.uint64)
    for k in range(11, NB):
        H2 = np.concatenate([H2 + h[k], H2 - h[k]])
    T = H1[:, None] + H2[None, :]
    ii, jj = np.nonzero(T == 0)
    idx = ii.astype(np.int64) + (jj.astype(np.int64) << 10)
    if len(idx) == 0:
        return idx, 0
    E = np.ones((len(idx), NB), dtype=np.int32)
    for k in range(1, NB):
        E[:, k] = 1 - 2 * ((idx >> (k - 1)) & 1)
    V = E @ W
    ok = ~np.any(V != 0, axis=1)
    return np.sort(idx[ok]), int((~ok).sum())


def signs_of(idx):
    return [1] + [1 - 2 * ((int(idx) >> (k - 1)) & 1) for k in range(1, NB)]


def count_all(A, n, rng):
    """returns divs (list of d > 1), mask (uint64 array over the 2^21 signings with first sign +; bit t <=> bad at divs[t]),
    sig (sum of signs), number of candidates that failed the exact test"""
    divs = divisors_gt1(n)
    assert len(divs) <= 56
    mask = np.zeros(1 << (NB - 1), dtype=np.uint64)
    rej = 0
    for t, d in enumerate(divs):
        idx, r = bad_at(A, d, rng)
        rej += r
        if len(idx):
            mask[idx] |= np.uint64(1 << t)
    sig = (NB - 2 * popc().astype(np.int64))
    return divs, mask, sig, rej


def float_check(A, n):
    """the same sets by floating point from the definition (complex sums), for a test of the counter: returns {d: number}"""
    out = {}
    for d in divisors_gt1(n):
        z = np.exp(2j * np.pi * (np.array(A) % d) / d)
        H1 = np.array([z[0]])
        for k in range(1, 11):
            H1 = np.concatenate([H1 + z[k], H1 - z[k]])
        H2 = np.array([0j])
        for k in range(11, NB):
            H2 = np.concatenate([H2 + z[k], H2 - z[k]])
        T = np.abs(H1[:, None] + H2[None, :])
        out[d] = int((T < 1e-7).sum())
    return out


# ---------- structures ----------
def level_groups(A, p, j):
    g = {}
    for i, b in enumerate(A):
        g.setdefault(b % p**(j - 1), {}).setdefault(b % p**j, []).append(i)
    return g


def live_levels(A, n, p):
    out = []
    for j in range(1, vp(n, p) + 1):
        if any(len(sub) == p for sub in level_groups(A, p, j).values()):
            out.append(j)
    return out


def heavy_list(A, n):
    """(i, sizes sorted from the largest, classes) if A is one full group at a level i of 5 with five even sizes; else None"""
    for i in range(1, vp(n, 5) + 1):
        g = level_groups(A, 5, i)
        if len(g) > 1:
            return None
        sub = list(g.values())[0]
        if len(sub) == 1:
            continue
        if len(sub) == 5 and all(len(c) % 2 == 0 for c in sub.values()):
            cl = sorted(sub.values(), key=lambda c: -len(c))
            return i, tuple(len(c) for c in cl), cl
        return None
    return None
