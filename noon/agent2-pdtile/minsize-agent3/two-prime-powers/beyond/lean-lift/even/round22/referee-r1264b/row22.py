"""Referee: a multiset of twenty-two elements with first split (12,6,4): E, S' (by the three kinds), III°, N'(B) from the
definitions; Lemma B22 (1), (3) and Theorem R1264 asserted.  Counter: cnt.py (mine)."""
import sys, time
import numpy as np
from math import comb
import cnt

W = {0: 20, 2: 15, -2: 15, 4: 6, -4: 6}


def split3(B):
    j = 1
    while True:
        cl = {}
        for pos, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(pos)
        if len(cl) > 1:
            return j, cl
        j += 1
        if j > 12:
            return None, None


def sub_index(idx, positions, flip):
    """index of the signing of the sub-multiset (positions in order), with the signs of the positions in flip negated"""
    out = np.zeros(idx.shape, dtype=np.int64)
    for k, p in enumerate(positions):
        bit = (idx >> p) & 1
        if p in flip:
            bit = 1 - bit
        out |= bit << k
    return out


def analyse(B, n, verbose=True, want_hist=False):
    t0 = time.time()
    m = len(B)
    assert m == 22
    j0, cl = split3(B)
    sizes = sorted((len(v) for v in cl.values()), reverse=True)
    assert sizes == [12, 6, 4], sizes
    for r in cl:
        pass
    # the three classes are classes modulo 3^j0 inside one class modulo 3^(j0-1)
    assert len({b % 3 ** (j0 - 1) for b in B}) == 1
    by = sorted(cl.values(), key=len, reverse=True)
    X, Y, Z = by
    N = 1 << m
    F0 = np.zeros(N, bool); Nn = np.zeros(N, bool); low = np.zeros(N, bool); II = np.zeros(N, bool); III = np.zeros(N, bool)
    seen = np.zeros(N, bool); hist = {}
    divs = cnt.divisors(n)
    for d in divs:
        idx = cnt.bad_at(B, d)
        if want_hist:
            new = idx[~seen[idx]]
            if new.size:
                hist[d] = int(new.size)
                seen[new] = True
        v = cnt.v3(d)
        if d == 1:
            F0[idx] = True
        if v == 0:
            Nn[idx] = True
        elif v < j0:
            low[idx] = True
        elif v == j0:
            II[idx] = True
        else:
            III[idx] = True
    bad = Nn | low | II | III
    assert not (low & ~Nn).any(), 'Lemma T (v < j0: bad at e) fails'
    sx = cnt.class_sum(m, set(X)); sy = cnt.class_sum(m, set(Y)); sz = cnt.class_sum(m, set(Z))
    assert (F0 == ((sx + sy + sz) == 0)).all()
    eq = (sx == sy) & (sy == sz)
    E = eq & (sx != 0)
    assert int(E.sum()) == 100980
    assert not (E & ~II).any(), 'E not inside II'
    Sp = II & ~F0 & ~eq
    Np = Nn & ~F0
    IIIo = III & ~F0 & ~Np
    out = bad & ~F0
    cover = E | Sp | IIIo | Np
    assert (out == cover).all(), 'cover fails'
    res = dict(bad=int(bad.sum()), out=int(out.sum()), E=int(E.sum()), S=int(Sp.sum()), III=int(IIIo.sum()), N=int(Np.sum()),
               SN=int((Sp & Np).sum()), SIII=int((Sp & IIIo).sum()), EN=int((E & Np).sum()), EIII=int((E & IIIo).sum()),
               SuN=int((Sp | Np).sum()), j0=j0)
    # Lemma B22 (1): the three kinds
    A = sorted(X + Z); A1 = sorted(X + Y); YZ = sorted(Y + Z)
    BA = [B[p] for p in A]; BA1 = [B[p] for p in A1]; BYZ = [B[p] for p in YZ]
    NA = cnt.nprime(BA, n, divs); NA1 = cnt.nprime(BA1, n, divs); NYZ = cnt.nprime(BYZ, n, divs)
    assert int(NYZ.sum()) <= 2 and int(NA.sum()) <= 136 and int(NA1.sum()) <= 544
    # W+(A)
    ia = np.flatnonzero(NA)
    zpos = [A.index(p) for p in Z]
    tau = np.zeros(ia.shape, dtype=np.int64)
    for k in zpos:
        tau -= 2 * ((ia >> k) & 1) - 1
    wts = np.array([W[int(t)] for t in tau], dtype=np.int64)
    Wplus = int((wts + 1).sum()); Wa = int(wts.sum())
    s_idx = np.flatnonzero(Sp)
    Zs, Ys = set(Z), set(Y)
    eta = sub_index(s_idx, A, Zs)       # (eps|X, -eps|Z)
    theta = sub_index(s_idx, A1, Ys)    # (eps|X, -eps|Y)
    th1 = sub_index(s_idx, YZ, Zs)      # (eps|Y, -eps|Z)
    kx, ky, kz = sx[s_idx], sy[s_idx], sz[s_idx]
    ka = (ky == kz)
    assert (kx[ka] != kz[ka]).all()
    assert NA[eta[ka]].all(), 'kind (a): eta not in N\'(A)'
    kb = ~ka
    assert NYZ[th1[kb]].all(), 'kind (b): theta_1 not in N\'(Y u Z)'
    kb1 = kb & NA[eta]
    kb2 = kb & ~NA[eta]
    assert (kx[kb2] == kz[kb2]).all() and (kx[kb2] != ky[kb2]).all()
    assert NA1[theta[kb2]].all(), 'kind (b2): theta not in N\'(A\')'
    na, nb1, nb2 = int(ka.sum()), int(kb1.sum()), int(kb2.sum())
    assert na <= Wa, 'kind (a) above the weight'
    # each eta' serves at most w(tau) signings of kind (a), at most one of (b1); each theta at most one of (b2)
    if na:
        u, c = np.unique(eta[ka], return_counts=True)
        pos = np.searchsorted(ia, u)
        assert (ia[pos] == u).all() and (c <= wts[pos]).all()
    assert np.unique(eta[kb1]).size == nb1 and np.unique(theta[kb2]).size == nb2
    assert nb1 <= int(NA.sum()) and nb2 <= int(NA1.sum())
    res.update(kinds=(na, nb1, nb2), Wplus=Wplus, Wa=Wa, NA=int(NA.sum()), NA1=int(NA1.sum()), NYZ=int(NYZ.sum()))
    assert res['S'] <= Wplus + res['NA1'], 'Lemma B22 (1) fails'
    viol = []
    if Wplus > 2478: viol.append('W+ > 2478')
    if res['S'] > 3022: viol.append("S' > 3022")
    if res['III'] > 18672: viol.append('III° > 18672')
    if res['N'] > 8206: viol.append("N' > 8206")
    if res['out'] > 130880: viol.append('row > 130880')
    if res['bad'] > 836930: viol.append('ABOVE THE RECORD 836930')
    res['viol'] = viol
    res['hist'] = hist
    res['sec'] = round(time.time() - t0, 1)
    if verbose:
        print(f"Z_{n} {sorted(B)}")
        print(f"   bad {res['bad']}, outside F_0 {res['out']} = E {res['E']} + III° {res['III']} + S' {res['S']} + N' {res['N']}"
              f" - overlaps (S'&N' {res['SN']}, S'&III° {res['SIII']}, E&N' {res['EN']}, E&III° {res['EIII']}); |S' u N'| {res['SuN']};"
              f" kinds (a),(b1),(b2) {res['kinds']}; W+(A) {Wplus}, sum of w {Wa}, |N'(A)| {res['NA']}, |N'(A')| {res['NA1']},"
              f" |N'(Y u Z)| {res['NYZ']}; j0 {j0}; {res['sec']} s; violations: {viol if viol else 'none'}")
        if want_hist:
            print('   by the least divisor:', hist)
        sys.stdout.flush()
    return res


def crt(r, q, x, mm):
    return (r * mm * pow(mm, -1, q) + x * q * pow(q, -1, mm)) % (q * mm)


if __name__ == '__main__':
    # Remark L: the planner's multiset of the row on Z_8505 and its lift to Z_93555 (pairs in the eleven classes modulo 11)
    Pl = [1107, 2244, 2826, 3129, 3335, 4550, 5256, 5868, 6115, 6520, 6925]
    B0 = [p for p in Pl for _ in (0, 1)]
    r0 = analyse(B0, 8505, want_hist=True)
    B1 = [crt(p, 8505, a, 11) for p, a in zip(Pl, range(11)) for _ in (0, 1)]
    r1 = analyse(B1, 93555, want_hist=True)
    print('modulo 5:', sorted([sum(1 for b in B1 if b % 5 == r) for r in range(5)], reverse=True),
          'modulo 7:', sorted([sum(1 for b in B1 if b % 7 == r) for r in range(7)], reverse=True),
          'modulo 11:', sorted([sum(1 for b in B1 if b % 11 == r) for r in range(11)], reverse=True))
