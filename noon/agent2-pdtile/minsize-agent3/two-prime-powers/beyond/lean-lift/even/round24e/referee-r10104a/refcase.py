# Referee: the exact analysis of one pair of classes of ten against Lemma A1010, Lemma A1010+ and the steps of their proofs.
import numpy as np
from refpi import Cls, OST, M10, mnum, v3
INF = 10**9

def pi_parts(cx, cy, t):
    # pairs with a common d of level < t (low) and of level >= t (high); from the definition
    lo = np.zeros((1 << cx.k, 1 << cy.k), dtype=bool); hi = lo.copy()
    for v in range(1, cx.K + 1):
        for e in cx.es:
            bx = cx.bad[(v, e)]; by = cy.bad[(v, e)]
            if not bx.any() or not by.any(): continue
            T = np.outer(bx, by); T &= ~np.outer(cx.bad[(0, e)], cy.bad[(0, e)])
            if v < t: lo |= T
            else: hi |= T
    m = (cx.sig[:, None] + cy.sig[None, :]) != 0
    return lo & m, hi & m

def analyse(X, Y, n, stats=None):
    cx = Cls(X, n); cy = Cls(Y, n)
    if (cx.j or INF) > (cy.j or INF):
        cx, cy = cy, cx; X, Y = Y, X
    jx = cx.j or INF; jy = cy.j or INF
    lo, hi = pi_parts(cx, cy, jy if jy < INF else cx.K + 1)
    P = lo | hi; tot = int(P.sum())
    sx = cx.sig != 0; sy = cy.sig != 0
    A = int(P[sx][:, sy].sum()); Bn = int(P[sx][:, ~sy].sum()); Cn = int(P[~sx][:, sy].sum())
    assert A + Bn + Cn == tot
    npY = int(cy.Np.sum()); npX = int(cx.Np.sum())
    # the facts given
    assert npX <= 2 and npY <= 2
    for c in (cx, cy):
        assert int(c.Ostar.sum()) <= OST[c.split], ("o*", c.C, c.split)
        assert int(c.Zge.sum()) <= M10[c.split], ("M", c.C, c.split)
        assert int(c.III.sum()) <= mnum(c.split), ("m", c.C, c.split)
        assert not (c.W & ~c.Zge).any()
    oY = OST[cy.split]; MY = M10[cy.split]
    info = {}
    # (*) every common d has level >= j_X: the pairs formed from the levels >= j_X alone are all the pairs
    if jx < INF:
        lo2, hi2 = pi_parts(cx, cy, jx)
        assert not lo2.any(), "(*) fails"
    # a signing of N'(X) outside O*(X) has no partner
    lone = cx.Np & ~cx.Ostar
    assert not P[lone].any(), "a signing of N'(X) outside O*(X) has a partner"
    plus = None; mine = None
    if jx == INF:
        case = "K0"; num = 0
    elif jx == jy:
        case = "K1"
        oX = OST[cx.split]; MX = M10[cx.split]
        num = oX * oY + oX * MY + oY * MX
        assert A <= int(cx.Ostar.sum()) * int(cy.Ostar.sum())
        assert Bn <= int(cx.Ostar.sum()) * int(cy.Zge.sum())
        assert Cn <= int(cy.Ostar.sum()) * int(cx.Zge.sum())
        # the pairs lie in the product sets of the proof
        assert not P[~(cx.Ostar | cx.Zge)].any() and not P[:, ~(cy.Ostar | cy.Zge)].any()
    else:
        sp = cx.split; oX = OST[sp]; MX = M10[sp]; mX = mnum(sp)
        # type B: eta in O*(X)
        assert not P[sx & ~cx.Ostar][:, ~sy].any(), "type B with eta outside O*(X)"
        assert Bn <= 252 * int(cx.Ostar.sum())
        # step (a): common d of level >= j_Y, kappa outside F_0: kappa in O*(Y), eta in III(X)
        hiAC = hi[:, sy]
        assert not hiAC[~cx.III].any() and not hi[:, sy & ~cy.Ostar].any(), "step (a)"
        # step (b): common d of level < j_Y, kappa outside F_0: kappa in N'(Y), eta in O*(X) or W(X), eta bad at d and not at e
        loAC = lo[:, sy]
        assert not lo[:, sy & ~cy.Np].any(), "step (b): kappa outside N'(Y)"
        assert not loAC[~(cx.Ostar | cx.W)].any(), "step (b): eta outside O*(X) u W(X)"
        assert A + Cn <= int(cy.Ostar.sum()) * int(cx.III.sum()) + npY * (int(cx.Ostar.sum()) + int(cx.W.sum()))
        info["partners_b"] = [int(lo[:, s].sum()) for s in np.nonzero(cy.Np)[0]]
        if sp != (6, 2, 2):
            case = "K2 X=" + str(sp); num = 252 * oX + oY * mX + npY * (oX + MX)
            if sp == (7, 3):
                T3 = [X[i] for i in cx.classes[1]]; c3 = Cls(T3, n); j3 = c3.j or INF
                # R1066's sentence: bad at a level >= j_X only at j_3
                for v in range(jx, cx.K + 1):
                    if v != j3: assert not cx.L[v].any(), "(7,3): bad at a level other than j_3"
                if j3 < jy:
                    case += " j3<jY"; plus = 252 * 36 + npY * 64
                    assert A + Cn <= npY * (int(cx.Ostar.sum()) + int(cx.W.sum()))
                    mine = plus
                else:
                    case += " j3>=jY"; plus = 36 * MY + 56 * oY + npY * 64
                    assert Bn <= int(cx.Ostar.sum()) * int(cy.Zge.sum())
                    mine = 36 * MY + 56 * oY      # referee: step (b) is empty here
                    assert not lo.any(), "referee's claim: (7,3), j_3 >= j_Y: no pair of step (b)"
        else:
            X6 = [X[i] for i in cx.classes[0]]; c6 = Cls(X6, n); j6 = c6.j or INF
            assert j6 > jx
            R30 = cx.L[jx] & sx
            R8 = cx.III & sx
            assert int(R30.sum()) <= 30 and int(R8.sum()) <= 8 and not (R30 & R8).any()
            assert not (cx.Ostar & ~(R30 | R8)).any()
            assert int(c6.O.sum()) <= 2
            if not c6.O.any():
                case = "K2 X=(6,2,2) (i)"; num = 252 * 30 + 80 * oY + npY * 110
                assert not R8.any()
                for s in np.nonzero(cy.Ostar)[0]:
                    assert int(hi[:, s].sum()) <= 80
                assert A + Cn <= 80 * int(cy.Ostar.sum()) + npY * (int(cx.Ostar.sum()) + int(cx.W.sum()))
            else:
                lv = set()
                for s, l in c6.levels_of(c6.O).items(): lv |= set(l)
                assert len(lv) == 1, "O(X_6) has more than one level"
                v6 = lv.pop(); assert v6 >= j6
                assert int(c6.Zge.sum()) <= 8
                if v6 < jy:
                    case = "K2 X=(6,2,2) (ii)"; num = 252 * 38 + 32 * oY + npY * 118
                    for s in np.nonzero(cy.Ostar)[0]:
                        assert int(hi[:, s].sum()) <= 32
                else:
                    case = "K2 X=(6,2,2) (iii) Y=" + str(cy.split); num = 252 * 30 + 8 * MY + 88 * oY + npY * 118
                    # type B: R_30 with 252, R_8 with Z_>=(Y)
                    assert not P[R8][:, (~sy) & ~cy.Zge].any(), "(iii): a signing of R_8 with a partner outside Z_>=(Y)"
                    assert Bn <= 252 * int(R30.sum()) + int(R8.sum()) * int(cy.Zge.sum())
                    for s in np.nonzero(cy.Ostar)[0]:
                        assert int(hi[:, s].sum()) <= 88
                    # referee's claims: in (iii) a partner of step (b) is bad at level j_X (so at most 110 for each signing of N'(Y))
                    assert not loAC[~cx.L[jx]].any(), "referee's claim on step (b) in (iii)"
                    for q in info["partners_b"]: assert q <= 110
                    if cy.split == (6, 2, 2):
                        plus = 252 * 30 + 8 * 80 + 80 * oY + npY * 118
                        lev = cy.levels_of(cy.Ostar)
                        for s, l in lev.items():
                            assert len([v for v in l if v >= jy]) == 1, "a signing of O*(Y) with two levels"
                            assert int(hi[:, s].sum()) <= 80
                        mine = 10856 + 110 * npY
                    elif cy.split in ((4, 4, 2), (7, 3), (4, 3, 3)):
                        mine = 252 * 30 + 8 * MY + 80 * oY + 110 * npY
                    else:
                        mine = 252 * 30 + 8 * MY + 88 * oY + 110 * npY
    assert tot <= num, ("the number of the case", case, tot, num, X, Y, n)
    assert tot <= 11780
    if plus is not None: assert tot <= plus, ("A1010+", case, tot, plus, X, Y, n)
    assert tot <= 11476
    if mine is not None: assert tot <= mine, ("referee's number", case, tot, mine, X, Y, n)
    assert tot <= 11076, ("referee's 11076", case, tot, X, Y, n)
    info.update(dict(case=case, num=num, plus=plus, mine=mine, tot=tot, A=A, B=Bn, C=Cn, npY=npY, npX=npX,
                     oX=int(cx.Ostar.sum()), oY=int(cy.Ostar.sum()), X=X, Y=Y, jx=jx, jy=jy))
    return info

def pi_minus(cx, cy):
    # R1084's Statement R one size up: the pairs of Pi that have a common d = 3^v e such that the two signings
    # are not both bad at ANY divisor of e (only these can come from a signing of III°)
    P = np.zeros((1 << cx.k, 1 << cy.k), dtype=bool)
    both = {}
    for e in cx.es:
        U = np.zeros_like(P)
        for e1 in cx.es:
            if e % e1 == 0 and cx.bad[(0, e1)].any() and cy.bad[(0, e1)].any():
                U |= np.outer(cx.bad[(0, e1)], cy.bad[(0, e1)])
        both[e] = U
    for v in range(1, cx.K + 1):
        for e in cx.es:
            bx = cx.bad[(v, e)]; by = cy.bad[(v, e)]
            if not bx.any() or not by.any(): continue
            P |= np.outer(bx, by) & ~both[e]
    P &= (cx.sig[:, None] + cy.sig[None, :]) != 0
    return P

def minus_count(X, Y, n):
    cx = Cls(X, n); cy = Cls(Y, n)
    Pm = pi_minus(cx, cy)
    part = sorted(int(Pm[:, s].sum()) for s in np.nonzero(cy.Np)[0]) + sorted(int(Pm[s, :].sum()) for s in np.nonzero(cx.Np)[0])
    return int(Pm.sum()), part
