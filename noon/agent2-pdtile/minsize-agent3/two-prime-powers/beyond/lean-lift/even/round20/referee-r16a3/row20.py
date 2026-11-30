# row20.py -- the pieces of the row (16,2,2) of twenty elements, from the definitions of the text R16a (part 1),
# counted exactly with rc20.py (the referee's own counter); every clause of the referee's part is checked, and a
# failure is RECORDED and printed (the run goes on), so that all failures are seen.
import numpy as np
from collections import Counter
import rc20 as rc

N20H = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808}
PURE = {(4, 4, 4, 4, 4): 2050, (6, 4, 4, 4, 2): 1920, (6, 6, 4, 2, 2): 1800, (8, 4, 4, 2, 2): 1792, (8, 6, 2, 2, 2): 1680}
T20B = {(10, 4, 2, 2, 2): 1904, (12, 2, 2, 2, 2): 1842}
H18 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2)]

def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def split_p(B, n, p):
    """first level i of p at which the list B meets more than one class modulo p^i: (i, dict residue -> positions)"""
    for i in range(1, vp(n, p) + 1):
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % p ** i, []).append(t)
        if len(cl) > 1:
            return i, cl
    return None, None

def one_full_group(B, n, p):
    """(i, sizes largest first, classes) if B lies in one class modulo p^(i-1) and meets all p classes modulo p^i"""
    i, cl = split_p(B, n, p)
    if i is None or len(cl) != p:
        return None
    return i, tuple(sorted((len(v) for v in cl.values()), reverse=True)), list(cl.values())

def has_live(Bl, n, p):
    """is some level of p live for the list Bl (a class modulo p^(i-1) meeting all p classes modulo p^i)?"""
    for i in range(1, vp(n, p) + 1):
        groups = {}
        for b in Bl:
            groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(v) == p for v in groups.values()):
            return True
    return False

def nprime(Bl, n):
    m = len(Bl)
    F0 = rc.sigma(m, range(m)) == 0
    N = np.zeros(1 << m, dtype=bool)
    E = np.zeros(1 << m, dtype=bool)
    for e in rc.divisors(n):
        if e % 3:
            a = rc.bad_at(Bl, e)
            N[a] = True
            if e > 1 and e % 5:
                E[a] = True
    return N & ~F0, E & ~F0

def pieces(B, n, fails, tag=""):
    def chk(cond, msg):
        if not cond:
            fails.append((msg, tag, n, list(B)))
            print("FAILURE:", msg, tag, n, list(B), flush=True)
    j0, cl = split_p(B, n, 3)
    groups = sorted(cl.values(), key=len, reverse=True)
    assert [len(g) for g in groups] == [16, 2, 2], "not of the row"
    B = [B[t] for t in groups[0] + groups[1] + groups[2]]      # C first, then P, then P'
    m = 20
    divs = rc.divisors(n)
    bs = rc.badsets(B, n)
    F0 = rc.sigma(m, range(m)) == 0
    assert (bs[1] == F0).all()
    Z = np.zeros(1 << m, dtype=bool)
    N = Z.copy(); II = Z.copy(); III = Z.copy(); LOW = Z.copy(); BAD = Z.copy()
    for d in divs:
        k = rc.v3(d)
        BAD |= bs[d]
        if k == 0: N |= bs[d]
        elif k < j0: LOW |= bs[d]
        elif k == j0: II |= bs[d]
        else: III |= bs[d]
    NP = N & ~F0
    out = {'j0': j0}
    chk(not (LOW & ~N).any(), "Lemma T: bad below the split level but not in N")
    sC = rc.sigma(m, range(16)); sP = rc.sigma(m, [16, 17]); sP2 = rc.sigma(m, [18, 19])
    eq = (sC == sP) & (sP == sP2)
    T = II & ~F0 & eq
    chk(int(T.sum()) == 22880, "|T| is not 22880")
    chk((T == (eq & ~F0)).all(), "T is not the set of three equal sums other than 0")
    S1 = II & ~F0 & ~eq
    S = S1 & ~NP
    W = III & ~F0 & ~NP
    cover = T | S | W | NP
    chk(((BAD & ~F0) == cover).all(), "the cover is not Bad minus F_0")
    nT, nS, nW, nNP, nBAD = int(T.sum()), int(S.sum()), int(W.sum()), int(NP.sum()), int((BAD & ~F0).sum())
    out.update(T=nT, S1=int(S1.sum()), S=nS, W=nW, NP=nNP, BAD=nBAD)
    out['TandNP'] = int((T & NP).sum()); out['TandW'] = int((T & W).sum()); out['SandW'] = int((S & W).sum())
    out['sumpieces'] = nT + nS + nW + nNP
    # X_W and s_C
    idxW = np.nonzero(W)[0]
    cW = np.unique(idxW & 0xFFFF)
    XW = len(cW)
    out['XW'] = XW
    chk(nW <= 4 * XW, "|W| > 4 X_W")
    C = B[:16]
    j1, clC = split_p(C, n, 3)
    splitC = tuple(sorted((len(v) for v in clC.values()), reverse=True)) if j1 else (16,)
    out['splitC'] = splitC
    sCn = 0; S1C = 0
    if splitC == (6, 6, 4):
        IIC = np.zeros(1 << 16, dtype=bool)
        for d in divs:
            if rc.v3(d) == j1:
                IIC[rc.bad_at(C, d)] = True
        F0C = rc.sigma(16, range(16)) == 0
        g = sorted(clC.values(), key=len, reverse=True)
        s1, s2, s3 = rc.sigma(16, g[0]), rc.sigma(16, g[1]), rc.sigma(16, g[2])
        S1Cset = IIC & ~F0C & ~((s1 == s2) & (s2 == s3))
        S1C = int(S1Cset.sum())
        sCn = int(S1Cset[cW].sum())
        chk(S1C <= 18, "|S'(C)| > 18 (T16's Lemma E664 (1))")
    out['sC'] = sCn; out['S1C'] = S1C
    chk(XW <= 2208 + sCn, "X_W > 2208 + s_C")
    chk(sCn <= 18, "s_C > 18")
    bound = {(10, 4, 2): 2208, (6, 6, 4): 2208 + sCn, (12, 2, 2): 2202, (8, 6, 2): 2168, (8, 4, 4): 2168, (11, 5): 2092}.get(splitC, 2028)
    chk(XW <= bound, "X_W above the number of Lemma W20 for the 3-split %s" % (splitC,))
    if splitC == (10, 4, 2) and not has_live(C, n, 5):
        chk(XW <= 2160, "REFEREE'S CLAIM (E): C of 3-split (10,4,2) without a live level of 5 has X_W > 2160")
        out['XW1042nolive'] = XW
    # A, A' and the maps eta, eta'
    A = B[:18]; A2 = B[:16] + B[18:20]
    NA, EA = nprime(A, n); NA2, EA2 = nprime(A2, n)
    out['EA'] = int(EA.sum()); out['EA2'] = int(EA2.sum())
    chk(out['EA'] <= 32 and out['EA2'] <= 32, "T18's Lemma N18 (a): E(A) above 32")
    nA, nA2 = int(NA.sum()), int(NA2.sum())
    out['nA'] = nA; out['nA2'] = nA2
    chk(nA <= 544 and nA2 <= 544, "N'(A) above 544")
    idxS1 = np.nonzero(S1)[0]
    eta = (idxS1 & 0x3FFFF) ^ (3 << 16)
    eta2 = (idxS1 & 0xFFFF) | ((((idxS1 >> 18) & 3) ^ 3) << 16)
    chk(NA[eta].all() and NA2[eta2].all(), "Proposition 1: eta or eta' of a signing of S' not in N'")
    idxS = np.nonzero(S)[0]
    e1 = np.unique((idxS & 0x3FFFF) ^ (3 << 16)); e2 = np.unique((idxS & 0xFFFF) | ((((idxS >> 18) & 3) ^ 3) << 16))
    out['etaS'] = (len(e1), len(e2))
    chk(nS <= 544, "|S| > 544")
    chk(nS <= 2 * min(nA, nA2), "|S| > 2 min N'(A)")
    chk(2 * len(e1) >= nS and 2 * len(e2) >= nS, "eta more than two-to-one on S")
    # Theorem R20 (i)
    chk(nBAD <= 22880 + 8832 + 4 * sCn + nS + nNP, "Theorem R20 (i): more than 22880 + 8832 + 4 s_C + |S| + |N'|")
    chk(nBAD <= 32328 + nNP, "more than 32328 + |N'|")
    chk(nBAD <= 34434, "MORE THAN 34434 OUTSIDE SUM 0")
    # the structure of 5
    fg = one_full_group(B, n, 5)
    kind = 'other'
    if fg is not None:
        i5, sizes, cls = fg
        out['s5'] = (i5, sizes)
        if sizes in N20H:
            kind = sizes
            chk(nNP <= N20H[sizes], "Lemma N20h: N' above its number for %s" % (sizes,))
            if sizes != (4, 4, 4, 4, 4):
                chk(nBAD <= 34376, "Theorem R20 (iii): more than 34376")
            # pure signings of level i: five equal sums other than 0
            sums = [rc.sigma(m, c) for c in cls]
            five = np.ones(1 << m, dtype=bool)
            for t in range(1, 5):
                five &= (sums[t] == sums[0])
            five &= ~F0
            chk(int(five.sum()) == PURE[sizes], "five equal sums: not the number of Lemma N20h")
            chk(not (five & ~NP).any(), "five equal sums not in N'")
            out['E'] = int((NP & ~five).sum())
            chk(out['E'] <= 128, "N' minus five equal sums above 128")
        elif sizes in T20B:
            kind = sizes
            chk(nNP <= T20B[sizes], "T20's Lemma N20 (b): N' above its number for %s" % (sizes,))
    else:
        i5, cl5 = split_p(B, n, 5)
        out['s5'] = ('not one full group', i5, tuple(sorted((len(v) for v in cl5.values()), reverse=True)) if i5 else ())
    out['kind'] = kind
    if kind not in N20H:
        chk(nNP <= 2106, "HYPOTHESIS H: N' above 2106 outside the five lists")
        if kind == 'other':
            chk(nNP <= 2076, "T20's Lemma N20 (c): N' above 2076")
        chk(4 * sCn + nS + nNP <= 2722, "4 s_C + |S| + |N'| > 2722 outside the five lists")
    if kind == (4, 4, 4, 4, 4):
        chk(4 * sCn + nS <= 544, "Lemma H20 (c): 4 s_C + |S| > 544")
        meets = all(any(t < 16 for t in c) for c in cls)
        where = {}
        for ci, c in enumerate(cls):
            for t in c:
                where[t] = ci
        pin = where[16] == where[17]; p2in = where[18] == where[19]
        fill = pin and p2in and where[16] == where[18]
        out['Cmeets5'] = meets; out['PP2fill'] = fill; out['pairs_in_class'] = (pin, p2in)
        chk(meets or fill, "C misses a class but P and P' do not fill one")
        if S1C > 0:
            chk(meets, "Lemma H20 (a): S'(C) not empty but C misses a class of 5")
        if sCn > 0:
            chk(meets, "Lemma H20 (a): s_C > 0 but C misses a class of 5")
        if meets:
            if pin and p2in:
                chk(nS <= 64, "Lemma H20 (b): |S| > 64 with each pair inside a class")
                iS = np.nonzero(S)[0]
                inE = EA[(iS & 0x3FFFF) ^ (3 << 16)]; inE2 = EA2[(iS & 0xFFFF) | ((((iS >> 18) & 3) ^ 3) << 16)]
                chk(inE.all() and inE2.all(), "REFEREE'S CLAIM (E): a signing of S with eta outside E(A) or eta' outside E(A')")
                chk(nS <= 32, "REFEREE'S CLAIM (E): |S| > 32 with each pair inside a class and C meeting all five")
                out['Hb'] = ('64', nS)
            else:
                chk(nS <= 68, "Lemma H20 (b): |S| > 68")
                out['Hb'] = ('68', nS)
                if not p2in: chk(nA <= 34, "Lemma V18 for A (sizes (4,4,4,3,3)): N'(A) > 34")
                if not pin: chk(nA2 <= 34, "Lemma V18 for A': N'(A') > 34")
        if nBAD == 34434:
            # Remark R20''
            f7 = one_full_group(B, n, 7)
            fA7 = one_full_group(A, n, 7); fA27 = one_full_group(A2, n, 7)
            chk(fill, "R20'': 34434 but P and P' do not fill a class of 5")
            if f7 is not None:
                l7 = f7[0]
                chk(len({b % 7 ** l7 for b in B[16:20]}) == 1, "REFEREE'S CLAIM (E): 34434 but P and P' are not in one class modulo 7^l")
                out['same7'] = len({b % 7 ** l7 for b in B[16:20]}) == 1
            chk(sCn == 0 and nS == 544 and XW == 2208 and nNP == 2178, "R20'': 34434 with other pieces")
            chk(splitC in [(6, 6, 4), (10, 4, 2)], "R20'': 34434 with another 3-split of C")
            chk(f7 is not None and f7[1] == (4, 4, 4, 2, 2, 2, 2), "R20'': 34434 but B not (4,4,4,2,2,2,2) at 7")
            chk(fA7 is not None and fA7[1] == (4, 4, 2, 2, 2, 2, 2) and fA27 is not None and fA27[1] == (4, 4, 2, 2, 2, 2, 2),
                "R20'': 34434 but A or A' not (4,4,2,2,2,2,2) at 7")
            fA5 = one_full_group(A, n, 5); fA25 = one_full_group(A2, n, 5)
            chk(fA5[1] == (4, 4, 4, 4, 2) and fA25[1] == (4, 4, 4, 4, 2) and nA == 544 and nA2 == 544, "R20'': A, A' not (4,4,4,4,2) with 544")
    # Lemma I20 (b): |S| <= N'(A) when A is one full group with sizes in H18 (injective)
    fA = one_full_group(A, n, 5); fA2 = one_full_group(A2, n, 5)
    if fA is not None and fA[1] in H18:
        chk(len(e1) == nS and nS <= nA, "Lemma I20 (b): eta not injective on S or |S| > N'(A), A heavy")
    elif fA2 is not None and fA2[1] in H18:
        chk(len(e2) == nS and nS <= nA2, "Lemma I20 (b): eta' not injective on S or |S| > N'(A'), A' heavy")
    else:
        chk(nS <= 518, "Lemma I20 (b): |S| > 518 with neither A nor A' heavy")
    if not (fA is not None and fA[1] in H18):
        out['A_not_heavy'] = True
    out['B'] = B
    return out

if __name__ == "__main__":
    import time
    t0 = time.time()
    fails = []
    B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
    print(pieces(B, 2835, fails, "brief"), "%.1f s" % (time.time() - t0))
    t0 = time.time()
    BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
    print(pieces(BX, 15015, fails, "B_X"), "%.1f s" % (time.time() - t0))
    print("failures:", len(fails))
