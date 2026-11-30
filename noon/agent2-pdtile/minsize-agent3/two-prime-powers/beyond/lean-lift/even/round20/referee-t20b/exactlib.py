# Referee's own exact counting, from the definition.
# A signing eps of a multiset B on Z_n is bad at d (d | n) iff sum_b eps_b zeta^b = 0 for a primitive d-th root zeta,
# i.e. iff the integer polynomial sum_b eps_b x^(b mod d) is divisible by the cyclotomic polynomial Phi_d.
# x^r mod Phi_d is an integer vector of length phi(d); a signing is bad at d iff the signed sum of the vectors is 0.
# All 2^m signings are covered by splitting B in two halves and matching partial sums (L = -R) exactly:
# candidates by an integer projection (exact int64), each candidate confirmed on the whole integer vectors.
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_cyc = {}
def cyclo(d):
    # Phi_d as a list of ints, lowest degree first: (x^d - 1) / prod_{e | d, e < d} Phi_e
    if d in _cyc:
        return _cyc[d]
    num = [0] * (d + 1)
    num[0] = -1
    num[d] = 1
    for e in divisors(d):
        if e < d:
            q = cyclo(e)
            # exact division of num by q (monic)
            out = [0] * (len(num) - len(q) + 1)
            num = num[:]
            for i in range(len(out) - 1, -1, -1):
                c = num[i + len(q) - 1]
                out[i] = c
                if c:
                    for k, qc in enumerate(q):
                        num[i + k] -= c * qc
            assert all(c == 0 for c in num)
            num = out
    _cyc[d] = num
    return num

_tab = {}
def powtable(d):
    # rows r = 0..d-1: x^r mod Phi_d (int16, length phi(d))
    if d in _tab:
        return _tab[d]
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    T = np.zeros((d, deg), dtype=np.int16)
    v = np.zeros(deg, dtype=np.int64)
    v[0] = 1
    for r in range(d):
        T[r] = v
        top = v[deg - 1]
        w = np.empty(deg, dtype=np.int64)
        w[1:] = v[:-1]
        w[0] = 0
        if top:
            w -= top * low
        v = w
    # x^d must be 1 again
    e = np.zeros(deg, dtype=np.int64); e[0] = 1
    assert (v == e).all()
    _tab[d] = T
    return T

def signmat(m):
    # 2^m x m matrix of +-1; bit t of the index set <=> sign -1 on element t
    idx = np.arange(1 << m, dtype=np.int64)
    S = np.ones((1 << m, m), dtype=np.int64)
    for t in range(m):
        S[:, t] -= 2 * ((idx >> t) & 1)
    return S

_sm = {}
def smat(m):
    if m not in _sm:
        _sm[m] = signmat(m)
    return _sm[m]

_rng = np.random.default_rng(987654321)
_proj = {}
def proj(deg):
    if deg not in _proj:
        _proj[deg] = _rng.integers(-(1 << 20), 1 << 20, size=deg, dtype=np.int64)
    return _proj[deg]

def bad_at(B, d):
    # boolean array over the 2^m signings of B: bad at d (exact)
    m = len(B)
    out = np.zeros(1 << m, dtype=bool)
    T = powtable(d)
    V = T[[b % d for b in B]].astype(np.int64)          # m x phi(d)
    h = m // 2
    L = smat(h) @ V[:h]                                  # 2^h x phi
    R = smat(m - h) @ V[h:]
    w = proj(V.shape[1])
    hl = L @ w
    hr = -(R @ w)
    order = np.argsort(hr, kind='stable')
    hrs = hr[order]
    lo = np.searchsorted(hrs, hl, 'left')
    hi = np.searchsorted(hrs, hl, 'right')
    cnt = hi - lo
    tot = int(cnt.sum())
    if tot == 0:
        return out
    ii = np.repeat(np.arange(len(hl)), cnt)
    start = np.repeat(lo, cnt)
    off = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    jj = order[start + off]
    # exact confirmation on the whole vectors, in chunks
    ok = np.zeros(tot, dtype=bool)
    step = max(1, 4000000 // max(1, V.shape[1]))
    for a in range(0, tot, step):
        ok[a:a + step] = (L[ii[a:a + step]] == -R[jj[a:a + step]]).all(axis=1)
    out[ii[ok] + (jj[ok] << h)] = True
    return out

def sums(m):
    # sum of signs of each signing index
    return smat(m).sum(axis=1) if m <= 12 else _sums_big(m)

def _sums_big(m):
    idx = np.arange(1 << m, dtype=np.int64)
    pc = np.zeros(1 << m, dtype=np.int64)
    for t in range(m):
        pc += (idx >> t) & 1
    return m - 2 * pc

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

def split3(B, n):
    # (j0, classes as lists of positions) ; j0 = None if B never splits
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: -len(c))
    return None, [list(range(len(B)))]

def analyse(B, n):
    # exact pieces of a whole multiset: returns dict with counts
    m = len(B)
    s = sums(m)
    f0 = (s == 0)
    j0, classes = split3(B, n)
    anybad = f0.copy()
    N = f0.copy()      # bad at some e prime to 3 (e = 1 is "sum 0")
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        if d == 1:
            continue
        bd = bad_at(B, d)
        anybad |= bd
        v = v3(d)
        if v == 0:
            N |= bd
        if j0 is not None:
            if v == j0:
                II |= bd
            elif v > j0:
                III |= bd
    return dict(split=tuple(len(c) for c in classes), j0=j0, bad=int(anybad.sum()), out=int((anybad & ~f0).sum()),
                Np=int((N & ~f0).sum()), IIout=int((II & ~f0).sum()), IIIout=int((III & ~f0).sum()), f0=int(f0.sum()))

def class_masks(A, n, divs=None):
    # for a class A: per signing an integer array of bitmasks over divs (bit t <=> bad at divs[t]); uint64
    if divs is None:
        divs = divisors(n)
    assert len(divs) <= 63
    m = len(A)
    mask = np.zeros(1 << m, dtype=np.uint64)
    s = sums(m)
    for t, d in enumerate(divs):
        if d == 1:
            bd = (s == 0)
        else:
            bd = bad_at(A, d)
        mask[bd] |= np.uint64(1 << t)
    return mask, s

def grouped(mask, s):
    # dict (mask, is_sum0) -> count, for the signings with mask != 0
    g = {}
    nz = mask != 0
    for mk, z in zip(mask[nz].tolist(), (s[nz] == 0).tolist()):
        g[(mk, z)] = g.get((mk, z), 0) + 1
    return g

def tuples_common(classes, n):
    # number of tuples of bad signings of the classes, all bad at one common divisor, not all of sum 0
    divs = divisors(n)
    gs = [grouped(*class_masks(A, n, divs)) for A in classes]
    cur = {(~0 & ((1 << len(divs)) - 1), True): 1}
    for g in gs:
        nxt = {}
        for (m1, z1), c1 in cur.items():
            for (m2, z2), c2 in g.items():
                mm = m1 & m2
                if mm:
                    key = (mm, z1 and z2)
                    nxt[key] = nxt.get(key, 0) + c1 * c2
        cur = nxt
    return sum(c for (mm, z), c in cur.items() if not z)

if __name__ == '__main__':
    # self-test against the brief's count: 219190, with the pieces by least divisor
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    n = 2835
    m = len(B)
    s = sums(m)
    f0 = s == 0
    seen = f0.copy()
    least = {1: int(f0.sum())}
    for d in divisors(n):
        if d == 1:
            continue
        bd = bad_at(B, d)
        new = bd & ~seen
        if new.any():
            least[d] = int(new.sum())
        seen |= bd
    print('brief multiset: bad', int(seen.sum()), 'by least divisor', least)
    print('analyse:', analyse(B, n))
    # small cross-check by brute force with complex arithmetic on a ten-element multiset (N1's example)
    B10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
    a = analyse(B10, 45)
    print('N1 example on Z_45:', a)
    import cmath
    S = smat(10)
    bad = np.zeros(1024, dtype=bool)
    for d in divisors(45):
        z = np.array([cmath.exp(2j * cmath.pi * b / d) for b in B10])
        bad |= np.abs(S @ z) < 1e-9
    print('  float cross-check:', int(bad.sum()))
