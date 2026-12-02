"""R20b: the pieces of the row (20,2,2) for a multiset B of twenty-four elements, counted exactly over all 2^24 signings
(cnt24b), with the clauses of the frame ASSERTED on every multiset:
 Proposition 1 (the cover; |T| = 335920; for eps in S': sigma(P) = sigma(P') != sigma(C); eta(eps) in N'(A), eta'(eps) in
   N'(A'), each bad at every e with eps bad at 3^j0*e; eta, eta' at most two-to-one on S', one-to-one where tau != 0),
 Lemma I24 (two signings of S with one eta: tau = 0, eta has opposite signs on P and lies in Exc(A); the same for eta', A'),
 Lemma Q24 (eps in S bad at 3^j0*e: P and P' congruent as multisets modulo e),
 Lemma W (|W| <= 4 X_W; opposite signs on both pairs; the restrictions to C lie in Z(C)).
B must be given as C (twenty elements), then p1, p2, then q, q'.  Signings are numbers: bit j set = sign -1 on element j.
usage: import frame24"""
import numpy as np
import cnt24b as c

MC = (1 << 20) - 1

def order_row(B, n):
    j = 1
    while n % 3 ** j == 0:
        cls = {}
        for x in B: cls.setdefault(x % 3 ** j, []).append(x)
        if len(cls) > 1:
            parts = sorted(cls.values(), key=lambda v: -len(v))
            assert [len(p) for p in parts] == [20, 2, 2], [len(p) for p in parts]
            return parts[0] + parts[1] + parts[2], j
        j += 1
    raise ValueError('one class modulo the full power of 3')

def n_min(mask, es):
    """number of minimal members (under divisibility) of the set of the divisors es[t] with bit t of mask set"""
    mem = [es[t] for t in range(len(es)) if (mask >> t) & 1]
    return sum(1 for e in mem if not any(g != e and e % g == 0 for g in mem))

def side(BA, n):
    """for a multiset A (twenty-two elements): F_0(A), the mask of the divisors e > 1 prime to 3 at which each signing is bad,
    N'(A), Exc(A) (boolean arrays over the 2^22 signings), and the list of those divisors"""
    es = [e for e in c.divisors(n) if e % 3 and e > 1]
    NA = 1 << len(BA)
    F0 = np.zeros(NA, dtype=bool); F0[c.bad_set(BA, 1)] = True
    mask = np.zeros(NA, dtype=np.int64)
    for t, e in enumerate(es): mask[c.bad_set(BA, e)] |= (1 << t)
    Np = (mask != 0) & ~F0
    Exc = np.zeros(NA, dtype=bool)
    vals = np.unique(mask[Np])
    excvals = [int(v) for v in vals if n_min(int(v), es) >= 2]
    if excvals: Exc = Np & np.isin(mask, np.array(excvals, dtype=np.int64))
    return dict(F0=F0, mask=mask, Np=Np, Exc=Exc, es=es)

def zset(C, n):
    """Z(C) for the class C alone, from the definition: bad at some 3^j*e (j >= 1, 3 does not divide e) and at no divisor of e"""
    ds = c.divisors(n); NC = 1 << len(C); sets = {}
    for d in ds:
        a = np.zeros(NC, dtype=bool); a[c.bad_set(C, d)] = True; sets[d] = a
    Z = np.zeros(NC, dtype=bool)
    for e in ds:
        if e % 3 == 0: continue
        low = np.zeros(NC, dtype=bool)
        for g in ds:
            if e % g == 0: low |= sets[g]
        for d in ds:
            if d % 3 == 0 and d % e == 0 and c.factor(d // e).keys() <= {3}: Z |= sets[d] & ~low
    return Z, sets

def analyse(B, n, j0, with_Z=True):
    assert len(B) == 24
    C, P, P2 = B[:20], B[20:22], B[22:24]
    q = 3 ** j0
    assert len({x % q for x in C}) == 1 and len({x % q for x in P}) == 1 and len({x % q for x in P2}) == 1
    assert len({C[0] % q, P[0] % q, P2[0] % q}) == 3 and len({x % (q // 3) for x in B}) == 1
    N = 1 << 24
    F0 = np.zeros(N, dtype=bool); NP = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    AB = np.zeros(N, dtype=bool); P5 = np.zeros(N, dtype=bool); n5 = {}
    badII = {}; first = {}; seen = np.zeros(N, dtype=bool)
    for d in c.divisors(n):
        s = c.bad_set(B, d)
        new = int((~seen[s]).sum())
        if new: first[d] = new
        seen[s] = True
        if d == 1: F0[s] = True
        if d % 3: NP[s] = True
        if d % 3 and d % 5 and d > 1: AB[s] = True
        if d % 3 and d > 1 and set(c.factor(d)) == {5}: n5[d] = s
        elif c.v3(d) == j0: II[s] = True; badII[d] = s
        elif c.v3(d) > j0: III[s] = True
        else: assert NP[s].all()                       # Lemma T, j < j0: bad at 3^j*e gives bad at e
    total = int(seen.sum()); del seen
    NP &= ~F0
    AB &= ~F0
    iII = np.flatnonzero(II & ~F0)
    sC = 20 - 2 * c.popcount(iII, 20); sP = 2 - 2 * c.popcount(iII >> 20, 2); sP2 = 2 - 2 * c.popcount(iII >> 22, 2)
    eq = (sC == sP) & (sC == sP2)
    T = iII[eq]; Sp = iII[~eq]
    assert len(T) == 335920, len(T)
    assert (sP[~eq] == sP2[~eq]).all() and (sP[~eq] != sC[~eq]).all()                # Proposition 1: tau, and tau != sigma(C)
    tauSp = sP[~eq]
    inS = ~NP[Sp]; S = Sp[inS]; tauS = tauSp[inS]
    Wm = III & ~F0 & ~NP; W = np.flatnonzero(Wm)
    # the cover: every bad signing outside F_0 lies in T, S', W or N' by the kinds of the divisors; T, S, W, N' cover it
    cover = np.zeros(N, dtype=bool); cover[T] = True; cover[S] = True; cover |= Wm; cover |= NP
    out_F0 = total - int(F0.sum())
    assert int(cover.sum()) == out_F0
    # the two sides
    A = C + P; A2 = C + P2
    sideA = side(A, n); sideA2 = side(A2, n)
    eta = lambda idx: (idx & ((1 << 22) - 1)) ^ (3 << 20)
    eta2 = lambda idx: (idx & MC) | ((((idx >> 22) & 3) ^ 3) << 20)
    pure = {d: int((~F0[s]).sum()) for d, s in n5.items()}
    for d, s in n5.items(): P5[s] = True
    P5 &= ~F0
    res = dict(AB=int(AB.sum()), pure=pure, NB_is_pure_or_A=bool((NP == (P5 | AB)).all()), total=total, F0=int(F0.sum()), T=len(T), Sp=len(Sp), S=len(S), W=len(W), Np=int(NP.sum()), out_F0=out_F0, first=first, j0=j0)
    for name, sd, f in (('A', sideA, eta), ('A2', sideA2, eta2)):
        e_all = f(Sp)
        assert sd['Np'][e_all].all()                                                   # eta(S') in N'(A)
        for d, s in badII.items():                                                     # bad at 3^j0*e gives eta bad at e
            e = d // q; sd_ = s[np.isin(s, Sp, assume_unique=True)]
            if len(sd_) == 0: continue
            assert e > 1
            t = sd['es'].index(e)
            assert ((sd['mask'][f(sd_)] >> t) & 1).all()
        u, cnt = np.unique(e_all, return_counts=True)
        assert cnt.max(initial=0) <= 2                                                 # at most two-to-one on S'
        assert len(np.unique(e_all[tauSp != 0])) == int((tauSp != 0).sum())            # one-to-one where tau != 0
        eS = f(S); uS, inv, cS = np.unique(eS, return_inverse=True, return_counts=True)
        twice = uS[cS == 2]
        assert (tauS[cS[inv] == 2] == 0).all()                                          # Lemma D*/I24
        b0 = (twice >> 20) & 1; b1 = (twice >> 21) & 1
        assert (b0 != b1).all()                                                         # opposite signs on the pair
        assert sd['Exc'][twice].all()                                                   # eta in Exc(A)
        excP = sd['Exc'] & (((np.arange(1 << 22) >> 20) & 1) != ((np.arange(1 << 22) >> 21) & 1))
        assert len(S) <= int(sd['Np'].sum()) + int(excP.sum())
        res['N' + name] = int(sd['Np'].sum()); res['Exc' + name] = int(sd['Exc'].sum()); res['ExcP' + name] = int(excP.sum())
        res['eta_values_' + name] = len(uS); res['eta_twice_' + name] = len(twice)
    # Lemma Q24
    Sset = np.zeros(N, dtype=bool); Sset[S] = True
    Sdiv = []
    for d, s in badII.items():
        if Sset[s].any():
            e = d // q; Sdiv.append(e)
            assert sorted(x % e for x in P) == sorted(x % e for x in P2), (d, P, P2)
    res['S_divisors'] = sorted(Sdiv)
    # Lemma W
    Xc = np.unique(W & MC); res['XW'] = len(Xc)
    assert len(W) <= 4 * len(Xc)
    if len(W):
        assert (((W >> 20) & 1) != ((W >> 21) & 1)).all() and (((W >> 22) & 1) != ((W >> 23) & 1)).all()
    if with_Z:
        Z, setsC = zset(C, n)
        assert Z[Xc].all()
        res['ZC'] = int(Z.sum())
        res['Xc'] = Xc; res['Z'] = Z
    res.update(dict(B=B, n=n, S_idx=S, tauS=tauS, sideA=sideA, sideA2=sideA2, etaS=eta(S), eta2S=eta2(S), badII=badII, Sset=Sset))
    return res
