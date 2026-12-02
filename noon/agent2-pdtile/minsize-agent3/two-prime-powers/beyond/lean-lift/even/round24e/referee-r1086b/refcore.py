# Referee's own exact counter, from the definition.  Exact integer arithmetic:
# zeta_d^b is written in the tensor basis of Z[zeta_d] = (x) Z[x_p]/Phi_{p^k}(x_p); a signing is bad at d
# exactly if the integer vector of its sum is 0.  Two halves are met by exact comparison of the vectors (bytes).
import numpy as np
from math import comb

def factor(n):
    f = []; q = 2
    while q * q <= n:
        if n % q == 0:
            k = 0
            while n % q == 0:
                n //= q; k += 1
            f.append((q, k))
        q += 1
    if n > 1:
        f.append((n, 1))
    return f

def divisors(n):
    ds = [1]
    for q, k in factor(n):
        ds = [d * q ** t for d in ds for t in range(k + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v

def signs(h):
    idx = np.arange(1 << h)[:, None]
    return (((idx >> np.arange(h)) & 1) * 2 - 1).astype(np.int16)

def colterms(b, pf):
    terms = {(): 1}
    for (q, k) in pf:
        m = q ** k; r = b % m; s = m // q; ph = m - s
        if r < ph:
            comp = [(r, 1)]
        else:
            j = r - ph
            comp = [(t * s + j, -1) for t in range(q - 1)]
        terms = {key + (i,): c * sg for key, c in terms.items() for (i, sg) in comp}
    return terms

def matrix(elems, d):
    pf = factor(d)
    cols = [colterms(b % d, pf) for b in elems]
    keys = sorted(set().union(*[set(c.keys()) for c in cols]))
    index = {k: i for i, k in enumerate(keys)}
    M = np.zeros((len(keys), len(elems)), dtype=np.int16)
    for j, c in enumerate(cols):
        for key, v in c.items():
            M[index[key], j] += v
    M = np.unique(M, axis=0)
    M = M[np.any(M != 0, axis=1)]
    return M

def badat(elems, d, h1):
    # boolean array [2^h1, 2^(m-h1)] of the signings bad at d (index bit t = sign of element t, 1 = plus)
    M = matrix(elems, d)
    h2 = len(elems) - h1
    L = signs(h1) @ M[:, :h1].T
    R = -(signs(h2) @ M[:, h1:].T)
    A = np.ascontiguousarray(np.vstack([L, R]).astype(np.int16))
    v = A.view(np.dtype((np.void, A.dtype.itemsize * A.shape[1]))).ravel()
    _, inv = np.unique(v, return_inverse=True)
    inv = inv.ravel()
    li = inv[:L.shape[0]]; ri = inv[L.shape[0]:]
    return li[:, None] == ri[None, :]

def brute_badat(elems, d):
    # slow independent check for small sets: complex floating point (used only to test badat)
    import cmath
    m = len(elems); out = []
    z = cmath.exp(2j * cmath.pi / d)
    for s in range(1 << m):
        t = sum((1 if (s >> k) & 1 else -1) * z ** (elems[k] % d) for k in range(m))
        out.append(abs(t) < 1e-9)
    return np.array(out)

def halfsums(h, idxs):
    S = signs(h)
    return S[:, idxs].sum(axis=1).astype(np.int16) if len(idxs) else np.zeros(1 << h, dtype=np.int16)

def nprime(A, Z, n):
    # N'(A u Z): boolean [2^|A|, 2^|Z|]; bad at some e | n, e > 1, 3 not | e, and sum not 0
    el = list(A) + list(Z)
    out = np.zeros((1 << len(A), 1 << len(Z)), dtype=bool)
    for e in divisors(n):
        if e > 1 and e % 3:
            out |= badat(el, e, len(A))
    sA = signs(len(A)).sum(axis=1); sZ = signs(len(Z)).sum(axis=1)
    out &= (sA[:, None] + sZ[None, :]) != 0
    return out

def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

def splitlevel(elems, n, q):
    # first level j >= 1 at which the elements meet more than one class modulo q^j (None if never)
    j = 1
    while n % (q ** j) == 0:
        if len(set(b % q ** j for b in elems)) > 1:
            return j
        j += 1
    return None

def analyse(X, Y, Z, n, want_first=False):
    # X, Y, Z: the three classes of B at its split level of 3 (10, 8, 6 elements)
    B = list(X) + list(Y) + list(Z)
    assert len(X) == 10 and len(Y) == 8 and len(Z) == 6
    j0 = splitlevel(B, n, 3)
    assert j0 is not None
    q = 3 ** j0
    assert len(set(b % q for b in X)) == 1 and len(set(b % q for b in Y)) == 1 and len(set(b % q for b in Z)) == 1
    assert len({X[0] % q, Y[0] % q, Z[0] % q}) == 3
    h = 12
    S = signs(12)
    aX = S[:, :10].sum(axis=1); aY = S[:, 10:12].sum(axis=1)
    bY = S[:, :6].sum(axis=1); bZ = S[:, 6:].sum(axis=1)
    sX = np.broadcast_to(aX[:, None], (4096, 4096)).astype(np.int8)
    sY = (aY[:, None] + bY[None, :]).astype(np.int8)
    sZ = np.broadcast_to(bZ[None, :], (4096, 4096)).astype(np.int8)
    N = np.zeros((4096, 4096), dtype=bool); LOW = N.copy(); II = N.copy(); III = N.copy()
    allbad = N.copy(); first = {}
    for d in divisors(n):
        bd = badat(B, d, h)
        v = v3(d)
        if want_first:
            first[d] = int((bd & ~allbad).sum())
        allbad |= bd
        if v == 0: N |= bd
        elif v < j0: LOW |= bd
        elif v == j0: II |= bd
        else: III |= bd
    F0 = (sX.astype(np.int16) + sY + sZ) == 0
    assert not (F0 & ~N).any()
    Np = N & ~F0
    eq = (sX == sY) & (sY == sZ)
    E = eq & (sX != 0)
    Sp = II & ~F0 & ~eq
    IIIo = III & ~F0 & ~Np
    res = dict(n=n, j0=j0, bad=int(allbad.sum()), F0=int(F0.sum()), Np=int(Np.sum()), E=int(E.sum()), Sp=int(Sp.sum()),
               III=int((III & ~F0).sum()), IIIo=int(IIIo.sum()))
    res['low_in_N'] = not (LOW & ~N).any()
    res['E_in_II'] = not (E & ~II).any()
    res['cover_equal'] = bool(((allbad & ~F0) == (E | Sp | IIIo | Np)).all())
    res['disjoint'] = (int((Sp & Np).sum()), int((Sp & IIIo).sum()), int((E & Np).sum()), int((E & IIIo).sum()), int((E & Sp).sum()))
    res['union'] = int((allbad & ~F0).sum())
    SXm = Sp & (sY == sZ); SYm = Sp & (sX == sZ); SZm = Sp & (sX == sY); Dm = Sp & (sX != sY) & (sY != sZ) & (sX != sZ)
    res['SX'] = int(SXm.sum()); res['SY'] = int(SYm.sum()); res['SZ'] = int(SZm.sum()); res['D'] = int(Dm.sum())
    assert res['SX'] + res['SY'] + res['SZ'] + res['D'] == res['Sp']
    if want_first:
        res['first'] = {d: c for d, c in first.items() if c}
    # the unions
    NXZ = nprime(X, Z, n); NYZ = nprime(Y, Z, n)
    res['nXZ'] = int(NXZ.sum()); res['nYZ'] = int(NYZ.sum())
    sZ6 = signs(6).sum(axis=1)
    w8 = np.array([p(8, int(s)) for s in sZ6]); w10 = np.array([p(10, int(s)) for s in sZ6])
    cXZ = NXZ.sum(axis=0); cYZ = NYZ.sum(axis=0)
    res['wX'] = int((cXZ * w8).sum()); res['wY'] = int((cYZ * w10).sum()); res['pairs'] = int((cXZ * cYZ).sum())
    # Statement C86 for the two unions, on every signing of S'
    ii, jj = np.nonzero(Sp)
    iX = ii & 1023; iY = (ii >> 10) | ((jj & 63) << 2); iZ = jj >> 6
    a = sX[ii, jj]; b = sY[ii, jj]; c = sZ[ii, jj]
    okX = NXZ[iX, 63 - iZ] | (a == c); okY = NYZ[iY, 63 - iZ] | (b == c)
    res['C86_XZ'] = bool(okX.all()); res['C86_YZ'] = bool(okY.all())
    # (a)
    res['a_ok'] = (res['SX'] <= res['wX'] <= 70 * res['nXZ'] and res['SY'] <= res['wY'] <= 252 * res['nYZ']
                   and res['SZ'] + res['D'] <= res['pairs'] and 2 * res['pairs'] <= res['nXZ'] * res['nYZ']
                   and res['nXZ'] <= 136 and res['nYZ'] <= 34)
    # heavy?
    i5 = splitlevel(B, n, 5)
    res['heavy'] = False
    if i5 is not None:
        m5 = 5 ** i5
        cl = sorted(set(b % m5 for b in B))
        sizes = [sum(1 for b in B if b % m5 == c) for c in cl]
        if len(cl) == 5 and all(s % 2 == 0 for s in sizes):
            res['heavy'] = True; res['i5'] = i5
            kX = tuple(sum(1 for b in X if b % m5 == c) for c in cl)
            kY = tuple(sum(1 for b in Y if b % m5 == c) for c in cl)
            kZ = tuple(sum(1 for b in Z if b % m5 == c) for c in cl)
            res['list'] = tuple(sorted(sizes, reverse=True)); res['k'] = (kX, kY, kZ)
            # N_5 of the unions at 5^i: bad at 5^i, sum not 0
            def n5set(A, kA):
                el = list(A) + list(Z)
                bd = badat(el, m5, len(A))
                SA = signs(len(A)); SZ_ = signs(6)
                tot = SA.sum(axis=1)[:, None] + SZ_.sum(axis=1)[None, :]
                bd = bd & (tot != 0)
                # the set with five equal class sums 2u
                eqs = np.ones(bd.shape, dtype=bool); ref = None
                for c in cl:
                    ia = [t for t, b in enumerate(A) if b % m5 == c]; iz = [t for t, b in enumerate(Z) if b % m5 == c]
                    sc = (SA[:, ia].sum(axis=1) if ia else np.zeros(1 << len(A), dtype=np.int64))[:, None] + \
                         (SZ_[:, iz].sum(axis=1) if iz else np.zeros(64, dtype=np.int64))[None, :]
                    if ref is None:
                        ref = sc; eqs &= (np.abs(sc) == 2)
                    else:
                        eqs &= (sc == ref)
                return bd, eqs
            res['n5'] = {}
            for name, A, kA, NA in (('XZ', X, kX, NXZ), ('YZ', Y, kY, NYZ)):
                bd, eqs = n5set(A, kA)
                const = np.zeros(bd.shape, dtype=bool); const[0, 0] = True; const[-1, -1] = True
                res['n5'][name] = dict(n5=int(bd.sum()), fiveeq=int(eqs.sum()), same=bool((bd == eqs).all()),
                                       outside=int((NA & ~bd).sum()), outside_nonconst=int((NA & ~bd & ~const).sum()),
                                       n5_in_N=bool(not (bd & ~NA).any()))
    return res
