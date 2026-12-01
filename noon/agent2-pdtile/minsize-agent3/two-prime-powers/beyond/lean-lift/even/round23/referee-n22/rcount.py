# Referee's counter, written from the definition (not from the author's code).
# A signing eps of a multiset B in Z_n is bad at d | n  iff  sum eps_b zeta_d^b = 0.
# Exact criterion used: with f(j) = sum of eps_b over b = j mod d, the sum vanishes at the primitive d-th roots
# iff for every j in Z_d:  sum over subsets S of the primes of d of (-1)^|S| f(j + sum_{p in S} d/p) = 0
# (the kernel of evaluation is the tensor product form of "constant on the cosets of the subgroup of order p").
# Only the rows j that can be nonzero are built (at most m * 2^(number of primes) rows): no array of the size of d.
# Meet in the middle over the two halves of the multiset; candidates by an integer key, every candidate verified
# with all rows in integers.  A signing and its negative are bad together: the last element has sign +1.
import numpy as np
from itertools import combinations

def factorize(n):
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
    for p, k in factorize(n).items():
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

_signs = {}
def signs(k):
    if k not in _signs:
        idx = np.arange(1 << k)
        _signs[k] = (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)
    return _signs[k]

_sf = {}; _sf32 = {}
def signsf(k):
    if k not in _sf:
        _sf[k] = signs(k).astype(np.float64)
    return _sf[k]
def signsf32(k):
    if k not in _sf32:
        _sf32[k] = signs(k).astype(np.float32)
    return _sf32[k]

def matrix_for(B, d):
    ps = list(factorize(d).keys())
    shifts = []
    for r in range(len(ps) + 1):
        for S in combinations(ps, r):
            shifts.append(((-1) ** r, sum(d // p for p in S) % d))
    rows = {}
    m = len(B)
    for t, b in enumerate(B):
        bb = b % d
        for sg, sh in shifts:
            j = (bb - sh) % d
            row = rows.get(j)
            if row is None:
                row = rows[j] = [0] * m
            row[t] += sg
    M = np.array(list(rows.values()), dtype=np.int64)
    M = np.unique(M, axis=0)
    return M

def bad_set(B, d, rng):
    """sorted array of the indices (bit t = 1 means sign -1 on element t; bit m-1 = 0) of the signings bad at d"""
    m = len(B); h = m // 2; g = m - h
    M = matrix_for(B, d)
    J = M.shape[0]
    w = rng.integers(-(1 << 28), 1 << 28, size=J)
    k = w @ M
    # version 2: the products are done in floating point, where they are exact (keys below 2^53; rows of small integers)
    SL = signsf(h); SR = signsf(g - 1)
    kf = k.astype(np.float64)
    assert np.abs(k).sum() < 2 ** 52
    LK = (SL @ kf[:h]).astype(np.int64)
    RK = (SR @ kf[h:m - 1] + kf[m - 1]).astype(np.int64)
    order = np.argsort(LK, kind='stable'); LKs = LK[order]
    lo = np.searchsorted(LKs, -RK, 'left'); hi = np.searchsorted(LKs, -RK, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.empty(0, np.int64)
    jr = np.repeat(np.arange(len(RK)), cnt)
    start = np.repeat(lo, cnt)
    offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    il = order[start + offs]
    MLT = M[:, :h].T.astype(np.float32); MRT = M[:, h:m - 1].T.astype(np.float32); ML = M[:, m - 1].astype(np.float32)
    SL32 = signsf32(h); SR32 = signsf32(g - 1)
    ok = np.ones(tot, bool)
    chunk = max(1, 3_000_000 // J)
    for s in range(0, tot, chunk):
        e = min(tot, s + chunk)
        V = SL32[il[s:e]] @ MLT + SR32[jr[s:e]] @ MRT + ML[None, :]
        ok[s:e] = ~V.any(axis=1)
    il = il[ok]; jr = jr[ok]
    return np.sort(il + (jr << h))

def all_bad(B, n, ds=None, seed=7):
    rng = np.random.default_rng(seed)
    if ds is None:
        ds = divisors(n)
    out = {}
    for d in ds:
        if d == 1:
            # version 4: the signings of sum 0 do not depend on B; computed once for each number of elements
            m = len(B)
            if m not in _f0:
                _f0[m] = bad_set(B, 1, rng)
                _f0mask[m] = mask(m, _f0[m])
            out[1] = _f0[m]
        else:
            out[d] = bad_set(B, d, rng)
    return out

_f0 = {}; _f0mask = {}
def mask(m, idx):
    a = np.zeros(1 << (m - 1), bool)
    a[idx] = True
    return a

# ---------- structures ----------
def groups(B, p, i):
    """the groups at level i of p: list of lists (subclasses) of element indices"""
    g = {}
    for t, b in enumerate(B):
        g.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(t)
    return [list(v.values()) for v in g.values()]

def is_live(B, p, i):
    return any(len(G) == p for G in groups(B, p, i))

def live_levels(B, n):
    out = {}
    for p, k in factorize(n).items():
        out[p] = [i for i in range(1, k + 1) if is_live(B, p, i)]
    return out

def one_full_group(B, p, i):
    """sizes (sorted, descending) if B is one full group at level i of p (one class mod p^(i-1), p classes mod p^i), else None"""
    G = groups(B, p, i)
    if len(G) == 1 and len(G[0]) == p:
        return tuple(sorted((len(c) for c in G[0]), reverse=True))
    return None

def analyse(B, n, seed=7):
    """exact sets; returns a dictionary of counts (all doubled to full signings) and some masks"""
    m = len(B)
    bad = all_bad(B, n, seed=seed)
    live = live_levels(B, n)
    fac_n = factorize(n)
    # version 3: the sets are kept as masks over U, the sorted list of the signings bad at some d > 1 (not over all signings)
    F0full = _f0mask[m]
    others = [bad[d] for d in bad if d > 1 and len(bad[d])]
    U = np.unique(np.concatenate(others)) if others else np.empty(0, np.int64)
    def um(idx):
        a = np.zeros(len(U), bool)
        if len(idx):
            a[np.searchsorted(U, idx)] = True
        return a
    F0 = F0full[U] if len(U) else np.zeros(0, bool)
    pos0 = int(np.searchsorted(U, 0)) if len(U) and U[0] == 0 else None
    n_outside = int((~F0).sum())
    allm = F0.copy()
    Np = np.zeros_like(F0)          # bad at some e prime to 3, e > 1 (then minus F0)
    A = np.zeros_like(F0)           # bad at some e > 1 prime to 15
    P5 = np.zeros_like(F0)          # bad at a power of 5 above 1
    P7 = np.zeros_like(F0)
    Nq = {}; Aq = {}
    Nlive = np.zeros_like(F0)
    for d in bad:
        if d == 1:
            continue
        mk = um(bad[d])
        allm |= mk
        if d % 3 == 0:
            continue
        Np |= mk
        fd = factorize(d)
        alllive = all(fd[p] in live[p] for p in fd)
        q = max(fd)
        if alllive:
            Nlive |= mk
            Nq.setdefault(q, np.zeros_like(F0))
            Nq[q] |= mk
        if d % 5 != 0:
            A |= mk
            if alllive:
                Aq.setdefault(q, np.zeros_like(F0))
                Aq[q] |= mk
        if set(fd) == {5}:
            P5 |= mk
        if set(fd) == {7}:
            P7 |= mk
    nF = ~F0
    assert allm.all()
    res = dict(all=2 * (len(bad[1]) + n_outside), F0=2 * len(bad[1]), Nprime=2 * int((Np & nF).sum()),
               A=2 * int((A & nF).sum()), pure5=2 * int((P5 & nF).sum()), pure7=2 * int((P7 & nF).sum()),
               Nq={q: 2 * int((v & nF).sum()) for q, v in Nq.items()},
               Aq={q: 2 * int((v & nF).sum()) for q, v in Aq.items()},
               F2ok=bool(((Nlive & nF) == (Np & nF)).all()), live=live)
    res['_masks'] = dict(F0=F0, Np=Np & nF, A=A & nF, P5=P5 & nF, P7=P7 & nF, Aq={q: v & nF for q, v in Aq.items()},
                         Nq={q: v & nF for q, v in Nq.items()}, bad=bad, um=um, pos0=pos0, U=U)
    return res

def sums_of(B, idx):
    """sums of signs of the signings with the given indices"""
    m = len(B)
    idx = np.asarray(idx)
    s = np.zeros(len(idx), np.int64)
    for t in range(m):
        s += 1 - 2 * ((idx >> t) & 1)
    return s

# ---------- the definition, for validation on small cases ----------
def cyclotomic(d, _c={}):
    if d in _c:
        return _c[d]
    num = [0] * (d + 1); num[0] = -1; num[d] = 1      # x^d - 1, low degree first
    for e in divisors(d):
        if e < d:
            den = cyclotomic(e)
            q = [0] * (len(num) - len(den) + 1)
            r = num[:]
            for k in range(len(q) - 1, -1, -1):
                q[k] = r[k + len(den) - 1]            # den monic
                for j, c in enumerate(den):
                    r[k + j] -= q[k] * c
            assert not any(r)
            num = q
    _c[d] = num
    return num

def count_definition(B, n):
    """number of signings (all 2^m) that are bad at some divisor of n, and the per-divisor sets; polynomial remainder modulo Phi_d"""
    m = len(B)
    S = signs(m)
    out = {}
    for d in divisors(n):
        C = np.zeros((1 << m, d), np.int64)
        for t, b in enumerate(B):
            C[:, b % d] += S[:, t]
        phi = cyclotomic(d)
        dg = len(phi) - 1
        for k in range(d - 1, dg - 1, -1):
            lead = C[:, k].copy()
            for j, c in enumerate(phi):
                if c:
                    C[:, k - dg + j] -= lead * c
        out[d] = np.nonzero(~C[:, :dg].any(axis=1))[0] if dg > 0 else np.nonzero(~C.any(axis=1))[0]
    return out
