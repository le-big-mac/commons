# Referee's own program for the set of pairs PP(X, Y) of Lemma P (fourteen and six elements).
# Written from the text's definitions; no code of the author's is used.
# Exact arithmetic: a signing is bad at d iff f * prod_{p | d} (x^(d/p) - 1) = 0 in Z[Z_d],
# f = sum eps_b x^b  (the component of Q[Z_d] at the primitive d-th roots is cut out by that product).
import sys, time, random
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)


_S = {}


def signs(m):
    if m not in _S:
        idx = np.arange(1 << m)
        S = np.empty((1 << m, m))
        for i in range(m):
            S[:, i] = ((idx >> i) & 1) * 2 - 1
        _S[m] = S
    return _S[m]


_SUM = {}


def sums(m):
    if m not in _SUM:
        _SUM[m] = signs(m).sum(axis=1).astype(np.int64)
    return _SUM[m]


def forms(elems, d):
    m = len(elems)
    if d == 1:
        return np.ones((m, 1))
    shifts = [(0, 1)]
    for p in factor(d):
        shifts = shifts + [((s + d // p) % d, -sg) for (s, sg) in shifts]
    tab = {}
    for j, b in enumerate(elems):
        for s, sg in shifts:
            r = (b + s) % d
            v = tab.get(r)
            if v is None:
                v = tab[r] = [0] * m
            v[j] += sg
    cols = set()
    for v in tab.values():
        if any(v):
            t = tuple(v)
            for x in t:
                if x != 0:
                    if x < 0:
                        t = tuple(-y for y in t)
                    break
            cols.add(t)
    if not cols:
        return np.zeros((m, 0))
    return np.array(sorted(cols), dtype=float).T


def badset(elems, d):
    F = forms(elems, d)
    S = signs(len(elems))
    if F.shape[1] == 0:
        return np.ones(len(S), bool)
    return ~np.any(S @ F, axis=1)


# ---- a second exact arithmetic: reduction modulo the cyclotomic polynomial (integers) ----
_PHI = {}


def cyclo(d):
    if d in _PHI:
        return _PHI[d]
    num = [0] * (d + 1)
    num[0] = -1
    num[d] = 1          # x^d - 1, coefficients low to high
    for q in divisors(d):
        if q < d:
            den = cyclo(q)
            # exact division of num by den (monic)
            out = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(out) - 1, -1, -1):
                c = num[i + len(den) - 1]
                out[i] = c
                if c:
                    for k, a in enumerate(den):
                        num[i + k] -= c * a
            assert not any(num[:len(den) - 1])
            num = out
    _PHI[d] = num
    return num


def badset_cyclo(elems, d):
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    # x^k mod Phi_d for the residues needed
    need = sorted(set(b % d for b in elems))
    vecs = {}
    cur = np.zeros(deg, dtype=np.int64)
    if deg == 0:
        raise ValueError
    cur[0] = 1
    top = max(need)
    k = 0
    while True:
        if k in need:
            vecs[k] = cur.copy()
        if k == top:
            break
        lead = cur[deg - 1]
        cur = np.roll(cur, 1)
        cur[0] = 0
        if lead:
            cur -= lead * low
        k += 1
    V = np.array([vecs[b % d] for b in elems], dtype=np.int64)
    S = signs(len(elems)).astype(np.int64)
    return ~np.any(S @ V, axis=1)


def badset_float(elems, d):
    z = np.exp(2j * np.pi * (np.array(elems) % d) / d)
    return np.abs(signs(len(elems)) @ z) < 1e-9


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


class Info:
    """All bad sets of a multiset, by (level v, e), and what the text defines from them."""

    def __init__(self, elems, n):
        self.elems = list(elems)
        self.n = n
        self.K = v3(n)
        self.m = n // 3 ** self.K
        self.es = divisors(self.m)
        k = len(elems)
        self.sum = sums(k)
        self.T = {}
        for v in range(self.K + 1):
            for e in self.es:
                self.T[(v, e)] = badset(self.elems, 3 ** v * e)
        # split level and classes
        self.j = None
        for j in range(1, self.K + 1):
            if len(set(b % 3 ** j for b in self.elems)) > 1:
                self.j = j
                break
        if self.j is None:
            self.classes = [list(range(k))]
        else:
            cl = {}
            for i, b in enumerate(self.elems):
                cl.setdefault(b % 3 ** self.j, []).append(i)
            self.classes = sorted(cl.values(), key=lambda c: (-len(c), c))
        self.split = tuple(len(c) for c in self.classes)
        z = np.zeros(1 << k, bool)
        self.level = {}
        for v in range(self.K + 1):
            a = z.copy()
            for e in self.es:
                a |= self.T[(v, e)]
            self.level[v] = a
        self.ND = {}
        for e in self.es:
            a = z.copy()
            for e2 in self.es:
                if e % e2 == 0:
                    a |= self.T[(0, e2)]
            self.ND[e] = a
        self.N = self.level[0]
        nz = self.sum != 0
        self.Np = self.N & nz
        bad = z.copy()
        for v in range(self.K + 1):
            bad |= self.level[v]
        self.bad = bad
        self.O = bad & nz
        self.wit = {}
        for v in range(1, self.K + 1):
            a = z.copy()
            for e in self.es:
                a |= self.T[(v, e)] & ~self.ND[e]
            self.wit[v] = a
        self.Z = z.copy()
        for v in self.wit:
            self.Z |= self.wit[v]
        if self.j is None:
            self.II = z.copy()
            self.III = z.copy()
            self.ZII = z.copy()
            self.ZIII = z.copy()
            self.Zge = z.copy()
            self.Ostar = z.copy()
        else:
            self.II = self.level[self.j]
            self.III = z.copy()
            self.ZIII = z.copy()
            ge = self.level[self.j].copy()
            for v in range(self.j + 1, self.K + 1):
                self.III |= self.level[v]
                self.ZIII |= self.wit[v]
                ge |= self.level[v]
            self.ZII = self.wit[self.j]
            self.Zge = ge & ~nz
            self.Ostar = ge & nz
        # the levels of each signing of O
        self.Olevels = {}
        for s in np.nonzero(self.O)[0]:
            self.Olevels[int(s)] = [v for v in range(self.K + 1) if self.level[v][s]]

    def alpha(self, v):
        return int(self.level[v].sum())


B = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078}

# T14's table as the text quotes it: |II \ F_0|, |III \ F_0|, bad outside F_0
T14 = {(14,): (0, 0, 34), (13, 1): (0, 0, 34), (12, 2): (16, 308, 342), (12, 1, 1): (330, 0, 364),
       (11, 3): (0, 468, 502), (11, 2, 1): (0, 0, 34), (10, 4): (12, 240, 274), (10, 3, 1): (276, 0, 310),
       (10, 2, 2): (436, 160, 614), (9, 5): (52, 570, 604), (9, 4, 1): (254, 0, 288), (9, 3, 2): (176, 252, 462),
       (8, 6): (0, 316, 350), (8, 5, 1): (260, 0, 294), (8, 4, 2): (460, 96, 590), (8, 3, 3): (276, 172, 482),
       (7, 7): (64, 462, 496), (7, 6, 1): (280, 0, 314), (7, 5, 2): (104, 256, 394), (7, 4, 3): (312, 216, 562),
       (6, 6, 2): (450, 120, 604), (6, 5, 3): (260, 232, 526), (6, 4, 4): (494, 72, 600), (5, 5, 4): (338, 192, 564)}

# R1066's Lemma L10 as the text quotes it: (o*, a_II, m)
L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64),
       (8, 1, 1): (26, 110, 0), (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0),
       (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32), (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}

T10SUB = {(4, 4, 2): 784, (5, 5): 768, (4, 3, 3): 768, (7, 3): 720, (8, 2): 632, (5, 3, 2): 624, (8, 1, 1): 520,
          (6, 4): 504, (6, 3, 1): 480, (5, 4, 1): 400, (9, 1): 0, (7, 2, 1): 0}

PLAIN = {(5, 5, 4): 11368, (7, 4, 3): 11232, (7, 7): 10808, (11, 3): 10736, (6, 5, 3): 10544, (12, 2): 10472,
         (8, 6): 9752, (8, 3, 3): 9584, (9, 3, 2): 9328, (10, 4): 8304, (7, 5, 2): 8096, (12, 1, 1): 6600,
         (7, 6, 1): 5600, (10, 3, 1): 5520, (8, 5, 1): 5200, (9, 4, 1): 5080, (13, 1): 0, (11, 2, 1): 0}

FAIL = []


def chk(cond, what, X, Y, n):
    if not cond:
        FAIL.append((what, list(X), list(Y), n))
        print('ASSERTION FAILED: %s on Z_%d X = %s Y = %s' % (what, n, list(X), list(Y)), flush=True)
    return cond


def sub(X, idx):
    return [X[i] for i in idx]


def analyse(X, Y, n, full=True):
    """Returns (|PP|, case, number of the case, frame). Asserts the lemmas (failures go to FAIL)."""
    IX = Info(X, n)
    IY = Info(Y, n)
    K = IX.K
    es = IX.es
    sX = IX.sum
    sY = IY.sum
    c = lambda cond, what: chk(cond, what, X, Y, n)
    # ----- Y: Lemma K6, Fact K (i), (iii), the consequence of Fact Q6
    OY = IY.O
    nOY = int(OY.sum())
    lev = sorted(set(v for L in IY.Olevels.values() for v in L))
    c(nOY <= 2, 'K6: |O(Y)| <= 2')
    c(len(lev) <= 1, 'Fact K (i): one level of O(Y)')
    vY = lev[0] if lev else None
    jY = IY.j
    nZge = int(IY.Zge.sum())
    c(nZge <= 12 and (nOY == 0 or nZge <= 8), 'K6: |Z>=(Y)| <= 12, <= 8 if O not empty')
    if vY is not None:
        c(jY is not None and vY >= jY, 'Fact K (i): v_Y >= j_Y')
    zeroY = sY == 0
    for e in es:
        a = IY.T[(0, e)] & zeroY
        for e2 in es:
            if e % e2 == 0:
                c(not (a & ~IY.T[(0, e2)]).any(), 'Q6 consequence at e=%d e2=%d' % (e, e2))
        if jY is not None:
            for v in range(jY, K + 1):
                k3 = IY.T[(v, e)] & zeroY & ~IY.T[(0, e)]
                if k3.any():
                    c(nOY > 0 and v == vY, 'Fact K (iii) at v=%d e=%d' % (v, e))
    # ----- X: T14, Fact II14, W18's Lemma 1 and 3
    jX = IX.j
    split = IX.split
    nzX = sX != 0
    nNp = int(IX.Np.sum())
    nO = int(IX.O.sum())
    nZ = int(IX.Z.sum())
    nZII = int(IX.ZII.sum())
    t14 = T14[split]
    c(nNp <= 34, 'N14: |N\'(X)| <= 34')
    c(nO <= t14[2], 'T14: |O(X)| <= %d' % t14[2])
    nII0 = int((IX.II & nzX).sum())
    nIII0 = int((IX.III & nzX).sum())
    c(nII0 <= t14[0], 'T14: |II minus F_0| <= %d (has %d)' % (t14[0], nII0))
    c(nIII0 <= t14[1], 'T14: |III minus F_0| <= %d (has %d)' % (t14[1], nIII0))
    nII = int(IX.II.sum())
    if jX is not None:
        c(nII <= 3432 + nNp, 'Fact II14: |II(X)| <= 3432 + |N\'(X)|')
        if len(split) == 2:
            c(not (IX.II & ~IX.N).any(), 'Fact II14: II in N(X) for two classes')
        else:
            c(int((IX.II & ~nzX).sum()) <= 1848, 'Fact II14: at most 1848 of sum 0 in II(X)')
            c(nII <= 2342, 'Fact II14: |II(X)| <= 2342')
    for v in range(1, K + 1):
        if jX is None or v < jX:
            c(not IX.wit[v].any(), 'W18 L1: no witness below j_X')
    c(not (IX.Z & ~IX.O).any(), 'W18 L1: Z(X) in O(X)')
    c(not (IX.bad & nzX & ~IX.Np & ~IX.Z).any(), 'W18 L1: Bad minus (F_0 u N\') in Z(X)')
    if jX is not None:
        c(not (IX.ZII & ~(IX.II & nzX)).any(), 'W18 L1: Z_II in II minus F_0')
        c(not (IX.ZIII & ~(IX.III & nzX)).any(), 'W18 L1: Z_III in III minus F_0')
        if len(split) == 2:
            c(nZII == 0, 'W18 L1: Z_II empty for two classes')
    c(nZ <= (580 if split == (10, 2, 2) else 570), 'W18 L3: |Z(X)| <= 580 / 570 (has %d)' % nZ)
    if split == (10, 2, 2):
        c(nZII <= 428, 'W18 L3: |Z_II(X)| <= 428 for (10,2,2)')
    # ----- the set of pairs, from the definition
    H = {}
    for e in es:
        h = np.zeros((len(sX), len(sY)), bool)
        for e2 in es:
            if e % e2 == 0:
                h |= np.outer(IX.T[(0, e2)], IY.T[(0, e2)])
        H[e] = h
    nzpair = (sX[:, None] + sY[None, :]) != 0
    P = np.zeros((len(sX), len(sY)), bool)
    Plev = {}
    colA = ~zeroY
    for v in range(1, K + 1):
        pl = np.zeros_like(P)
        for e in es:
            bx = IX.T[(v, e)]
            by = IY.T[(v, e)]
            if not bx.any() or not by.any():
                continue
            G = np.outer(bx, by) & ~H[e] & nzpair
            if not G.any():
                continue
            pl |= G
            # Lemma F, the three types, for this divisor
            if G[:, colA].any():
                c(vY is not None and v == vY, 'Lemma F type A: v = v_Y')
                c(not (G[:, colA] & ~OY[colA][None, :]).any(), 'Lemma F type A: kappa in O(Y)')
            G0 = G[:, zeroY]
            if G0.any():
                witrow = bx & ~IX.ND[e]
                rest = G0[~witrow]
                if rest.any():
                    # type B2
                    rows = np.nonzero(~witrow)[0][rest.any(axis=1)]
                    c(IX.Np[rows].all(), 'Lemma F type B2: eta in N\'(X)')
                    c(nOY > 0 and v == vY, 'Lemma F type B2: O(Y) not empty and v = v_Y')
                    c(not (rest & ~IY.Zge[zeroY][None, :]).any(), 'Lemma F type B2: kappa in Z>=(Y)')
                if jY is not None and v >= jY:
                    c(not (G0 & ~IY.Zge[zeroY][None, :]).any(), 'Lemma F: kappa in Z>=(Y) if v >= j_Y')
        Plev[v] = pl
        P |= pl
    nP = int(P.sum())
    # ----- the frame and the number of the case
    frame = None
    if nOY == 0:
        case = 'C1'
        frame = 20 * nZ
        num = 11600 if split == (10, 2, 2) else 11400
    elif jX is None or vY <= jX:
        case = 'C2a'
        aX = IX.alpha(vY)
        c(aX <= 3432 + nNp, 'C2a: alpha_X(v_Y) <= 3432 + |N\'(X)|')
        frame = nOY * aX + nZge * nO
        num = 11844
    else:
        aX = IX.alpha(vY)
        Lset = np.zeros(len(sX), bool)
        if jY is not None:
            for v in range(jX + 1, jY):
                Lset |= IX.wit[v]
        M = IX.ZIII | (IX.Np & IX.level[vY])
        c(not (Lset & ~IX.ZIII).any(), 'C2b: L in Z_III')
        c(not (M & ~(IX.III & nzX)).any(), 'C2b: M in III minus F_0')
        c(not (IX.level[vY] & ~IX.III).any(), 'C2b: bad at level v_Y is in III(X)')
        om = 20 if jX < jY else nZge
        frame = om * nZII + 20 * int(Lset.sum()) + nZge * int((M & ~Lset).sum()) + nOY * aX
        # the two parts of the count
        part1 = int(Plev[jX].sum())
        other = np.zeros_like(P)
        for v in Plev:
            if v != jX:
                other |= Plev[v]
            if v < jX:
                c(not Plev[v].any(), 'C2b: no pair with a divisor of a level below j_X')
        part2 = int(other.sum())
        cII = 428 if split == (10, 2, 2) else (0 if len(split) == 2 else t14[0])
        c(part1 <= om * nZII, 'C2b: pairs at level j_X <= omega |Z_II|')
        c(nZII <= cII, 'C2b: |Z_II(X)| <= c_II')
        tnum = None
        case = 'C2b ' + str(split)
        if split in PLAIN:
            num = PLAIN[split]
            mX = 1
            for r in split:
                mX *= B[r] if 1 not in split else 0
            c(aX <= mX, 'plain: alpha_X(v_Y) <= m_X')
            tnum = 20 * t14[1] + 2 * mX
            c(num == 20 * cII + tnum, 'plain: the number of the list')
        elif split == (6, 4, 4):
            I6 = Info(sub(X, IX.classes[0]), n)
            if not I6.O.any():
                tnum = 36 * 40
                case += ' O(X_6) empty'
            else:
                tnum = 36 * 56
                case += ' O(X_6) not empty'
            num = 20 * 494 + tnum
        elif split == (10, 2, 2):
            X10 = sub(X, IX.classes[0])
            I10 = Info(X10, n)
            j10 = I10.j
            n10 = int(I10.Np.sum())
            c(int(I10.O.sum()) <= 40, '|O(X_10)| <= 40')
            c(n10 <= 2, 'Lemma N: |N\'(X_10)| <= 2')
            if j10 is not None:
                o, aII, mm = L10[I10.split]
                c(int(I10.Ostar.sum()) <= o, 'L10: |O*| <= o*')
                c(I10.alpha(j10) <= aII, 'L10: alpha(j) <= a_II')
                for v in range(j10 + 1, K + 1):
                    c(I10.alpha(v) <= mm, 'L10: alpha(v) <= m above j')
            for v in range(0, K + 1):
                if j10 is None or v < j10:
                    c(I10.alpha(v) <= 252 + n10, 'L10: alpha(v) <= 252 + n\' below j')
            # W18's Lemma 2 (b): the part on X_10 of a signing with a witness (v, e), v > j_X
            idx10 = IX.classes[0]
            allidx = np.arange(len(sX))
            part10 = np.zeros(len(sX), dtype=np.int64)
            for t, i in enumerate(idx10):
                part10 |= ((allidx >> i) & 1) << t
            for v in range(jX + 1, K + 1):
                for e in es:
                    w = IX.T[(v, e)] & ~IX.ND[e]
                    if w.any():
                        w10 = I10.T[(v, e)] & ~I10.ND[e]
                        c(w10[part10[w]].all(), 'W18 L2 (b): the part on X_10 has the same witness')
            if j10 is None or vY <= j10:
                t10 = 828
                case += ' v_Y <= j_10'
            else:
                s10 = I10.split
                if s10 == (6, 2, 2):
                    I6 = Info(sub(X10, I10.classes[0]), n)
                    l6 = sorted(set(v for L in I6.Olevels.values() for v in L))
                    j6 = I6.j
                    if not l6:
                        t10 = 760
                        case += ' X_10=(6,2,2) O(X_6) empty'
                    elif vY == l6[0]:
                        t10 = 744
                        case += ' X_10=(6,2,2) v_Y = v_6'
                    else:
                        t10 = 824
                        case += ' X_10=(6,2,2) v_Y %s j_6, not v_6' % ('<' if vY < j6 else '>=')
                else:
                    t10 = T10SUB[s10]
                    case += ' v_Y > j_10 X_10=' + str(s10)
            tnum = 4 * t10
            num = 20 * 428 + tnum
        elif split == (8, 4, 2):
            I8 = Info(sub(X, IX.classes[0]), n)
            if not I8.O.any():
                tnum = 12 * 140
                case += ' O(X_8) empty'
            else:
                c(int(I8.O.sum()) <= 8, 'L8: |O(X_8)| <= 8')
                levs = []
                for s, L in I8.Olevels.items():
                    c(len(L) == 1 and L[0] >= I8.j, 'L8: every signing of O(X_8) has one level >= j_8')
                    levs.append(min(L))
                mC = min(levs)
                z0 = np.zeros(len(I8.sum), bool)
                for v in range(mC, K + 1):
                    z0 |= I8.level[v]
                c(int((z0 & (I8.sum == 0)).sum()) <= 24, 'L8: at most 24 of sum 0 from m_C on')
                if mC < jY:
                    tnum = 12 * 208
                    case += ' some level of O(X_8) below j_Y'
                else:
                    tnum = 12 * 220
                    case += ' levels of O(X_8) >= j_Y'
            num = 20 * 460 + tnum
        elif split == (6, 6, 2):
            below = 0
            anyO = 0
            for cl in IX.classes[:2]:
                Ik = Info(sub(X, cl), n)
                lk = sorted(set(v for L in Ik.Olevels.values() for v in L))
                c(len(lk) <= 1, 'Fact K (i) for a class of six of X')
                if lk:
                    anyO += 1
                    if lk[0] < jY:
                        below += 1
            if anyO == 0:
                tnum = 1600
                case += ' O empty for both'
            else:
                tnum = {2: 2656, 1: 2496, 0: 2560}[below]
                case += ' %d classes of six with level below j_Y' % below
            num = 20 * 450 + tnum
        elif split == (9, 5):
            I5 = Info(sub(X, IX.classes[1]), n)
            l5 = set()
            nS = 0
            for s, L in I5.Olevels.items():
                if abs(int(I5.sum[s])) == 3:
                    nS += 1
                    l5 |= set(L)
                else:
                    c(abs(int(I5.sum[s])) == 5 and all(v < I5.j for v in L) if I5.j else True,
                      'Fact 5: kind (N) only below j_5')
            c(len(l5) <= 1 and nS <= 6, 'Fact 5: kind (S) at most 6, one level')
            if l5 and min(l5) == vY:
                tnum = 9984
                case += ' v_5 = v_Y'
            else:
                tnum = 20 * nIII0 + 384
                c(tnum <= 11784, '(9,5): 20 |III minus F_0| + 384 <= 11784')
                case += ' no (S) or v_5 != v_Y'
            num = max(tnum, 0)
            num = 11784 if 'no (S)' in case else 9984
        else:
            raise ValueError(split)
        c(part2 <= tnum, 'C2b: pairs through III (%d) <= the number of the sub-case (%d), %s' % (part2, tnum, case))
        c(frame - om * nZII <= tnum, 'C2b: the part of the frame for III (%d) <= the number of the sub-case (%d), %s' % (frame - om * nZII, tnum, case))
        c(num <= 11896, 'C2b: number of the case <= 11896')
    c(nP <= frame, 'the frame of Lemma F (%s): %d pairs, frame %d' % (case, nP, frame))
    c(frame <= num, 'the frame with the actual numbers (%d) is at most the number of the case (%d), %s' % (frame, num, case))
    c(nP <= num, 'Lemma P (%s): %d pairs, number of the case %d' % (case, nP, num))
    c(nP <= 11896, 'Lemma P: at most 11896')
    return nP, case, num, frame, dict(Z=nZ, ZII=nZII, O=nO, Np=nNp, II=nII, II0=nII0, III0=nIII0,
                                      split=split, jX=jX, jY=jY, vY=vY, OY=nOY, Zge=nZge)


STATS = {}


def record(res, X, Y, n):
    nP, case, num, frame, d = res
    s = STATS.setdefault(case, [0, -1, None])
    s[0] += 1
    if nP > s[1]:
        s[1] = nP
        s[2] = (num, frame, n, list(X), list(Y), d)


def report():
    print('--- by case: pairs checked, largest |PP| met, frame there, number of the case there, where')
    for case in sorted(STATS, key=lambda k: -STATS[k][1]):
        cnt, best, w = STATS[case]
        print('%-60s %6d  %6d  frame %6d  number %6d  Z_%d X=%s Y=%s %s' % (case, cnt, best, w[1], w[0], w[2], w[3], w[4], w[5]))
    print('total pairs checked: %d; assertion failures: %d' % (sum(s[0] for s in STATS.values()), len(FAIL)), flush=True)


def crt(r3, rm, n3, m):
    # the element of Z_(n3*m) that is r3 modulo n3 and rm modulo m
    if m == 1:
        return r3 % n3
    inv = pow(n3, -1, m)
    return (r3 + n3 * (((rm - r3) * inv) % m)) % (n3 * m)


if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'arith':
        # the forms against reduction modulo the cyclotomic polynomial and against floating point
        rng = random.Random(5)
        cnt = 0
        cnt2 = 0
        tests = [([0, 0, 111, 111, 87, 87, 28, 28, 109, 109, 83, 83, 29, 29], 135),
                 ([0, 0, 90, 90, 45, 45], 135),
                 ([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945),
                 ([0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2], 27)]
        for n in (45, 63, 75, 105, 135, 147, 225, 315, 405, 525, 675, 945):
            for k in (5, 6, 8, 10, 14):
                for rep in range(3):
                    pool = [rng.randrange(n) for _ in range(rng.choice((3, 5, 8)))]
                    tests.append(([rng.choice(pool) + rng.choice((0, 0, n // 3, n // 5 if n % 5 == 0 else 0)) for _ in range(k)], n))
        for el, n in tests:
            el = [b % n for b in el]
            for d in divisors(n):
                a = badset(el, d)
                if d > 1:
                    b = badset_cyclo(el, d)
                    assert (a == b).all(), (el, n, d)
                    cnt += 1
                f = badset_float(el, d)
                assert (a == f).all(), (el, n, d)
                cnt2 += 1
        # larger moduli: forms against floating point only
        for el, n in [([1460, 1460, 1461, 1461, 2679, 2679, 3903, 3903, 4617, 4617, 5856, 5856, 8020, 8020], 8505),
                      ([492, 492, 756, 756, 783, 783, 1950, 1950, 3888, 3888, 5106, 5106, 7050, 7050], 8505),
                      ([2189, 2189, 4394, 4394, 7544, 7544], 8505)]:
            for d in divisors(n):
                assert (badset(el, d) == badset_float(el, d)).all()
                cnt2 += 1
                if d <= 2835 and d > 1:
                    assert (badset(el, d) == badset_cyclo(el, d)).all()
                    cnt += 1
        print('forms against the cyclotomic polynomial: %d pairs (multiset, divisor), all equal; against floating point: %d, all equal; %d multisets; %.0f s'
              % (cnt, cnt2, len(tests) + 3, time.time() - t0))
    elif mode == 'named':
        X135 = [0, 0, 111, 111, 87, 87, 28, 28, 109, 109, 83, 83, 29, 29]
        named = [
            ('the pair with 11896 on Z_135', X135, [0, 0, 90, 90, 45, 45], 135),
            ('same X, Y in three classes modulo 5', X135, [0, 0, 36, 36, 72, 72], 135),
            ('same X, Y pairs in the classes 3 and 4 modulo 5', X135, [108, 54, 63, 9, 18, 99], 135),
            ('same X, Y split at level 2', X135, [0, 0, 30, 30, 60, 60], 135),
            ('same X, Y (3,3)', X135, [0, 90, 45, 55, 10, 100], 135),
            ('the tree on Z_27', [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 9, 9, 18, 18], 27),
            ('the tree with X (10,2,2) on Z_81', [0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 2, 2], [0, 0, 27, 27, 54, 54], 81),
            ('X (10,2,2) of the run deep-31 on Z_8505', [1460, 1460, 1461, 1461, 2679, 2679, 3903, 3903, 4617, 4617, 5856, 5856, 8020, 8020], [0, 0, 2835, 2835, 5670, 5670], 8505),
            ('the classes X, Y of the best multiset known (Z_8505)', [492, 492, 756, 756, 783, 783, 1950, 1950, 3888, 3888, 5106, 5106, 7050, 7050], [2189, 2189, 4394, 4394, 7544, 7544], 8505),
            ('X (6,4,4) with Y split at the level of X on Z_27', [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 1, 1, 2, 2], 27),
            ('(C1): T14\'s multiset with 4046 on Z_945, Y six equal elements', [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], [0] * 6, 945),
            ('(C1): the same X, Y of 3-split (4,2)', [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], [0, 0, 0, 0, 1, 1], 945),
            ('(6,6,2), one class of six below j_Y: X on Z_243', [0, 0, 9, 9, 18, 18, 1, 1, 82, 82, 163, 163, 2, 2], [0, 0, 27, 27, 54, 54], 243),
            ('(6,6,2), both below j_Y', [0, 0, 9, 9, 18, 18, 1, 1, 10, 10, 19, 19, 2, 2], [0, 0, 27, 27, 54, 54], 243),
            ('(6,6,2), none below j_Y', [0, 0, 81, 81, 162, 162, 1, 1, 82, 82, 163, 163, 2, 2], [0, 0, 27, 27, 54, 54], 243),
            ('(6,6,2), O empty for both (classes of six equal elements)', [0] * 6 + [1] * 6 + [2, 2], [0, 0, 27, 27, 54, 54], 243),
        ]
        for name, X, Y, n in named:
            res = analyse(X, Y, n)
            record(res, X, Y, n)
            print('%s: |PP| = %d, case %s, number of the case %d, frame %d, %s' % (name, res[0], res[1], res[2], res[3], res[4]))
        report()
        print('%.0f s' % (time.time() - t0))
