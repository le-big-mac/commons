# Referee's own exact counter, from the definition: a signing is bad at d iff sum eps_b zeta_d^b = 0,
# i.e. iff its integer coordinate vector in the tensor power basis of Z[zeta_d] is 0.
# Meet in the middle on a set of columns that spans the column space (checked exactly by an integer kernel).
import numpy as np
from fractions import Fraction
from math import lcm
PR = 2147483647
def factorize(n):
    f = []; p = 2
    while p*p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0: n //= p; k += 1
            f.append((p,k))
        p += 1
    if n > 1: f.append((n,1))
    return f
def divisors(n):
    ds = [1]
    for p,k in factorize(n):
        ds = [d*p**j for d in ds for j in range(k+1)]
    return sorted(ds)
_TAB = {}
def table_q(p,k):
    if (p,k) not in _TAB:
        q = p**k; ph = (p-1)*p**(k-1); T = np.zeros((q,ph), dtype=np.int64)
        for r in range(q):
            if r < ph: T[r,r] = 1
            else:
                for m in range(p-1): T[r, r-ph+m*p**(k-1)] = -1
        _TAB[(p,k)] = T
    return _TAB[(p,k)]
def vecs(elems, d):
    fac = factorize(d); out = []
    for b in elems:
        v = np.ones(1, dtype=np.int64)
        for p,k in fac: v = np.kron(v, table_q(p,k)[b % p**k])
        out.append(v)
    return np.array(out, dtype=np.int64)
_RND = np.random.default_rng(12345).integers(1, 2**40, size=64, dtype=np.int64) | 1
def kernel_int(P):
    # integer basis of {k : k.P = 0}, P m x r, exact (Fractions)
    m, r = P.shape
    A = [[Fraction(int(P[i,j])) for i in range(m)] for j in range(r)]  # r x m
    piv = []; row = 0
    for c in range(m):
        pr = None
        for i in range(row, r):
            if A[i][c] != 0: pr = i; break
        if pr is None: continue
        A[row], A[pr] = A[pr], A[row]
        inv = 1/A[row][c]; A[row] = [x*inv for x in A[row]]
        for i in range(r):
            if i != row and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f*yv for x,yv in zip(A[i], A[row])]
        piv.append(c); row += 1
        if row == r: break
    free = [c for c in range(m) if c not in piv]
    K = []
    for f in free:
        k = [Fraction(0)]*m; k[f] = Fraction(1)
        for i,c in enumerate(piv): k[c] = -A[i][f]
        L = 1
        for x in k: L = lcm(L, x.denominator)
        K.append([int(x*L) for x in k])
    return K, len(piv)
def colbasis(V):
    m, N = V.shape
    nz = np.nonzero(np.any(V != 0, axis=0))[0]
    W = V[:, nz]
    h = (W * _RND[:m, None]).sum(axis=0)
    _, first = np.unique(h, return_index=True)
    U = W[:, np.sort(first)]
    M = U.T % PR
    used = np.zeros(M.shape[0], dtype=bool); piv = []
    for c in range(m):
        col = M[:, c].copy(); col[used] = 0
        w = np.nonzero(col)[0]
        if len(w) == 0: continue
        r = int(w[0]); piv.append(r); used[r] = True
        inv = pow(int(M[r,c]), PR-2, PR)
        fac = (M[:, c] * inv) % PR; fac[r] = 0
        M = (M - (fac[:, None] * M[r][None, :]) % PR) % PR
    assert not M[~used].any()
    P = U[:, piv]
    K, rk = kernel_int(P)
    assert rk == len(piv), (rk, len(piv))
    if K:
        Km = np.array(K, dtype=np.int64)
        assert np.abs(Km).max() < 2**40
        assert not (Km @ V).any(), 'kernel check failed'   # exact: kernel of the chosen columns kills every column
    return P
_SG = {}
def signs(h):
    if h not in _SG:
        x = np.arange(1 << h)[:, None]
        _SG[h] = (1 - 2*((x >> np.arange(h)[None, :]) & 1)).astype(np.int64)
    return _SG[h]
def bad_codes(elems, d):
    # all signings (codes: bit k set = sign -1 on element k) of elems that are bad at d
    m = len(elems); h = m // 2
    P = colbasis(vecs(elems, d))
    r = P.shape[1]
    H1 = signs(h) @ P[:h]; H2 = -(signs(m-h) @ P[h:])
    allH = np.ascontiguousarray(np.vstack([H1, H2]).astype(np.int16))
    keys = allH.view(np.dtype((np.void, 2*r))).ravel()
    _, inv = np.unique(keys, return_inverse=True)
    inv = np.asarray(inv).ravel()
    id1 = inv[:len(H1)]; id2 = inv[len(H1):]
    order2 = np.argsort(id2, kind='stable'); id2s = id2[order2]
    lo = np.searchsorted(id2s, id1, 'left'); hi = np.searchsorted(id2s, id1, 'right')
    cnt = hi - lo; tot = int(cnt.sum())
    if tot == 0: return np.zeros(0, dtype=np.int64)
    i1 = np.repeat(np.arange(len(H1)), cnt)
    off = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    i2 = order2[np.repeat(lo, cnt) + off]
    return i1 + (i2 << h)
PC = np.array([bin(x).count('1') for x in range(1 << 16)], dtype=np.int8)
def sigma(codes, mask, size):
    c = codes & mask
    return (size - 2*(PC[c & 0xFFFF].astype(np.int16) + PC[c >> 16])).astype(np.int8)
def classes(elems, q):
    d = {}
    for i,b in enumerate(elems): d.setdefault(b % q, []).append(i)
    return d
def first_level(elems, p, n):
    # least i >= 1 such that elems meet more than one class modulo p^i (None if none within n)
    i = 1
    while n % p**i == 0:
        if len(classes(elems, p**i)) > 1: return i
        i += 1
    return None
def union_masks(A, n, i5):
    m = len(A); F0 = np.zeros(1 << m, dtype=bool); Nn = F0.copy(); EE = F0.copy(); Pu = F0.copy(); P7 = F0.copy()
    per = {}
    for e in divisors(n):
        if e % 3 == 0: continue
        c = bad_codes(A, e); per[e] = c
        if e == 1: F0[c] = True; continue
        Nn[c] = True
        if e % 5 != 0: EE[c] = True
        if i5 is not None and e == 5**i5: Pu[c] = True
    return F0, Nn & ~F0, EE & ~F0, Pu, per
def analyse(B, n, detail=False):
    assert len(B) == 24
    C = list(range(16)); Y = list(range(16,20)); Z = list(range(20,24))
    j0 = first_level(B, 3, n); assert j0 is not None
    cl = classes(B, 3**j0)
    assert sorted(map(tuple, cl.values())) == sorted([tuple(C), tuple(Y), tuple(Z)]), 'first split is not (16,4,4) in the order C,Y,Z'
    full = 1 << 24
    F0 = np.zeros(full, dtype=bool); Bad = F0.copy(); Nm = F0.copy(); A15 = F0.copy(); II = F0.copy(); III = F0.copy()
    perII = {}; nbad = {}
    for d in divisors(n):
        c = bad_codes(B, d); nbad[d] = len(c)
        Bad[c] = True
        if d == 1: F0[c] = True; continue
        if d % 3 != 0:
            Nm[c] = True
            if d % 5 != 0: A15[c] = True
        elif d % 3**(j0+1) == 0: III[c] = True
        elif d % 3**j0 == 0: II[c] = True; perII[d // 3**j0] = c
    codes = np.arange(full)
    sC = sigma(codes, 0xFFFF, 16); sY = sigma(codes, 0xF0000, 4); sZ = sigma(codes, 0xF00000, 4)
    eq = (sC == sY) & (sY == sZ)
    nF = ~F0
    Np = Nm & nF; AB = A15 & nF
    E = eq & (sC != 0)
    Sp = II & nF & ~eq
    SpN = Sp & ~Np
    IIIo = III & nF & ~Np
    res = {'n': n, 'j0': j0, 'bad': int(Bad.sum()), 'F0': int(F0.sum()), 'out': int((Bad & nF).sum()), 'E': int(E.sum()), 'Sp': int(Sp.sum()),
           'SpN': int(SpN.sum()), 'IIIo': int(IIIo.sum()), 'Np': int(Np.sum()), 'AB': int(AB.sum())}
    res['cover_ok'] = bool(np.array_equal(Bad & nF, E | SpN | IIIo | Np))
    res['E_all_bad'] = bool(not (E & ~Bad).any())
    res['overlaps'] = (int((E & Np).sum()), int((E & IIIo).sum()), int((SpN & IIIo).sum()))
    # structure at 5
    i5 = first_level(B, 5, n) if n % 5 == 0 else None
    heavy = False; s = y = z = None
    if i5 is not None:
        c5 = classes(B, 5**i5)
        if len(c5) == 5 and all(len(v) % 2 == 0 for v in c5.values()):
            heavy = True
            keys = sorted(c5, key=lambda k: -len(c5[k]))
            s = tuple(len(c5[k]) for k in keys)
            y = tuple(sum(1 for x in c5[k] if x in Y) for k in keys)
            z = tuple(sum(1 for x in c5[k] if x in Z) for k in keys)
    res.update(heavy=heavy, i5=i5, s=s, y=y, z=z)
    if i5 is not None:
        pc = bad_codes(B, 5**i5); pm = np.zeros(full, dtype=bool); pm[pc] = True
        res['pureB'] = int((pm & nF).sum())
    # structure at 7
    if n % 7 == 0:
        l7 = first_level(B, 7, n)
        res['l7'] = l7
        if l7 is not None:
            c7 = classes(B, 7**l7)
            res['list7'] = tuple(sorted((len(v) for v in c7.values()), reverse=True))
    # the unions
    A = B[:20]; A2 = B[:16] + B[20:24]
    sc = np.nonzero(SpN)[0]
    eta = (sc & 0xFFFF) | ((((~sc) >> 16) & 0xF) << 16)
    eta2 = (sc & 0xFFFF) | ((((~sc) >> 20) & 0xF) << 16)
    sig_eta = sC[sc].astype(np.int16) - sY[sc]
    out = {}
    pur = []
    for name, AA, et, Zmask, Zidx in (('A', A, eta, 0xF00000, Z), ('A2', A2, eta2, 0xF0000, Y)):
        F0A, NA, EA, PuA, perA = union_masks(AA, n, i5)
        res[name+'_Np'] = int(NA.sum()); res[name+'_E'] = int(EA.sum()); res[name+'_pure'] = int((PuA & ~F0A).sum())
        res[name+'_W_ok'] = bool(NA[et].all())
        inE = EA[et]; pu = PuA[et]; pur.append(pu)
        RA = inE & ~pu
        res[name+'_R'] = int(RA.sum())
        res[name+'_inE'] = int(inE.sum())
        res[name+'_other'] = int((~inE & ~pu).sum())    # eta neither in E(A) nor pure: T_A (or a union that is not heavy)
        k14 = RA & (np.abs(sig_eta) == 14)
        res[name+'_R14'] = int(k14.sum()); res[name+'_Rnot14'] = int((RA & ~k14).sum())
        if detail: res[name+'_R14codes'] = sc[k14].copy()
        res[name+'_Rsums'] = dict(zip(*[x.tolist() for x in np.unique(np.abs(sig_eta[RA]), return_counts=True)]))
        if k14.any():
            u, cts = np.unique(et[k14], return_counts=True)
            res[name+'_maxmult14'] = int(cts.max()); res[name+'_n_eta14'] = int(len(u))
        else:
            res[name+'_maxmult14'] = 0; res[name+'_n_eta14'] = 0
        if (RA & ~k14).any():
            u, cts = np.unique(et[RA & ~k14], return_counts=True)
            res[name+'_maxmult_other'] = int(cts.max()); res[name+'_n_eta_other'] = int(len(u))
        # number of signings of E(AA) by |sum|
        ec = np.nonzero(EA)[0]
        sg = 20 - 2*(PC[ec & 0xFFFF].astype(np.int16) + PC[ec >> 16])
        res[name+'_Esums'] = dict(zip(*[x.tolist() for x in np.unique(np.abs(sg), return_counts=True)]))
        res[name+'_E14'] = int((np.abs(sg) == 14).sum())
        # first live level of 7 of AA (as a class count: least l with 7 occupied subclasses in some group), and Z's classes modulo 7^l
        if n % 7 == 0:
            lA = None; l = 1
            while n % 7**l == 0:
                grp = classes(AA, 7**(l-1))
                if any(len(set(AA[i] % 7**l for i in g)) == 7 for g in grp.values()): lA = l; break
                l += 1
            res[name+'_l7'] = lA
            if lA is not None:
                zc = {}
                for i in Zidx: zc[B[i] % 7**lA] = zc.get(B[i] % 7**lA, 0) + 1
                res[name+'_zlist7'] = tuple(sorted(zc.values(), reverse=True))
                # "every e prime to 3 with eps bad at 3^j0 e is a multiple of 7^l" for the signings of R14
                if k14.any():
                    m14 = np.zeros(full, dtype=bool); m14[sc[k14]] = True
                    viol = 0
                    for e, cc in perII.items():
                        if e % 7**lA != 0: viol += int(m14[cc].sum())
                    res[name+'_R14_e_not_mult'] = viol
    pb = pur[0] & pur[1]
    res['pure_both'] = int(pb.sum()); res['R'] = int((~pb).sum())
    if detail: res['nbad'] = nbad
    return res
