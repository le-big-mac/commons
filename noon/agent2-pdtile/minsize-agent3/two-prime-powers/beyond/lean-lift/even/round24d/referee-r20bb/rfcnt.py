"""Referee r20bb: exact counter, written from the definition (no import of any other counter).
A signing eps of B is bad at d iff sum_b eps_b zeta_d^b = 0.  Let v(r) = sum of eps_b over b = r mod d (a function on Z_d).
Its Fourier coefficient at k is the sum at zeta_d^k.  The operator (p - S_p), S_p v(r) = sum_j v(r + j d/p), multiplies the
coefficient at k by p if p does not divide k and by 0 if it does; so  prod_{p | d} (p - S_p) v = 0  (an identity of integer
functions on Z_d) iff all coefficients at units vanish iff eps is bad at d (the sum has rational coefficients, so one primitive
root is as good as all).  Each value of that function is an integer linear form in the signs.  The forms are evaluated exactly:
one form on all 2^m signings by low half + high half, the rest on the survivors; ALL forms are verified on the survivors
(float64 products of integers below 2^53: exact)."""
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items(): ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def forms(B, d):
    """integer matrix (rows: forms) whose common zeros are the signings bad at d"""
    m = len(B)
    supp = np.array(sorted(set(b % d for b in B)), dtype=np.int64)
    pos = {int(r): k for k, r in enumerate(supp)}
    f = np.zeros((len(supp), m), dtype=np.int64)
    for i, b in enumerate(B): f[pos[b % d], i] = 1
    for p in factor(d):
        step = d // p
        cos = supp % step; order = np.argsort(cos, kind='stable')
        uc, starts = np.unique(cos[order], return_index=True)
        cs = np.add.reduceat(f[order], starts, axis=0)                      # the sums over the cosets of the subgroup of order p
        new = (step * np.arange(p)[:, None] + uc[None, :]).ravel()          # ascending
        g = -np.tile(cs, (p, 1))
        g[np.searchsorted(new, supp)] += p * f
        supp, f = new, g
    f = f[np.any(f != 0, axis=1)]
    if len(f) == 0: return f
    return np.unique(f, axis=0)

PR = 2147483629
def pick(M):
    """indices of rows independent modulo a prime (so independent over Q); a heuristic choice only: exactness comes from the
    verification of ALL rows on the survivors"""
    A = (M % PR).astype(np.int64); alive = np.ones(len(A), dtype=bool); chosen = []
    for c in range(A.shape[1]):
        cand = np.nonzero(alive & (A[:, c] != 0))[0]
        if len(cand) == 0: continue
        k = int(cand[0]); chosen.append(k); alive[k] = False
        inv = pow(int(A[k, c]), PR - 2, PR)
        fac = (A[:, c] * inv) % PR
        fac[k] = 0
        lo = fac & 0xFFFF; hi = fac >> 16
        row = A[k]
        t = (hi[:, None] * row[None, :]) % PR
        t = ((t << 16) + lo[:, None] * row[None, :]) % PR
        A = (A - t) % PR
    return chosen

def signs(idx, m):
    return (((idx[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.float64)

def bad_at(B, d):
    """sorted array of the indices s (bit i of s set: sign +1 on B[i]) of the signings bad at d"""
    m = len(B); M = forms(B, d)
    if len(M) == 0: return np.arange(1 << m, dtype=np.int64)
    if len(M) > 300:
        sub = np.linspace(0, len(M) - 1, 300).astype(np.int64); ch = [int(sub[k]) for k in pick(M[sub])]
    else: sub = None; ch = pick(M)
    lo_bits = m // 2; hi_bits = m - lo_bits
    sl = np.arange(1 << lo_bits, dtype=np.int64); sh = np.arange(1 << hi_bits, dtype=np.int64)
    # up to three chosen rows in one key: exact, since |value of row i| <= s_i < K_i / 2
    L = np.zeros(1 << lo_bits, dtype=np.int64); H = np.zeros(1 << hi_bits, dtype=np.int64); scale = 1; used = 0
    for k in ch[:3]:
        r = M[k]; s_i = int(np.abs(r).sum()); K = 2 * s_i + 1
        if scale * K >= 1 << 61: break
        l = np.zeros(1 << lo_bits, dtype=np.int64); h = np.zeros(1 << hi_bits, dtype=np.int64)
        for i in range(lo_bits): l += r[i] * (((sl >> i) & 1) * 2 - 1)
        for i in range(hi_bits): h += r[lo_bits + i] * (((sh >> i) & 1) * 2 - 1)
        L += scale * l; H += scale * h; scale *= K; used += 1
    assert used >= 1
    order = np.argsort(L, kind='stable'); Ls = L[order]
    a = np.searchsorted(Ls, -H, side='left'); b = np.searchsorted(Ls, -H, side='right')
    cnt = b - a; tot = int(cnt.sum())
    if tot == 0: return np.zeros(0, dtype=np.int64)
    hi_rep = np.repeat(sh, cnt)
    start = np.repeat(a, cnt); off = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    idx = (hi_rep << lo_bits) | order[start + off]
    stages = [M[ch[used:]]]
    if sub is not None: stages.append(M[sub])
    if len(M) > used: stages.append(M)                                       # ALL rows: this is what makes the set exact
    for stage in stages:
        if len(idx) == 0 or len(stage) == 0: continue
        R = stage.astype(np.float64).T                                       # m x rows
        chunk = max(1000, 4000000 // max(1, R.shape[1])); keep = []
        for s in range(0, len(idx), chunk):
            part = idx[s:s + chunk]
            ok = ~np.any(signs(part, m) @ R != 0, axis=1)
            keep.append(part[ok])
        idx = np.concatenate(keep)
    idx.sort()
    return idx

def bad_float(B, d):
    """for testing on small multisets: floating point, every signing"""
    m = len(B); z = np.exp(2j * np.pi * (np.array(B) % d) / d)
    idx = np.arange(1 << m, dtype=np.int64)
    val = signs(idx, m) @ z
    return idx[np.abs(val) < 1e-7]
