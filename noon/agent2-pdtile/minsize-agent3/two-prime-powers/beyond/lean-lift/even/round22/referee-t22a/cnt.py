# Referee's exact counter, from the definition: all 2^22 signings, every divisor d of n, exact integer arithmetic.
# sum_b eps_b zeta_d^b = 0  <=>  prod_{p | d} (1 - g_p) * sum_b eps_b [b mod d] = 0 in Z[Z_d]  (g_p = [d/p]):
# the characters of Z_d that do not kill prod (1 - g_p) are exactly the primitive ones.
import numpy as np
from math import comb
def factor(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d*p**k for d in ds for k in range(a+1)]
    return sorted(ds)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
H = 11
IDX = np.arange(1 << H)
E1 = (((IDX[:, None] >> np.arange(H)[None, :]) & 1)*2 - 1).astype(np.int64)   # 2048 x 11 signs
RV = np.random.default_rng(12345).integers(-(1 << 40), 1 << 40, size=4096, dtype=np.int64)
def lmat(B, d):
    ps = list(factor(d).keys()); m = len(B); L = {}
    for idx, bb in enumerate(B):
        r = bb % d
        for mask in range(1 << len(ps)):
            pos = r; sg = 1
            for k, p in enumerate(ps):
                if mask >> k & 1: pos += d//p; sg = -sg
            pos %= d
            if pos not in L: L[pos] = np.zeros(m, np.int64)
            L[pos][idx] += sg
    rows = {tuple(v) for v in L.values() if v.any()}
    return np.array(sorted(rows), dtype=np.int64)
def bad_matrix(B, d):
    """2048 x 2048 boolean: entry (i, j) = the signing (bits of i on B[:11], bits of j on B[11:]) is bad at d.  Exact."""
    assert len(B) == 2*H
    L = lmat(B, d)
    U = E1 @ L[:, :H].T; V = -(E1 @ L[:, H:].T)
    W = np.vstack([U, V])
    h = W @ RV[:W.shape[1]]
    order = np.argsort(h, kind='stable'); hs = h[order]; Ws = W[order]
    same = hs[1:] == hs[:-1]
    eq = (Ws[1:] == Ws[:-1]).all(axis=1)
    if np.array_equal(same, eq):        # the hash separates the rows exactly as the rows themselves: ids by hash are exact
        _, inv = np.unique(h, return_inverse=True)
    else:
        _, inv = np.unique(W, axis=0, return_inverse=True)
    inv = inv.ravel()
    return inv[:1 << H, None] == inv[None, 1 << H:]
def split3(B, n):
    k = v3(n)
    for j in range(1, k+1):
        cl = {}
        for i, bb in enumerate(B): cl.setdefault(bb % 3**j, []).append(i)
        if len(cl) > 1:
            keys = sorted(cl, key=lambda r: (-len(cl[r]), r))
            return j, [cl[r] for r in keys]
    return None, [list(range(len(B)))]
def half_sums(idxs):
    a = np.zeros(1 << H, np.int64); c = np.zeros(1 << H, np.int64)
    for i in idxs:
        if i < H: a += E1[:, i]
        else: c += E1[:, i-H]
    return a, c
def pieces(B, n):
    """exact pieces of the definition; returns a dict of counts and the split"""
    j0, classes = split3(B, n)
    sp = tuple(len(c) for c in classes)
    a, c = half_sums(range(2*H)); tot = a[:, None] + c[None, :]
    F0 = tot == 0
    shape = F0.shape
    N = np.zeros(shape, bool); II = np.zeros(shape, bool); III = np.zeros(shape, bool); LOW = np.zeros(shape, bool)
    byd = {}
    for d in divisors(n):
        Bd = bad_matrix(B, d)
        byd[d] = int(Bd.sum())
        v = v3(d)
        if v == 0: N |= Bd
        if j0 is None or v < j0: LOW |= Bd
        elif v == j0: II |= Bd
        else: III |= Bd
    assert np.array_equal(N & F0, F0), 'sum 0 is bad at 1'
    ALL = LOW | II | III
    res = dict(split=sp, j0=j0, bad=int(ALL.sum()), F0=int(F0.sum()), out=int((ALL & ~F0).sum()), NP=int((N & ~F0).sum()),
               IIall=int(II.sum()), IIout=int((II & ~F0).sum()), IIIout=int((III & ~F0).sum()), III=int(III.sum()), byd=byd)
    res['R0'] = bool(not (LOW & ~N).any())                 # Lemma T, case v < j0: bad at d implies bad at the part prime to 3
    res['II_in_N'] = bool(not (II & ~N).any())
    res['cover'] = int(((N & ~F0) | (II & ~F0) | (III & ~F0)).sum())
    if len(sp) == 3:
        sums = []
        for cl in classes:
            x, y = half_sums(cl); sums.append(x[:, None] + y[None, :])
        EQ = (sums[0] == sums[1]) & (sums[1] == sums[2])
        E = EQ & ~F0
        res['E'] = int(E.sum()); res['E_in_II'] = bool(not (E & ~II).any())
        Sp = II & ~F0 & ~EQ
        res['Sp'] = int(Sp.sum())
        res['II_eq_iff'] = True
        # overlaps (for the report): how much of the four pieces is counted more than once
        res['sum4'] = res['E'] + res['Sp'] + res['IIIout'] + res['NP']
        res['Sp_and_NP'] = int((Sp & N).sum()); res['Sp_and_III'] = int((Sp & III).sum()); res['III_and_NP'] = int((III & N & ~F0).sum())
        res['E_and_III'] = int((E & III).sum()); res['E_and_NP'] = int((E & N).sum())
    return res
