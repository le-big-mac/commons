# rc20.py -- a referee's counter, written from the definition (no code of the authors').
# A signing eps of a multiset B of Z_n is bad at d (d | n) if sum_b eps_b z^b = 0 for the primitive d-th roots z,
# that is: Phi_d(x) divides sum_b eps_b x^(b mod d) in Z[x].  Exact: the vector of sum_b eps_b x^(b mod d) modulo
# Phi_d over the integers; meet in the middle (left half against right half); matches are found by a hash and then
# every matched pair is compared as a whole integer vector.
# Index of a signing: bit t set  <=>  element t has sign -1.
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_cyc = {}
def cyclo(d):
    """integer coefficients (low degree first) of the d-th cyclotomic polynomial, by exact division"""
    if d in _cyc:
        return _cyc[d]
    num = [0] * (d + 1)
    num[0] = -1
    num[d] = 1                      # x^d - 1
    for e in divisors(d):
        if e == d:
            continue
        q = cyclo(e)
        # exact division of num by q (q monic)
        num = list(num)
        dq = len(q) - 1
        out = [0] * (len(num) - dq)
        for k in range(len(num) - 1, dq - 1, -1):
            c = num[k]
            if c:
                out[k - dq] = c
                for t in range(dq + 1):
                    num[k - dq + t] -= c * q[t]
        assert all(v == 0 for v in num[:dq]) , "division not exact"
        num = out
    _cyc[d] = num
    return num

_pw = {}
def powtable(d):
    """rows x^r modulo Phi_d, r = 0..d-1, integer vectors of length phi(d)"""
    if d in _pw:
        return _pw[d]
    ph = cyclo(d)
    f = len(ph) - 1
    low = np.array(ph[:f], dtype=np.int64)          # Phi_d = x^f + low
    tab = np.zeros((d, f), dtype=np.int64)
    v = np.zeros(f, dtype=np.int64)
    v[0] = 1
    if f == 0:
        raise ValueError
    for r in range(d):
        tab[r] = v
        top = v[f - 1]
        w = np.empty(f, dtype=np.int64)
        w[1:] = v[:-1]
        w[0] = 0
        if top:
            w -= top * low
        v = w
    # x^d must be 1 again
    one = np.zeros(f, dtype=np.int64); one[0] = 1
    assert (v == one).all(), ("x^d is not 1 modulo Phi_d", d)
    _pw[d] = tab.astype(np.int32)
    return _pw[d]

def powrows(d, rs):
    """the rows x^r modulo Phi_d for the residues rs only (for large d: no table is kept)"""
    ph = cyclo(d)
    f = len(ph) - 1
    low = np.array(ph[:f], dtype=np.int64)
    need = {}
    for r in rs: need.setdefault(r, None)
    v = np.zeros(f, dtype=np.int64); v[0] = 1
    for r in range(max(rs) + 1):
        if r in need: need[r] = v.copy()
        top = v[f - 1]
        w = np.empty(f, dtype=np.int64); w[1:] = v[:-1]; w[0] = 0
        if top: w -= top * low
        v = w
    return np.array([need[r] for r in rs], dtype=np.int64)

_sg = {}
def signs(k):
    if k not in _sg:
        idx = np.arange(1 << k)
        bits = (idx[:, None] >> np.arange(k)[None, :]) & 1
        _sg[k] = (1 - 2 * bits).astype(np.int64)
    return _sg[k]

_rng = np.random.default_rng(20261130)
_hv = {}
def hvec(f):
    if f not in _hv:
        _hv[f] = _rng.integers(-(1 << 40), 1 << 40, size=f, dtype=np.int64) | 1
    return _hv[f]

def _pairs(kl, kr):
    order = np.argsort(kl, kind='stable')
    kls = kl[order]
    lo = np.searchsorted(kls, kr, 'left')
    hi = np.searchsorted(kls, kr, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64)
    j_idx = np.repeat(np.arange(len(kr)), cnt)
    starts = np.repeat(lo, cnt)
    within = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    i_idx = order[starts + within]
    return i_idx, j_idx

def bad_at(B, d):
    """sorted indices of the signings of the list B that are bad at d (exact)"""
    m = len(B)
    h = m // 2
    tab = powtable(d) if (d > 1 and d * (len(cyclo(d)) - 1) <= 10 ** 8) else None
    if d == 1:
        M = np.ones((m, 1), dtype=np.int64)
    else:
        M = tab[[b % d for b in B]].astype(np.int64) if tab is not None else powrows(d, [b % d for b in B])
    VL = signs(h) @ M[:h]
    VR = -(signs(m - h) @ M[h:])
    r = hvec(M.shape[1])
    kl = VL @ r
    kr = VR @ r
    i_idx, j_idx = _pairs(kl, kr)
    if len(i_idx) == 0:
        return np.zeros(0, dtype=np.int64)
    ok = np.empty(len(i_idx), dtype=bool)
    step = max(1, (1 << 22) // M.shape[1])
    for a in range(0, len(i_idx), step):
        ok[a:a + step] = (VL[i_idx[a:a + step]] == VR[j_idx[a:a + step]]).all(axis=1)
    idx = i_idx[ok] | (j_idx[ok] << h)
    idx.sort()
    return idx

def badsets(B, n, divs=None):
    """dict d -> boolean array over the 2^m signings: bad at d"""
    m = len(B)
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        a = np.zeros(1 << m, dtype=bool)
        a[bad_at(B, d)] = True
        out[d] = a
    return out

_pc = {}
def popc(m):
    """number of minus signs of each signing index"""
    if m not in _pc:
        idx = np.arange(1 << m, dtype=np.int64)
        c = np.zeros(1 << m, dtype=np.int8)
        for t in range(m):
            c += ((idx >> t) & 1).astype(np.int8)
        _pc[m] = c
    return _pc[m]

_sgm = {}
def sigma(m, elems):
    """sum of the signs on the elements (positions) elems, for every signing index (cached)"""
    key = (m, tuple(sorted(elems)))
    if key not in _sgm:
        if len(_sgm) > 400:
            _sgm.clear()
        _sgm[key] = _sigma(m, list(key[1]))
    return _sgm[key]

def _sigma(m, elems):
    idx = np.arange(1 << m, dtype=np.int64)
    c = np.zeros(1 << m, dtype=np.int8)
    for t in elems:
        c += ((idx >> t) & 1).astype(np.int8)
    return (len(elems) - 2 * c).astype(np.int8)

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k

def count_all(B, n):
    """(number of bad signings, dict least divisor -> number), from the definition"""
    bs = badsets(B, n)
    m = len(B)
    seen = np.zeros(1 << m, dtype=bool)
    by = {}
    for d in divisors(n):
        new = bs[d] & ~seen
        c = int(new.sum())
        if c:
            by[d] = c
        seen |= bs[d]
    return int(seen.sum()), by

if __name__ == "__main__":
    import sys, time
    t0 = time.time()
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    tot, by = count_all(B, 2835)
    print("the brief's multiset on Z_2835:", tot, "bad signings; by the least divisor:", by, "; outside sum 0:", tot - by[1],
          "; %.1f s" % (time.time() - t0))
    # small cross-check against brute force over all signings with complex arithmetic replaced by exact vectors
    import itertools, random
    rnd = random.Random(5)
    for trial in range(6):
        n = rnd.choice([45, 105, 135, 315])
        m = rnd.choice([6, 7, 8])
        Bs = [rnd.randrange(n) for _ in range(m)]
        if trial % 2:
            Bs = Bs[:m // 2] * 2
            m = len(Bs)
        bs = badsets(Bs, n)
        for d in divisors(n):
            tab = powtable(d) if d > 1 else None
            for s in range(1 << m):
                if d == 1:
                    z = sum(1 - 2 * ((s >> t) & 1) for t in range(m)) == 0
                else:
                    v = sum((1 - 2 * ((s >> t) & 1)) * tab[Bs[t] % d].astype(np.int64) for t in range(m))
                    z = not v.any()
                assert z == bool(bs[d][s]), (Bs, n, d, s)
    print("meet-in-the-middle against the direct sum over all signings on 6 small multisets: equal")
