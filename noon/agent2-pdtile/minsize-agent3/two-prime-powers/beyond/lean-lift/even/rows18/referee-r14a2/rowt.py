# rowt.py -- the statements of the referee's part against exact counts, for one multiset with first split (14,2,2).
import numpy as np
from rc import *

# T14's table of Theorem A14, typed by the referee from fifteen/t14/result.final.md: II \ F_0 and III \ F_0 "in
# themselves" (for two classes the bracketed number; for (10,2,2) the bracketed numbers 436, 160).
T14 = {(14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (12, 1, 1): (330, 0), (11, 3): (0, 468), (11, 2, 1): (0, 0),
       (10, 4): (12, 240), (10, 3, 1): (276, 0), (10, 2, 2): (436, 160), (9, 5): (52, 570), (9, 4, 1): (254, 0),
       (9, 3, 2): (176, 252), (8, 6): (0, 316), (8, 5, 1): (260, 0), (8, 4, 2): (460, 96), (8, 3, 3): (276, 172),
       (7, 7): (64, 462), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256), (7, 4, 3): (312, 216), (6, 6, 2): (450, 120),
       (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192)}


def analyze(B, n):
    """returns (record, failures); None if the first split is not (14,2,2)."""
    m = len(B)
    j0, cls = split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (14, 2, 2):
        return None
    fails = []

    def chk(cond, name):
        if not cond:
            fails.append(name)

    pc = pieces(B, n)
    tab, F0, N, II, III, BAD = pc['tab'], pc['F0'], pc['N'], pc['II'], pc['III'], pc['BAD']
    ds = divisors(n)
    C, P, P2 = cls
    sC, sP, sP2 = sig(m, C), sig(m, P), sig(m, P2)
    rec = {'j0': j0}
    # Lemma T
    chk(not (BAD & ~(F0 | N | II | III)).any(), 'LemmaT-cover')
    # Proposition 1
    chk(bool((sP[II] == sP2[II]).all()), 'P1-sigmaP=sigmaP2-on-II')
    T = II & ~F0 & (sC == sP) & (sP == sP2)
    Sp = II & ~F0 & ~T
    Np = N & ~F0
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    rec.update(T=int(T.sum()), S1=int(Sp.sum()), S=int(S.sum()), W1=int((III & ~F0).sum()), W=int(W.sum()),
               NP=int(Np.sum()), BAD=int((BAD & ~F0).sum()), ALL=int(BAD.sum()))
    chk(rec['T'] <= 6006, 'P1-T<=6006')
    chk(not (BAD & ~F0 & ~(T | S | W | Np)).any(), 'P1-cover')
    rec['III_in_NP'] = int((III & ~F0 & Np).sum())
    # N'(A), N'(A'); eta, eta'
    idxSp = np.nonzero(Sp)[0]
    idxS = np.nonzero(S)[0]
    es = [d for d in ds if d % 3]
    for name, PP in (('A', P), ('A2', P2)):
        posA = C + PP
        nA, NpA, tabA = nprime([B[i] for i in posA], n)
        rec['n' + name] = nA
        flip = (1 << 14) | (1 << 15)
        eta = submask(idxSp, posA) ^ flip
        chk(bool(NpA[eta].all()), 'P1-eta-in-Nprime(%s)' % name)
        for e in es:
            if 3 ** j0 * e in tab:
                hit = tab[3 ** j0 * e][idxSp]
                chk(bool(tabA[e][eta[hit]].all()), 'P1-eta-bad-at-e(%s)' % name)
        etaS = submask(idxS, posA) ^ flip
        chk(len(np.unique(etaS)) == len(idxS), 'I-injective(%s)' % name)
        chk(len(idxS) <= nA, 'I-S<=Nprime(%s)' % name)
        # S' itself: is eta injective on S' (it need not be)?
        rec['S1inj' + name] = int(len(np.unique(eta)) == len(idxSp))
    chk(rec['S'] <= 136, 'I-S<=136')
    # Lemma W
    idxW = np.nonzero(W)[0]
    cW = submask(idxW, C)
    XW = len(np.unique(cW))
    rec['XW'] = XW
    chk(len(idxW) <= 4 * XW, 'W-|W|<=4XW')
    Cl = [B[i] for i in C]
    pcC = pieces(Cl, n)
    j1, clsC = pcC['j0'], pcC['cls']
    sizesC = tuple(len(c) for c in clsC)
    rec['splitC'] = sizesC
    rec['j1'] = j1
    a2 = int((pcC['II'] & ~pcC['F0']).sum())
    a3 = int((pcC['III'] & ~pcC['F0']).sum())
    a23 = int(((pcC['II'] | pcC['III']) & ~pcC['F0']).sum())
    rec.update(IIC=a2, IIIC=a3, II_IIIC=a23, BADC=int((pcC['BAD'] & ~pcC['F0']).sum()))
    chk(a2 <= T14[sizesC][0], 'T14-colII-%s' % (sizesC,))
    chk(a3 <= T14[sizesC][1], 'T14-colIII-%s' % (sizesC,))
    chk(rec['BADC'] <= 614, 'T14-614')
    tabC = pcC['tab']
    # (star): eps in W bad at d = 3^j e, j > j0: c is bad at no divisor of e
    low = 0
    Y1, Y2, Y3 = [], [], []
    for d in ds:
        j = v3(d)
        if j <= j0:
            continue
        hit = idxW[tab[d][idxW]]
        if len(hit) == 0:
            continue
        c = submask(hit, C)
        e = d // 3 ** j
        chk(bool(tabC[d][c].all()), 'W-c-bad-at-d')
        for g in divisors(e):
            chk(not tabC[g][c].any(), 'W-star')
        if j1 is None or j < j1:
            low += len(hit)
        elif j == j1:
            if sizesC == (10, 2, 2):
                C10, Q, Q2 = clsC
                s10, sQ, sQ2 = sig(14, C10)[c], sig(14, Q)[c], sig(14, Q2)[c]
                chk(bool((sQ == sQ2).all()), 'W2-sigmaQ=sigmaQ2')
                eq = (s10 == sQ) & (sQ == sQ2)
                Y1.append(c[eq])
                Y2.append(c[~eq])
            else:
                chk(len(sizesC) == 3, 'W-j=j1-two-classes')
        else:
            Y3.append(c)
    chk(low == 0, 'W-j<j1')
    if sizesC != (10, 2, 2):
        chk(XW <= 570, 'W-XW<=570')
        if len(sizesC) == 2:
            chk(XW <= a3, 'W-XW<=III(C)')
        elif len(sizesC) == 3:
            chk(XW <= a2 + a3, 'W-XW<=II+III(C)')
        else:
            chk(XW == 0, 'W-XW=0-for-(14)')
    else:
        C10, Q, Q2 = clsC
        un = lambda L: np.unique(np.concatenate(L)) if L else np.zeros(0, dtype=np.int64)
        y1, y2, y3 = un(Y1), un(Y2), un(Y3)
        nQ = nprime([Cl[i] for i in C10 + Q], n)[0]
        nQ2 = nprime([Cl[i] for i in C10 + Q2], n)[0]
        mQ = min(nQ, nQ2)
        rec.update(Y1=len(y1), Y2=len(y2), Y3=len(y3), nQ=nQ, nQ2=nQ2, mQ=mQ)
        chk(len(y1) <= 420, 'W1-420')
        chk(len(y2) <= nQ, 'W2-Y<=nQ')
        chk(len(y2) <= nQ2, 'W2-Y<=nQ2')
        chk(mQ <= 8, 'N12-8')
        chk(len(np.unique(submask(y2, C10 + Q))) == len(y2), 'W2-theta-injective(Q)')
        chk(len(np.unique(submask(y2, C10 + Q2))) == len(y2), 'W2-theta-injective(Q2)')
        chk(len(y3) <= 152, 'W3-152')
        chk(XW <= 572 + mQ, 'W-XW<=572+mQ')
        chk(rec['W'] <= 4 * (572 + mQ), 'W-|W|<=4(572+mQ)')
        # the class of ten
        D = [Cl[i] for i in C10]
        pcD = pieces(D, n)
        t10 = int(((pcD['II'] | pcD['III']) & ~pcD['F0']).sum())
        rec['t10'] = t10
        rec['split10'] = tuple(len(c) for c in pcD['cls'])
        chk(t10 <= 38, '10plus-38')
        if len(y3):
            c10 = np.unique(submask(y3, C10))
            chk(bool(((pcD['II'] | pcD['III']) & ~pcD['F0'])[c10].all()), 'W3-c10-in-II-III')
            rec['Y3_10'] = len(c10)
    chk(rec['W'] <= 2320, 'W-2320')
    chk(rec['BAD'] <= 8974, 'R-8974')
    return rec, fails


if __name__ == '__main__':
    import sys
    named = [(2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
             (8505, [7, 7, 77, 77, 171, 171, 3285, 3285, 3546, 3546, 4185, 4185, 5922, 5922, 6273, 6273, 7299, 7299])]
    for n, B in named:
        r = analyze(B, n)
        print(n, B)
        print('  ', r[0])
        print('   failures:', r[1], ' false positives of the screen so far:', FALSEPOS[0])
