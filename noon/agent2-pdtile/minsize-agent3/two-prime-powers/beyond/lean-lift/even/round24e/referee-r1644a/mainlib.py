# Second look: one multiset in the MAIN placement ((8,4,4,4,4) at 5, Y u Z its class of eight), every set from the definition;
# asserts Lemma W7, the cases of Theorem R1644+, Lemma S+ (through the bound of the placement), and what they rest on.
import numpy as np
from math import comb
import refcnt as rc
L7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
A7 = dict(zip(L7, (2048, 1920, 1800, 1792, 1680, 1680, 1584)))
ABOUND = dict(zip(L7, (2056, 1928, 1808, 1800, 1688, 2016, 2016)))
RW7 = dict(zip(L7, (128, 256, 256, 512, 480, 264, 232)))
def Cb(n, k2):
    if k2 % 2: return 0
    k = k2 // 2
    return comb(n, k) if 0 <= k <= n else 0
def Zc(r): return comb(r, r // 2) if r % 2 == 0 else 0
def Wval(s, y, z):
    tot = 0
    for u in (1, -1):
        p = 1; p0 = 1
        for g in range(len(s)):
            c = s[g] - y[g] - z[g]
            p *= sum(Cb(y[g], y[g] + r) * Cb(c, c + 2 * u + r) * Cb(z[g], z[g] + r) for r in range(-4, 5))
            p0 *= Zc(y[g]) * Cb(c, c + 2 * u) * Zc(z[g])
        tot += p - p0
    return tot
def seven_structure(el, n):
    """first live level l of 7 for the multiset; whether it is one full group that is all of it; the classes"""
    k = rc.v_p(n, 7)
    for l in range(1, k + 1):
        groups = {}
        for idx, b in enumerate(el): groups.setdefault(b % 7 ** (l - 1), {}).setdefault(b % 7 ** l, []).append(idx)
        if any(len(g) == 7 for g in groups.values()):
            one = (len(groups) == 1)
            return l, one, groups
    return None, False, None
def csum(s12, pos, lo):
    cols = [p - lo for p in pos]
    return s12[:, cols].sum(axis=1).astype(np.int16) if cols else np.zeros(4096, dtype=np.int16)

def analyze_main(n, C, Y, Z, name, out):
    C = [c % n for c in C]; Y = [c % n for c in Y]; Z = [c % n for c in Z]
    el = C + Y + Z
    j0, cl3 = rc.split3(el, n)
    assert sorted(map(tuple, cl3.values())) == sorted([tuple(range(16)), tuple(range(16, 20)), tuple(range(20, 24))])
    i5, cl5 = rc.level5(el, n)
    sz5 = sorted((len(v) for v in cl5.values()), reverse=True)
    assert sz5 == [8, 4, 4, 4, 4] and sorted(max(cl5.values(), key=len)) == list(range(16, 24)), 'not the main placement'
    divs = rc.divisors(n); s12 = rc.signs(12)
    c2 = np.arange(4096)
    etaidx = (c2 & 15) | ((((c2 >> 4) & 15) ^ 15) << 4); etapidx = (c2 & 15) | ((((c2 >> 8) & 15) ^ 15) << 4)
    sC1 = s12.sum(axis=1).astype(np.int16); sC2 = s12[:, 0:4].sum(axis=1).astype(np.int16)
    sY2 = s12[:, 4:8].sum(axis=1).astype(np.int16); sZ2 = s12[:, 8:12].sum(axis=1).astype(np.int16)
    SC = sC1[:, None] + sC2[None, :]
    eqYZ = (sY2 == sZ2); alleq = (SC == sY2[None, :]) & eqYZ[None, :]
    A = C + Y; Ap = C + Z
    e_list = [e for e in divs if e % 3]
    TA = {e: rc.bad_table(A, e, 12) for e in e_list}; TAp = {e: rc.bad_table(Ap, e, 12) for e in e_list}
    def parts(T):
        N = np.zeros_like(T[1]); E = np.zeros_like(T[1])
        for e in e_list:
            N |= T[e]
            if e > 1 and e % 5: E |= T[e]
        F0 = T[1]; pure = T[5 ** i5] & ~F0
        return N & ~F0, E & ~F0, pure
    NA, EA, PA = parts(TA); NAp, EAp, PAp = parts(TAp)
    assert int(PA.sum()) == 2050 and int(PAp.sum()) == 2050
    assert not (NA & ~PA & ~EA).any() and not (NAp & ~PAp & ~EAp).any()      # Lemma H (2) for (4,4,4,4,4)
    # sums of eta on A: sigma(C) - sigma(Y): code2 of A = C4 bits 0-3, Y bits 4-7 (signs of eta itself)
    s8 = rc.signs(8)
    sA = (s12.sum(axis=1)[:, None] + s8.sum(axis=1)[None, :])
    kindother = int(((EA & ~PA) & (np.abs(sA) != 14)).sum()); kind7 = int(((EA & ~PA) & (np.abs(sA) == 14)).sum())
    kindother_p = int(((EAp & ~PAp) & (np.abs(sA) != 14)).sum())
    F0 = None; N = np.zeros((4096, 4096), dtype=bool); AB = N.copy(); II = N.copy(); III = N.copy(); BAD = N.copy(); keep = {}
    l7, one7, groups7 = seven_structure(el, n)
    for d in divs:
        T = rc.bad_table(el, d, 12)
        v = rc.v_p(d, 3)
        if d == 1: F0 = T.copy()
        if v == 0:
            N |= T
            if d > 1 and d % 5: AB |= T
        elif v == j0: II |= T
        elif v > j0: III |= T
        BAD |= T
        if d == 5 ** i5 or (l7 is not None and d == 7 ** l7): keep[d] = T
    Np = N & ~F0; AB &= ~F0
    E = alleq & (SC != 0); Sp = II & ~F0 & ~alleq; SpN = Sp & ~Np; IIIo = III & ~F0 & ~Np
    assert (E | SpN | IIIo | Np == (BAD & ~F0)).all()
    pureB = keep[5 ** i5] & ~F0
    assert int(pureB.sum()) == 28728
    assert (Np == (pureB | AB)).all(), "N24 (b): N'(B) = Pure u A(B) for (8,4,4,4,4)"
    PF = PA[:, etaidx] & PAp[:, etapidx] & eqYZ[None, :]
    assert int(PF.sum()) == 8194 and not (PF & ~Sp).any()
    R = SpN & ~PF
    r = int(R.sum()); ab = int(AB.sum()); out_ = int((BAD & ~F0).sum())
    assert not (R & ~(EA & ~PA)[:, etaidx]).any(), 'R outside eta in E(A) minus Pure'
    assert not (R & ~(EAp & ~PAp)[:, etapidx]).any(), "R outside eta' in E(A') minus Pure"
    assert r <= 512 and ab <= 2056
    assert int(SpN.sum()) <= 8194 + 512                      # Lemma S (a) = Lemma S+ in the main placement
    assert out_ <= 498506 + r + ab
    res = {'name': name, 'n': n, 'out': out_, 'E': int(E.sum()), 'SN': int(SpN.sum()), 'IIIo': int(IIIo.sum()), 'Np': int(Np.sum()), 'R': r, 'AB': ab, 'purebothN': int((PF & ~Np).sum()), 'kind7_eta': kind7, 'otherkind_eta': kindother, 'l7': l7}
    a7 = int((keep[7 ** l7] & ~F0).sum()) if l7 is not None else 0
    res['A7'] = a7
    lst = None
    if l7 is not None and one7:
        cls = sorted(list(groups7.values())[0].values(), key=lambda v: (-len(v), v))
        s7 = tuple(len(v) for v in cls)
        if all(x % 2 == 0 for x in s7): lst = s7
    if lst is not None:
        y7 = tuple(sum(1 for p in v if 16 <= p < 20) for v in cls); z7 = tuple(sum(1 for p in v if p >= 20) for v in cls)
        W = Wval(lst, y7, z7)
        res.update({'list7': lst, 'y7': y7, 'z7': z7, 'W': W})
        assert a7 == A7[lst], ('A_7 exact', a7, lst)
        assert ab <= ABOUND[lst], ('|A(B)|', ab, lst)
        # the set of the product: for u = 1, -1: sigma(C n g) - sigma(Y n g) = 2u, sigma(Y n g) = sigma(Z n g), not all 0
        D0 = None; cond = np.ones((4096, 4096), dtype=bool); all0 = np.ones(4096, dtype=bool)
        for v in cls:
            a1 = csum(s12, [p for p in v if p < 12], 0); a2 = csum(s12, [p for p in v if 12 <= p < 16], 12)
            yv = csum(s12, [p for p in v if 16 <= p < 20], 12); zv = csum(s12, [p for p in v if p >= 20], 12)
            D = a1[:, None] + (a2 - yv)[None, :]
            if D0 is None: D0 = D; cond &= (np.abs(D0) == 2)
            else: cond &= (D == D0)
            cond &= (yv == zv)[None, :]; all0 &= (yv == 0) & (zv == 0)
        Wset = cond & ~all0[None, :]
        assert int(Wset.sum()) == W, ('W as a number of signings', int(Wset.sum()), W)
        if kindother == 0:
            assert not (R & ~Wset).any(), 'Lemma W7: a signing of R outside the set of the product'
            assert r <= W
        else:
            assert kind7 == 0, 'the kind 7 beside the kinds 11, 13'
            assert r <= 156
        assert r <= max(W, 156) and r <= RW7[lst]
        bound = {L7[0]: 2184, L7[1]: 2184, L7[2]: 2064, L7[3]: 2312, L7[4]: 2200, L7[5]: 2280, L7[6]: 2248}[lst]
        if kindother == 0: assert r + ab <= bound, ('case', lst, r, ab)
    else:
        res['list7'] = None
        assert a7 <= 1024, ('one level of 7, not one of the seven lists', a7)
        assert ab <= 1360, ab
        if kindother == 0: assert r + ab <= 1872
    if kindother: assert r <= 156 and r + ab <= 2212
    assert r + ab <= 2312 and out_ <= 500818
    out.write(repr(res) + '\n'); out.flush()
    return res
