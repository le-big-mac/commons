# Referee's analysis of a multiset of twenty elements with first split (10,6,4) or (12,4,4), from the definitions.
import numpy as np
from math import comb
import rfcount as rc

def live5(A, maxlev):
    for i in range(1, maxlev + 1):
        groups = {}
        for b in A: groups.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(s) == 5 for s in groups.values()): return i
    return None

def pow5(n):
    k = 0
    while n % 5 == 0: n //= 5; k += 1
    return k

def struct5(A, i):
    # structure at level i of 5: sizes of subclasses of each group, groups with more than one subclass first
    groups = {}
    for b in A: groups.setdefault(b % 5 ** (i - 1), {}).setdefault(b % 5 ** i, 0)
    for b in A: groups[b % 5 ** (i - 1)][b % 5 ** i] += 1
    return tuple(sorted((tuple(sorted(g.values(), reverse=True)) for g in groups.values()), key=lambda s: (-len(s), s)))

def analyse(B, n, want=(10, 6, 4), fails=None, tag=""):
    # returns dict of exact numbers; appends to fails every violated clause
    if fails is None: fails = []
    m20 = len(B); assert m20 == 20
    N = 1 << 20
    total, bs = rc.count_total(B, n)
    j0, classes = rc.split3(B)
    sizes = tuple(len(c) for c in classes)
    res = {"total": total, "split": sizes, "j0": j0}
    if sizes != want:
        return res
    X, Y, Z = classes
    sX = rc.subset_sum(20, X); sY = rc.subset_sum(20, Y); sZ = rc.subset_sum(20, Z)
    sig = sX + sY + sZ
    F0 = sig == 0
    bad = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); Nn = np.zeros(N, dtype=bool); low = np.zeros(N, dtype=bool)
    for d, b in bs.items():
        bad |= b
        v = rc.v3(d)
        if v == 0 and d > 1: Nn |= b
        elif v == j0: II |= b
        elif v > j0: III |= b
        elif v > 0: low |= b
    assert int(bs[1].sum()) == comb(20, 10) and np.array_equal(bs[1], F0)
    Np = Nn & ~F0
    alleq = (sX == sY) & (sY == sZ)
    E = alleq & ~F0
    Sp = II & ~F0 & ~alleq
    IIIo = III & ~F0 & ~Np
    cover = E | Sp | IIIo | Np
    if not np.array_equal(bad & ~F0, cover): fails.append((tag, "cover", B, n))
    if not np.all(II[E]): fails.append((tag, "E in II", B, n))
    if np.any(low & ~Nn & ~F0): fails.append((tag, "low levels in N", B, n))
    res.update(E=int(E.sum()), S=int(Sp.sum()), IIIo=int(IIIo.sum()), Np=int(Np.sum()), out=int((bad & ~F0).sum()),
               SuN=int((Sp | Np).sum()), disjoint=int(E.sum()) + int(Sp.sum()) + int(IIIo.sum()) + int(Np.sum()) == int((bad & ~F0).sum()))
    m = n
    while m % 3 == 0: m //= 3
    h5 = rc.heavy5(B)
    res["heavy"] = h5
    t = np.nonzero(Sp)[0]
    a_sX, a_sY, a_sZ = sX[t], sY[t], sZ[t]
    if want == (10, 6, 4):
        A = [B[i] for i in X] + [B[i] for i in Z]
        A2 = [B[i] for i in X] + [B[i] for i in Y]
        YZ = [B[i] for i in Y] + [B[i] for i in Z]
        NA, bsA, sA = rc.nprime(A, m); NA2, _, _ = rc.nprime(A2, m); NYZ, _, _ = rc.nprime(YZ, m)
        # tau and weights over N'(A): A is ordered X (10) then Z (4)
        tA = np.nonzero(NA)[0]
        tau = -sum(1 - 2 * ((tA >> k) & 1) for k in range(10, 14)) if len(tA) else np.zeros(0, dtype=np.int64)
        wt = np.array([comb(6, (6 + int(x)) // 2) for x in tau], dtype=np.int64)
        W = int(wt.sum()); Wp = W + len(tA)
        ka = (a_sY == a_sZ); kb1 = (a_sY != a_sZ) & (a_sX != a_sZ); kb2 = (a_sY != a_sZ) & (a_sX == a_sZ)
        if not np.all(ka | kb1 | kb2): fails.append((tag, "kinds not complete", B, n))
        iA = rc.sub_index(t, X + Z, [0] * 10 + [1] * 4)
        iA2 = rc.sub_index(t, X + Y, [0] * 10 + [1] * 6)
        iYZ = rc.sub_index(t, Y + Z, [0] * 6 + [1] * 4)
        if not np.all(NA[iA[ka]]): fails.append((tag, "(a): eta' not in N'(A)", B, n))
        if not np.all(NA[iA[kb1]]): fails.append((tag, "(b1): eta' not in N'(A)", B, n))
        if not np.all(NYZ[iYZ[kb1 | kb2]]): fails.append((tag, "(b): theta1 not in N'(Y u Z)", B, n))
        if not np.all(NA2[iA2[kb2]]): fails.append((tag, "(b2): theta not in N'(A')", B, n))
        # eps given by eta' in (b1), by theta in (b2): injectivity
        if len(np.unique(iA[kb1])) != int(kb1.sum()): fails.append((tag, "(b1) not injective", B, n))
        if len(np.unique(iA2[kb2])) != int(kb2.sum()): fails.append((tag, "(b2) not injective", B, n))
        # (a): number per eta' at most w(tau(eta'))
        if ka.any():
            ia, cnt = np.unique(iA[ka], return_counts=True)
            tau_a = -sum(1 - 2 * ((ia >> k) & 1) for k in range(10, 14))
            wa = np.array([comb(6, (6 + int(x)) // 2) for x in tau_a])
            if np.any(cnt > wa): fails.append((tag, "(a): more than w(tau) per eta'", B, n))
        na, nb1, nb2 = int(ka.sum()), int(kb1.sum()), int(kb2.sum())
        res.update(a=na, b1=nb1, b2=nb2, W=W, Wp=Wp, NA=int(NA.sum()), NA2=int(NA2.sum()), NYZ=int(NYZ.sum()))
        if na > W: fails.append((tag, "(a) > W(A)", B, n))
        if na + nb1 > Wp: fails.append((tag, "(a)+(b1) > W+(A)", B, n))
        if nb2 > int(NA2.sum()): fails.append((tag, "(b2) > |N'(A')|", B, n))
        if Wp > 602: fails.append((tag, "W+(A) > 602", B, n, Wp))
        if int(NA2.sum()) > 136: fails.append((tag, "|N'(A')| > 136", B, n))
        if int(NYZ.sum()) > 2: fails.append((tag, "|N'(Y u Z)| > 2", B, n))
        if int(NA.sum()) > 34: fails.append((tag, "|N'(A)| > 34", B, n))
        if res["S"] > 738: fails.append((tag, "|S'| > 738", B, n))
        # N_5(A)
        i1 = live5(A, pow5(m))
        if i1 is None: n5 = 0; st = None
        else:
            n5 = int((bsA[5 ** i1] & (sA != 0)).sum()); st = struct5(A, i1)
        res.update(N5A=n5, stA=st)
        if n5 > 0:
            rest = np.nonzero(NA & ~(bsA[5 ** i1] & (sA != 0)))[0]
            if any(int(x) not in (0, (1 << 14) - 1) for x in rest): fails.append((tag, "N_5(A) not empty and a signing of N'(A) outside N_5(A) without fourteen equal signs", B, n))
            if n5 > 32 or (n5 > 20 and st not in (((4, 4, 2, 2, 2),), ((6, 2, 2, 2, 2),))): fails.append((tag, "|N_5(A)| against 32, 30, 20", B, n, n5, st))
        if n5 == 0:
            if int(NA.sum()) > 30: fails.append((tag, "N_5(A) empty and |N'(A)| > 30", B, n))
            if int(NA.sum()) > 22: fails.append((tag, "REMARK N14': N_5(A) empty and |N'(A)| > 22", B, n))
            if Wp > 462: fails.append((tag, "road N: N_5(A) empty and W+ > 462", B, n))
        if Wp > 536: fails.append((tag, "road N: W+ > 536", B, n))
        if res["S"] > 672: fails.append((tag, "road N: |S'| > 672", B, n))
        if h5 == (4, 4, 4, 4, 4):
            if res["S"] > 102: fails.append((tag, "C': |S'| > 102", B, n))
            if na > 76: fails.append((tag, "C': (a) > 76", B, n))
            if nb1 > 10: fails.append((tag, "C: (b1) > 10", B, n))
            if nb2 > 16: fails.append((tag, "C: (b2) > 16", B, n))
            if res["Np"] > 2178: fails.append((tag, "N'(B) > 2178", B, n))
        else:
            if res["Np"] > 2076: fails.append((tag, "N'(B) > 2076 outside 44444", B, n))
        if res["out"] > 34422: fails.append((tag, "ROW > 34422", B, n, res["out"]))
        if total > 219190: fails.append((tag, "ABOVE 219190", B, n, total))
    else:
        # (12,4,4): A = X u Y (sixteen), Y, Z the classes of four (either order: both tried)
        best = None
        for (Y1, Z1) in ((Y, Z), (Z, Y)):
            A = [B[i] for i in X] + [B[i] for i in Y1]
            NA, bsA, sA = rc.nprime(A, m)
            tA = np.nonzero(NA)[0]
            tau = -sum(1 - 2 * ((tA >> k) & 1) for k in range(12, 16)) if len(tA) else np.zeros(0, dtype=np.int64)
            W = int(sum(comb(4, (4 + int(x)) // 2) for x in tau))
            s1 = rc.subset_sum(20, Y1)[t]; s2 = rc.subset_sum(20, Z1)[t]
            if not np.all((s1 == s2) & (a_sX != s1)): fails.append((tag, "1244: S' sums", B, n))
            iA = rc.sub_index(t, X + Y1, [0] * 12 + [1] * 4)
            if not np.all(NA[iA]): fails.append((tag, "1244: eta not in N'(A)", B, n))
            if res["S"] > W: fails.append((tag, "1244: |S'| > W(A)", B, n))
            if W > 708: fails.append((tag, "1244: W(A) > 708", B, n, W))
            if int(NA.sum()) > 136: fails.append((tag, "1244: |N'(A)| > 136", B, n))
            i1 = live5(A, pow5(m))
            n5 = 0 if i1 is None else int((bsA[5 ** i1] & (sA != 0)).sum())
            if n5 == 0 and int(NA.sum()) > 118: fails.append((tag, "1244: N_5 empty and |N'(A)| > 118", B, n))
            if n5 > 0 and int(NA.sum()) > n5 + 8: fails.append((tag, "1244: |N'(A)| > |N_5| + 8", B, n))
            if h5 == (4, 4, 4, 4, 4) and W > 560: fails.append((tag, "1244: W(A) > 560 under 44444", B, n))
            if best is None or W > best[0]: best = (W, int(NA.sum()), n5)
        res.update(W=best[0], NA=best[1], N5A=best[2])
        # III°: parts on Y, Z of sum 0
        t3 = np.nonzero(IIIo)[0]
        if len(t3) and not (np.all(sY[t3] == 0) and np.all(sZ[t3] == 0)): fails.append((tag, "1244: III° with a class of four of sum not 0", B, n))
        nX = len(np.unique(rc.sub_index(t3, X, [0] * 12))) if len(t3) else 0
        res["IIIo_X"] = nX
        if nX > 146: fails.append((tag, "1244: parts on X of III° > 146", B, n, nX))
        if res["IIIo"] > 5256: fails.append((tag, "1244: III° > 5256", B, n))
        if res["S"] > 708: fails.append((tag, "1244: S' > 708", B, n))
        if h5 != (4, 4, 4, 4, 4) and res["Np"] > 2076: fails.append((tag, "1244: N'(B) > 2076 outside 44444", B, n))
        if res["Np"] > 2178: fails.append((tag, "1244: N'(B) > 2178", B, n))
        if res["E"] != 26334: fails.append((tag, "1244: |E|", B, n))
        if res["out"] > 34374: fails.append((tag, "1244 ROW > 34374", B, n, res["out"]))
        if total > 219190: fails.append((tag, "ABOVE 219190", B, n, total))
    return res
