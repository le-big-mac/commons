# Referee's exact counter, from the definition.
# A signing eps of B (elements of Z_n) is bad at a divisor d of n if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact test: with f = sum_b eps_b x^(b mod d) in Z[x]/(x^d - 1), f(zeta_d) = 0  iff  f * prod_{q | d, q prime} (1 - x^(d/q)) = 0
# in Z[x]/(x^d - 1)  (the product vanishes at every d'-th primitive root for d' | d, d' != d, and not at zeta_d).
# The integer vector  eps * W_d  (W_d: one row for each element) is computed for a random integer hash first (a filter that
# cannot lose a bad signing), and every signing that passes is then verified with the whole integer matrix W_d: exact.
import numpy as np
def primes_of(d):
    ps = []; q = 2
    while q * q <= d:
        if d % q == 0:
            ps.append(q)
            while d % q == 0: d //= q
        q += 1
    if d > 1: ps.append(d)
    return ps
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0] if n < 2000000 else None
def wmat(B, d):
    rows = []
    for b in B:
        terms = {b % d: 1}
        for q in primes_of(d):
            new = {}
            for r, c in terms.items():
                new[r] = new.get(r, 0) + c
                r2 = (r + d // q) % d
                new[r2] = new.get(r2, 0) - c
            terms = new
        rows.append(terms)
    support = sorted(set().union(*[set(t.keys()) for t in rows]))
    idx = {r: i for i, r in enumerate(support)}
    W = np.zeros((len(B), len(support)), dtype=np.int64)
    for i, t in enumerate(rows):
        for r, c in t.items(): W[i, idx[r]] += c
    return W
_rng = np.random.default_rng(20261201)
def signs_of(idx, m):
    # signing number s: element i has sign +1 if bit i of s is set, else -1
    return (((idx[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int64)
def half_sums(w):
    # all signed sums of the vector w (len h): array of 2^h, index bit i set = +w_i
    vals = np.zeros(1, dtype=np.int64)
    for wi in w:
        vals = np.concatenate([vals - wi, vals + wi])
    return vals
def all_sums(w, m):
    h = m // 2
    lo = half_sums(w[:h]); hi = half_sums(w[h:])
    return (hi[:, None] + lo[None, :]).ravel()
def bad_at(B, d, verify=True):
    """indices (sorted array) of the signings of B that are bad at d; exact."""
    m = len(B)
    W = wmat(B, d)
    hv = _rng.integers(-(1 << 40), 1 << 40, size=W.shape[1])   # filter only; every signing that passes is verified (verify=True)
    w = W @ hv
    cand = np.flatnonzero(all_sums(w, m) == 0)
    if not verify or len(cand) == 0: return cand
    keep = np.ones(len(cand), dtype=bool)
    step = 200000
    Wf = W.astype(np.float64)
    for a in range(0, len(cand), step):
        S = signs_of(cand[a:a + step], m).astype(np.float64)
        keep[a:a + step] = ~np.any(S @ Wf != 0, axis=1)
    return cand[keep]
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def class_sums(m, members):
    w = np.zeros(m, dtype=np.int64); w[list(members)] = 1
    return all_sums(w, m).astype(np.int8)
def nprime(A, n):
    """N'(A): signings outside sum 0 bad at some divisor of n prime to 3; returns (count, boolean mask)."""
    m = len(A)
    mask = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        if d % 3 == 0 or d == 1: continue
        mask[bad_at(A, d)] = True
    sums = all_sums(np.ones(m, dtype=np.int64), m)
    mask &= (sums != 0)
    return int(mask.sum()), mask
def tree_structure(A, p, n):
    """levels of p: for each level i >= 1 with p^i | n: list of groups (class mod p^(i-1)) -> sorted sizes of subclasses mod p^i"""
    out = {}
    i = 1
    while n % (p ** i) == 0:
        groups = {}
        for b in A:
            groups.setdefault(b % (p ** (i - 1)), {}).setdefault(b % (p ** i), 0)
            groups[b % (p ** (i - 1))][b % (p ** i)] += 1
        out[i] = [tuple(sorted(g.values(), reverse=True)) for g in groups.values()]
        i += 1
    return out
def first_live_level(A, p, n):
    st = tree_structure(A, p, n)
    for i in sorted(st):
        if any(len(g) == p for g in st[i]): return i, st[i]
    return None, None
def is_large(A, n):
    """one full group at a level i of 5, all of A, sizes (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2)"""
    i, st = first_live_level(A, 5, n)
    if i is None: return False
    return len(st) == 1 and st[0] in ((4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2))
