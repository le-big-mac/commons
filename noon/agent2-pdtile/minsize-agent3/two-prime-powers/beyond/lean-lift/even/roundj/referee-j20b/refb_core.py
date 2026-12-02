# Referee b's own counter, written from the definition (not from the author's code).
# A signing eps of the multiset B (elements of Z_n, n odd) is bad at d (d | n) iff
#   f(x) = sum_b eps_b x^(b mod d)  vanishes at the primitive d-th roots of unity,
# that is iff the d-th cyclotomic polynomial Phi_d divides f in Z[x] (Phi_d is monic and is
# the minimal polynomial of a primitive d-th root).  I reduce x^k modulo Phi_d exactly, in integers:
# column k of R_d is the remainder of x^k (a vector of phi(d) integers).  Then
#   eps is bad at d  iff  sum_b eps_b R_d[:, b mod d] = 0  (a vector of integers).
# All 2^m signings, every divisor d of n.  Integer entries stay tiny, so float64 products are exact
# (checked: every product is rounded and compared with an int64 product on a sample; and the
# magnitudes are bounded far below 2^53).
import math
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydiv_exact(num, den):
    """exact division of integer polynomials (lists, low degree first); den monic; asserts remainder 0"""
    num = list(num)
    ld = len(den)
    assert den[-1] == 1
    q = [0] * (len(num) - ld + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + ld - 1]
        q[i] = c
        if c:
            for j in range(ld):
                num[i + j] -= c * den[j]
    assert all(v == 0 for v in num), "division not exact"
    return q


_cyc = {}


def cyclo(d):
    """Phi_d as a list of Python ints, low degree first, from x^d - 1 = prod_{e | d} Phi_e"""
    if d in _cyc:
        return _cyc[d]
    p = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            p = polydiv_exact(p, cyclo(e))
    _cyc[d] = p
    return p


def phi(d):
    return sum(1 for k in range(1, d + 1) if math.gcd(k, d) == 1)


def residues_mod_cyclo(d, wanted):
    """dict k -> remainder of x^k modulo Phi_d (numpy int64 vector of length phi(d)), for k in wanted (0 <= k < d)"""
    P = cyclo(d)
    deg = len(P) - 1
    assert deg == phi(d)
    low = np.array(P[:-1], dtype=np.int64)  # Phi_d = x^deg + low
    v = np.zeros(deg, dtype=np.int64)
    out = {}
    wanted = set(wanted)
    if deg == 0:
        raise ValueError
    # x^0
    v[0] = 1
    if 0 in wanted:
        out[0] = v.copy()
    for k in range(1, d):
        top = int(v[-1])
        v = np.roll(v, 1)
        v[0] = 0
        if top:
            v = v - top * low  # x^deg = -low
        if k in wanted:
            out[k] = v.copy()
    # sanity: x^d = 1 modulo Phi_d
    top = int(v[-1])
    w = np.roll(v, 1)
    w[0] = 0
    if top:
        w = w - top * low
    one = np.zeros(deg, dtype=np.int64)
    one[0] = 1
    assert (w == one).all(), "x^d != 1 mod Phi_d"
    return out


def all_signings(m):
    """array (2^m, m) of +1/-1 as int8; signing number s has sign -1 on element i iff bit i of s is set"""
    s = np.arange(1 << m, dtype=np.int64)
    E = np.empty((1 << m, m), dtype=np.int8)
    for i in range(m):
        E[:, i] = 1 - 2 * ((s >> i) & 1)
    return E


def bad_masks(B, n, chunk=1 << 14, floatcheck=True):
    """returns dict d -> boolean array over all 2^m signings: bad at d.  Also checks, for every d,
    a floating evaluation at exp(2 pi i / d) against the exact answer (a second road, not exact)."""
    m = len(B)
    assert n % 2 == 1
    E = all_signings(m)
    N = 1 << m
    masks = {}
    info = {}
    for d in divisors(n):
        res = [b % d for b in B]
        if d == 1:
            M = np.ones((1, m), dtype=np.int64)
        else:
            R = residues_mod_cyclo(d, res)
            M = np.stack([R[r] for r in res], axis=1)  # phi(d) x m
        # drop zero rows and duplicate rows (exact, harmless)
        M = np.unique(M, axis=0)
        M = M[np.any(M != 0, axis=1)] if np.any(M != 0) else M[:1]
        maxabs = int(np.abs(M).sum(axis=1).max()) if M.size else 0
        assert maxabs < 2 ** 40
        Mf = M.astype(np.float64).T.copy()  # m x rows
        bad = np.empty(N, dtype=bool)
        ch = max(256, min(chunk, (1 << 24) // max(1, M.shape[0])))
        for a in range(0, N, ch):
            Ec = E[a:a + ch].astype(np.float64)
            Pm = Ec @ Mf
            bad[a:a + ch] = ~np.any(Pm != 0.0, axis=1)
        # exact int64 recheck on a sample of signings and on every signing found bad (bad ones are few or many;
        # recheck all found bad if at most 400000, else a sample)
        idx = np.flatnonzero(bad)
        if len(idx) > 400000:
            idx = idx[:: max(1, len(idx) // 400000)]
        if len(idx):
            Pi = E[idx].astype(np.int64) @ M.T
            assert not np.any(Pi != 0), "float/int disagreement on bad signings"
        rng = np.random.default_rng(12345 + d)
        smp = rng.integers(0, N, size=min(N, 20000))
        Pi = E[smp].astype(np.int64) @ M.T
        assert ((~np.any(Pi != 0, axis=1)) == bad[smp]).all(), "float/int disagreement on a sample"
        fl = None
        if floatcheck:
            z = np.exp(2j * np.pi * np.array(res, dtype=np.float64) / d)
            near = np.empty(N, dtype=bool)
            mn = math.inf
            for a in range(0, N, 1 << 16):
                S = np.abs(E[a:a + (1 << 16)].astype(np.float64) @ z)
                near[a:a + (1 << 16)] = S < 1e-7
                nz = S[S >= 1e-7]
                if nz.size:
                    mn = min(mn, float(nz.min()))
            fl = int((near != bad).sum())
            info[d] = (int(M.shape[0]), maxabs, fl, mn)
        masks[d] = bad
    return masks, info, E


def first_split(B, n):
    """the sizes of the classes modulo 3^j for the least j with 3^j | n at which B meets more than one class;
    (m,) if there is no such level.  Returned sorted, largest first, with the level."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None


def summary(B, n, floatcheck=True):
    masks, info, E = bad_masks(B, n, floatcheck=floatcheck)
    m = len(B)
    N = 1 << m
    anybad = np.zeros(N, dtype=bool)
    least = {}
    for d in sorted(masks):
        new = masks[d] & ~anybad
        least[d] = int(new.sum())
        anybad |= masks[d]
    sums = E.astype(np.int64).sum(axis=1)
    sum0 = sums == 0
    assert (masks[1] == sum0).all()
    out = {
        "m": m, "n": n, "signings": N,
        "bad": int(anybad.sum()),
        "sum0": int(sum0.sum()),
        "outside": int((anybad & ~sum0).sum()),
        "bad_at": {d: int(masks[d].sum()) for d in sorted(masks)},
        "least_divisor": least,
        "first_split": first_split(B, n),
        "info": info,
    }
    return out, masks, anybad, sum0
