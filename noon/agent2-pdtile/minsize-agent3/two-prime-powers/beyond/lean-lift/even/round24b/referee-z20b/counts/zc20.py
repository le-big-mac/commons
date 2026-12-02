# zc20.py -- the counts copy of referee z20b.  An exact counter written from W18's "Setting and words".
# A signing eps of the multiset C on Z_n is bad at d (d | n) iff sum_b eps_b zeta_d^b = 0.
# Exact criterion: Z[Z_d] -> Z[zeta_d] is the tensor over the prime powers q = p^k || d of the maps
# Z[Z_q] -> Z[zeta_q] = Z^(phi(q)):  e_(a + p^(k-1) t) -> f_(a,t) for t < p-1, and -> -sum_t f_(a,t) for t = p-1
# (zeta^(p^(k-1)) is a primitive p-th root w, 1 + w + ... + w^(p-1) = 0, and the zeta^a w^t, t < p-1, are a Z-basis).
# The signings are met in two halves; exact integer vectors are compared (np.unique on the rows), no hashing.
# usage: zc20.py MODULUS b1,b2,...    (10 to 20 elements)
import sys
import numpy as np

def factor(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0: n //= p; k += 1
            f.append((p, k))
        p += 1
    if n > 1: f.append((n, 1))
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n):
        ds = [d * p**i for d in ds for i in range(k + 1)]
    return sorted(ds)

def elem_vec(b, fac):
    v = np.ones(1, dtype=np.int8)
    for p, k in fac:
        q = p**k; r = b % q; pk1 = p**(k - 1)
        a = r % pk1; t = r // pk1
        w = np.zeros((pk1, p - 1), dtype=np.int8)
        if t < p - 1: w[a, t] = 1
        else: w[a, :] = -1
        v = np.multiply.outer(v, w.ravel()).ravel()
    return v

def half_matrix(vecs):
    # row s = sum_i eps_i v_i, eps_i = +1 if bit i of s is set, else -1
    M = np.zeros((1, len(vecs[0]) if vecs else 1), dtype=np.int8)
    for v in vecs:
        M = np.concatenate([M - v, M + v], axis=0)
    return M

def bad_at(C, d, hA):
    """boolean array over the 2^m signings (index s = a + 2^hA * b): bad at d"""
    m = len(C); fac = factor(d)
    vecs = [elem_vec(b, fac) for b in C]
    V = np.stack(vecs); keep = V.any(axis=0)      # columns that are 0 for every element are dropped (exact)
    if not keep.any(): keep[0] = True
    V = V[:, keep]; vecs = [V[i] for i in range(m)]
    MA = half_matrix(vecs[:hA]); MB = half_matrix(vecs[hA:])
    nA = MA.shape[0]; nB = MB.shape[0]
    allr = np.ascontiguousarray(np.concatenate([MA, -MB], axis=0))
    keys = allr.view(np.dtype((np.void, allr.shape[1]))).ravel()
    _, inv = np.unique(keys, return_inverse=True)
    inv = inv.ravel()
    idA = inv[:nA]; idB = inv[nA:]
    order = np.argsort(idB, kind='stable'); sB = idB[order]
    lo = np.searchsorted(sB, idA, 'left'); hi = np.searchsorted(sB, idA, 'right')
    cnt = hi - lo; tot = int(cnt.sum())
    bad = np.zeros(nA * nB, dtype=bool)
    if tot:
        a_idx = np.repeat(np.arange(nA), cnt)
        start = np.cumsum(cnt) - cnt
        pos = np.arange(tot) - np.repeat(start, cnt) + np.repeat(lo, cnt)
        bad[a_idx + nA * order[pos]] = True
    return bad

_pc = None
def popcount(x):
    global _pc
    if _pc is None:
        _pc = np.array([bin(i).count('1') for i in range(1 << 16)], dtype=np.int8)
    return _pc[x & 0xFFFF].astype(np.int16) + _pc[(x >> 16) & 0xFFFF]

def analyze(n, C, want_sets=False):
    C = [b % n for b in C]; m = len(C); hA = m // 2
    a3 = 0; n1 = n
    while n1 % 3 == 0: n1 //= 3; a3 += 1
    es = divisors(n1)
    bad = {d: bad_at(C, d, hA) for d in divisors(n)}
    idx = np.arange(1 << m, dtype=np.int64)
    sig = 2 * popcount(idx) - m
    F0 = (sig == 0)
    assert np.array_equal(F0, bad[1])
    # split level
    j1 = None; classes = None
    for j in range(1, a3 + 1):
        cl = {}
        for i, b in enumerate(C): cl.setdefault(b % 3**j, []).append(i)
        if len(cl) > 1: j1 = j; classes = sorted(cl.values(), key=lambda K: (-len(K), K)); break
    split = tuple(len(K) for K in classes) if classes else (m,)
    # N'
    Nall = np.zeros(1 << m, dtype=bool)
    for e in es:
        if e > 1: Nall |= bad[e]
    Np = Nall & ~F0
    clean = {}
    for e in es:
        c = np.ones(1 << m, dtype=bool)
        for g in divisors(e): c &= ~bad[g]
        clean[e] = c
    Z = np.zeros(1 << m, dtype=bool); ZII = Z.copy(); ZIII = Z.copy()
    II = Z.copy(); III = Z.copy(); Bad3 = Z.copy()
    firstwit = np.zeros(1 << m, dtype=np.int64)
    wits = sorted((3**j * e, j, e) for j in range(1, a3 + 1) for e in es)
    for d, j, e in wits:
        W = bad[d] & clean[e]
        firstwit[W & ~Z] = d
        Z |= W
        if j1 is not None:
            if j == j1: ZII |= W; II |= bad[d]
            elif j > j1: ZIII |= W; III |= bad[d]
        if e == 1: Bad3 |= bad[d]
    Badall = np.zeros(1 << m, dtype=bool)
    for d in bad: Badall |= bad[d]
    res = dict(n=n, m=m, split=split, j1=j1, Z=int(Z.sum()), ZII=int(ZII.sum()), ZIII=int(ZIII.sum()),
               ZII_and_ZIII=int((ZII & ZIII).sum()), Np=int(Np.sum()), Z_in_Np=int((Z & Np).sum()),
               ZIII_in_Np=int((ZIII & Np).sum()), III_out_F0=int((III & ~F0).sum()),
               III_out_F0_Np=int((III & ~F0 & ~Np).sum()), II_out_F0=int((II & ~F0).sum()),
               Bad_out_F0_Np=int((Badall & ~F0 & ~Np).sum()), Bad=int(Badall.sum()), F0=int(F0.sum()),
               Z_pow3=int((Z & Bad3).sum()), Z_nopow3=int((Z & ~Bad3).sum()))
    fw = {}
    u, c = np.unique(firstwit[Z], return_counts=True)
    res['firstwit'] = {int(a): int(b) for a, b in zip(u, c)}
    if classes and len(classes) == 3:
        sums = []
        for K in classes:
            mask = sum(1 << i for i in K)
            sums.append(2 * popcount(idx & mask) - len(K))
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
        E = eq & (sums[0] != 0)
        Sp = II & ~F0 & ~eq
        res.update(E=int(E.sum()), Sp=int(Sp.sum()), sC=int((Sp & ZII).sum()), E_in_Z=int((E & Z).sum()),
                   Z_minus_E_Sp_ZIII=int((Z & ~E & ~(Sp & ZII) & ~ZIII).sum()))
    if want_sets:
        res['_sets'] = dict(Z=Z, ZII=ZII, ZIII=ZIII, Np=Np, F0=F0, III=III, II=II, bad=bad, firstwit=firstwit)
    return res

def show(res):
    keys = ['n', 'm', 'split', 'j1', 'Z', 'ZII', 'ZIII', 'ZII_and_ZIII', 'E', 'E_in_Z', 'Sp', 'sC', 'Z_minus_E_Sp_ZIII',
            'Np', 'Z_in_Np', 'ZIII_in_Np', 'III_out_F0', 'III_out_F0_Np', 'II_out_F0', 'Bad_out_F0_Np', 'Bad', 'F0',
            'Z_pow3', 'Z_nopow3', 'firstwit']
    return '; '.join('%s = %s' % (k, res[k]) for k in keys if k in res)

if __name__ == '__main__':
    n = int(sys.argv[1]); C = [int(x) for x in sys.argv[2].replace('[', '').replace(']', '').split(',')]
    print(sorted(C))
    print(show(analyze(n, C)))
