# Referee's own exact counting, written from the definition.
# A signing eps of a multiset B of Z_n is bad at d (d | n) iff  sum_b eps_b zeta_d^b = 0.
# Exact test used here: P(zeta_d) = 0  iff  P(x) * prod_{p | d} (1 - x^(d/p)) == 0 mod (x^d - 1)
# (x^d - 1 divides Phi_d * prod_p (x^(d/p) - 1), and Phi_d is prime to that product).
# So each element b gets the integer vector w_b of length d; a signing is bad at d iff sum eps_b w_b = 0,
# and two partial sums are equal as numbers of Z[zeta_d] iff their vectors are equal.
import itertools
import numpy as np


def prime_factors(d):
    ps = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            ps.append(p)
            while d % p == 0:
                d //= p
        p += 1
    if d > 1:
        ps.append(d)
    return ps


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v_p(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def wvecs(elems, d):
    """matrix len(elems) x c (int16): the vectors w_b restricted to the columns that some element touches"""
    ps = prime_factors(d)
    rows = []
    for b in elems:
        v = {}
        for r in range(len(ps) + 1):
            for S in itertools.combinations(ps, r):
                pos = (b + sum(d // p for p in S)) % d
                v[pos] = v.get(pos, 0) + (-1) ** r
        rows.append(v)
    cols = sorted(set(k for v in rows for k in v))
    ci = {c: i for i, c in enumerate(cols)}
    M = np.zeros((len(elems), len(cols)), dtype=np.int16)
    for i, v in enumerate(rows):
        for k, x in v.items():
            M[i, ci[k]] = x
    return M


def all_sums(M):
    """2^k x c matrix of the sums  sum_t s_t M[t]  with s_t = +1 if bit t of the index is 0, else -1"""
    k, c = M.shape
    S = np.zeros((1, c), dtype=np.int16)
    for t in range(k):
        S = np.concatenate([S + M[t], S - M[t]], axis=0)
    return S


def signs_of(idx, k):
    return [1 if not (idx >> t) & 1 else -1 for t in range(k)]


def sums_table(k):
    """sum of the signs for each index of a signing of k elements"""
    s = np.zeros(1, dtype=np.int16)
    for t in range(k):
        s = np.concatenate([s + 1, s - 1])
    return s


def row_ids(*mats):
    """ids of the rows of the stacked matrices: equal rows get equal ids"""
    A = np.ascontiguousarray(np.concatenate(mats, axis=0))
    if A.shape[1] == 0:
        ids = np.zeros(A.shape[0], dtype=np.int64)
    else:
        _, ids = np.unique(A, axis=0, return_inverse=True)
        ids = ids.reshape(-1)
    out = []
    o = 0
    for m in mats:
        out.append(ids[o:o + m.shape[0]])
        o += m.shape[0]
    return out


def bad_small(elems, d):
    """boolean array over all signings of a small multiset (up to 16 elements): bad at d"""
    M = wvecs([b % d for b in elems], d)
    S = all_sums(M)
    return ~S.any(axis=1)


def bad20(elems, d):
    """boolean array of length 2^m (m = len(elems), m even split in two halves): bad at d. index = lo + 2^h * hi"""
    m = len(elems)
    h = m // 2
    M = wvecs([b % d for b in elems], d)
    lo = all_sums(M[:h])
    hi = all_sums(M[h:])
    a, b = row_ids(lo, -hi)
    out = np.zeros((1 << (m - h), 1 << h), dtype=bool)   # [hi, lo]
    oa = np.argsort(a, kind='stable')
    ob = np.argsort(b, kind='stable')
    sa = a[oa]
    sb = b[ob]
    ua, ia, ca = np.unique(sa, return_index=True, return_counts=True)
    ub, ib, cb = np.unique(sb, return_index=True, return_counts=True)
    common, xa, xb = np.intersect1d(ua, ub, return_indices=True)
    for u in range(len(common)):
        L = oa[ia[xa[u]]: ia[xa[u]] + ca[xa[u]]]
        H = ob[ib[xb[u]]: ib[xb[u]] + cb[xb[u]]]
        out[np.ix_(H, L)] = True
    return out.reshape(-1)


def bad_by_divisor(elems, n):
    m = len(elems)
    if m <= 16:
        return {d: bad_small(elems, d) for d in divisors(n)}
    return {d: bad20(elems, d) for d in divisors(n)}


def bits_sum(m, positions):
    """for every index of a signing of m elements: the sum of the signs on the given positions"""
    idx = np.arange(1 << m, dtype=np.int64)
    s = np.zeros(1 << m, dtype=np.int16)
    for t in positions:
        s += 1 - 2 * ((idx >> t) & 1).astype(np.int16)
    return s


# ---------- trees ----------
def first_live_level(elems, n, p):
    """the first live level i >= 1 of p for the multiset (None if none up to v_p(n)); also the structure there"""
    a = v_p(n, p)
    for i in range(1, a + 1):
        groups = {}
        for b in elems:
            groups.setdefault(b % p ** (i - 1), []).append(b % p ** i)
        live = False
        for g, sub in groups.items():
            if len(set(sub)) == p:
                live = True
        if live:
            return i
    return None


def structure(elems, n, p, i):
    """list of (sorted sizes of the p subclasses) for every group at level i, full groups first"""
    groups = {}
    for b in elems:
        groups.setdefault(b % p ** (i - 1), []).append(b % p ** i)
    out = []
    for g, sub in groups.items():
        cnt = {}
        for s in sub:
            cnt[s] = cnt.get(s, 0) + 1
        sizes = tuple(sorted(cnt.values(), reverse=True))
        out.append((len(cnt) == p, sizes))
    out.sort(reverse=True)
    return out


def nprime_small(elems, n):
    """N'(A) for a small multiset: set of the indices of the signings bad at some e | n prime to 3 with sum != 0;
    also the dictionary e -> boolean array"""
    m = len(elems)
    st = sums_table(m)
    by = {}
    acc = np.zeros(1 << m, dtype=bool)
    for e in divisors(n):
        if e % 3 == 0:
            continue
        b = bad_small(elems, e)
        by[e] = b
        acc |= b
    assert (by[1] == (st == 0)).all()
    return acc & (st != 0), by


def n5_small(elems, n, by=None):
    """N_5(A) of T14's Lemma N14: bad at 5^(i_1), sum != 0 (boolean array), with i_1; (None, None) if no live level of 5"""
    i1 = first_live_level(elems, n, 5)
    m = len(elems)
    if i1 is None:
        return None, np.zeros(1 << m, dtype=bool)
    st = sums_table(m)
    b = by[5 ** i1] if by is not None else bad_small(elems, 5 ** i1)
    return i1, b & (st != 0)
