# Referee's library for the rows of two odd classes: the pairs (eta, kappa) by exact bad sets of the two classes,
# the case of the proof (computed from the 3-splits and split levels), and the full count from the definition.
import numpy as np
from math import comb
from refcount import *
from sharp import eq_sum

INF = 10 ** 9
b = [0, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526]
NUODD = {15: 1202, 17: 4448, 19: 16668}
BADMAX = {15: 4654, 17: 17394, 19: 65526}
NOTMAIN = {15: 4384, 17: 15344, 19: 57346}
NPEVEN = {14: 34, 16: 136, 18: 544}
S7II = {(7,): 0, (6, 1): 0, (5, 2): 4, (4, 3): 0, (5, 1, 1): 20, (4, 2, 1): 0, (3, 3, 1): 18, (3, 2, 2): 2}
S7III = {(7,): 0, (6, 1): 0, (5, 2): 16, (4, 3): 12, (5, 1, 1): 0, (4, 2, 1): 0, (3, 3, 1): 0, (3, 2, 2): 8}


def m_of(sizes):
    if len(sizes) == 1:
        return 0
    p = 1
    for c in sizes:
        p *= b[c]
    return p


def nu(r):
    # bounds for |N| of r elements, as the proofs of T15's Lemma S, T17's S17, T19's S19 list them
    t = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3466, 15: 1204,
         16: 13006, 17: 4448, 18: 48620 + 544}
    return t[r]


def nup(r):
    return {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}[r]


def col_II(sizes):
    """the column II by the five rules of the proofs of T15's Lemma S / T17's S17 / T19's S19 (referee's own evaluation);
    for two classes: the T15 form nu(a)*nu(b)."""
    s = sizes
    if len(s) == 1:
        return 0
    if len(s) == 2:
        if s[1] == 1:
            return 0
        return nu(s[0]) * nu(s[1])
    a, bb, c = s
    if c == 1:
        if bb == 1:
            return None  # main case
        return 2 * (nu(a + 1) // 2) * (nu(bb + 1) // 2)
    odd = [x for x in s if x % 2 == 1]
    if len(odd) == 1:
        o = odd[0]
        ev = [x for x in s if x % 2 == 0]
        return min(nu(ev[0] + o) * 2 ** ev[1], nu(ev[1] + o) * 2 ** ev[0])
    # all odd
    M = 0
    for sm in range(-min(s), min(s) + 1, 2):
        pr = 1
        for x in s:
            pr *= comb(x, (x + sm) // 2)
        M += pr
    return M + nup(a + bb) * 2 ** c + nup(a + c) * 2 ** bb + nup(bb + c) * 2 ** a


def lev(j):
    return INF if j is None else j


class Cls:
    """a class A (multiset on Z_n): exact bad sets at every divisor, its split, N, II, III, the sums."""

    def __init__(self, A, n):
        self.A = list(A)
        self.n = n
        self.r = len(A)
        self.sets = bad_sets(self.A, n)
        self.j, self.sizes, self.parts = split(self.A, n)
        self.sums = sums_of_signings(self.r)
        z = np.zeros(1 << self.r, dtype=bool)
        self.N = z.copy(); self.II = z.copy(); self.III = z.copy(); self.bad = z.copy()
        self.lemT = True
        for d, f in self.sets.items():
            v = v3(d)
            self.bad |= f
            if v == 0:
                self.N |= f
            if v < lev(self.j):
                e = d // 3 ** v
                if (f & ~self.sets[e]).any():
                    self.lemT = False
            elif v == self.j:
                self.II |= f
            else:
                self.III |= f


def pairs_count(C, K, j0, want_kinds=False):
    """number of pairs (eta, kappa), bad at one common d with v_3(d) > j0, sums not adding up to 0 (exact, by (Q))."""
    n = C.n
    D = [d for d in divisors(n) if v3(d) > j0]
    if not D:
        return 0
    def sig(X):
        if getattr(X, "_sigkey", None) == j0:
            return X._sig
        X._sig = sig0(X)
        X._sigkey = j0
        return X._sig

    def sig0(X):
        mask = np.zeros(1 << X.r, dtype=np.uint64)
        for t, d in enumerate(D):
            mask |= X.sets[d].astype(np.uint64) << np.uint64(t)
        sel = mask != 0
        keys = {}
        for mk, sm in zip(mask[sel].tolist(), X.sums[sel].tolist()):
            keys[(mk, sm)] = keys.get((mk, sm), 0) + 1
        return keys
    sc, sk = sig(C), sig(K)
    tot = 0
    for (m1, s1), c1 in sc.items():
        for (m2, s2), c2 in sk.items():
            if (m1 & m2) and s1 + s2 != 0:
                tot += c1 * c2
    return tot


def class_asserts(C, big):
    """clauses on the large class (15, 17 or 19 elements) and what the proofs take; returns list of failures."""
    F = []
    r = C.r
    nN, nII, nIII, nb = int(C.N.sum()), int(C.II.sum()), int(C.III.sum()), int(C.bad.sum())
    if not C.lemT: F.append("Lemma T (class)")
    if nN > NUODD[r]: F.append("N(C) > %d" % NUODD[r])
    if nb > BADMAX[r]: F.append("bad(C) > max")
    main = (r - 2, 1, 1)
    if nIII > m_of(C.sizes): F.append("III(C) > m(C)")
    if C.sizes == main:
        if nIII: F.append("III(C) nonempty at the main split")
        s3 = int((C.II & (np.abs(C.sums) == 3)).sum()); oth = nII - s3
        if s3 > 2 * comb(r - 2, (r - 1) // 2): F.append("II(C) of sum +-3 too many")
        if oth > NPEVEN[r - 1]: F.append("II(C) others > %d" % NPEVEN[r - 1])
        # L193 (i) for this size: bad with a sum other than +-3 at most N + N'(even)
        o = int((C.bad & (np.abs(C.sums) != 3)).sum())
        if o > NUODD[r] + NPEVEN[r - 1]: F.append("bad with a sum other than +-3 too many")
    else:
        if nb > NOTMAIN[r]: F.append("bad(C) > %d not main" % NOTMAIN[r])
        cII = col_II(C.sizes)
        if len(C.sizes) == 2 and C.sizes[1] >= 2:
            if (C.II & ~C.N).any(): F.append("II(C) not in N(C) for two classes")
        elif nII > cII: F.append("II(C) > column II %d" % cII)
    return F


def five_asserts(K):
    F = []
    nN, nII, nIII = int(K.N.sum()), int(K.II.sum()), int(K.III.sum())
    if not K.lemT: F.append("Lemma T (five)")
    if nN > 2 or (np.abs(K.sums[K.N]) != 5).any(): F.append("N of five")
    if K.sizes == (3, 1, 1):
        if nIII: F.append("III (3,1,1)")
        if nII > 6 or (np.abs(K.sums[K.II]) != 3).any() or int((K.II & (K.sums == 3)).sum()) > 3 or int((K.II & (K.sums == -3)).sum()) > 3: F.append("II (3,1,1)")
    elif K.sizes == (3, 2):
        if nII: F.append("II (3,2)")
        if nIII > 4 or (np.abs(K.sums[K.III]) != 3).any(): F.append("III (3,2)")
    else:
        if nII or nIII: F.append("II, III of five, other splits")
    return F


def seven_asserts(K):
    F = []
    nN, nII, nIII, nb = int(K.N.sum()), int(K.II.sum()), int(K.III.sum()), int(K.bad.sum())
    if not K.lemT: F.append("Lemma T (seven)")
    if nN > 8: F.append("N of seven > 8")
    if nb > 28: F.append("bad of seven > 28")
    if nII > S7II[K.sizes]: F.append("II of seven")
    if nIII > S7III[K.sizes]: F.append("III of seven")
    if K.sizes in ((5, 1, 1), (3, 3, 1)):
        if (np.abs(K.sums[K.II]) != 3).any(): F.append("sum 3w of seven")
        h = S7II[K.sizes] // 2
        if int((K.II & (K.sums == 3)).sum()) > h or int((K.II & (K.sums == -3)).sum()) > h: F.append("halves of seven")
    if K.sizes == (5, 2) and (K.II & ~K.N).any(): F.append("II in N (5,2)")
    return F


def case_number(C, K):
    """(name of the case, number of the text's proof, number in the second form or the referee's sharper number)"""
    r, k = C.r, K.r
    jC, jK = lev(C.j), lev(K.j)
    main = C.sizes == (r - 2, 1, 1)
    if k == 3:
        if K.sizes != (1, 1, 1):
            return "three not (1,1,1)", 0, 0
        if main:
            txt = 65526 + 17212
        else:
            txt = 2 * 57346
        # referee's E2 (by the level of the three)
        if jK < jC: mine = 2 * 16668
        elif jK > jC: mine = 2 * m_of(C.sizes)
        elif main: mine = 48620 + 2 * 544
        elif len(C.sizes) == 2: mine = 2 * 16668
        else: mine = eq_sum(C.sizes, 19)   # the column II with the sums (referee, part E)
        return ("main" if main else "not main") + (" jT<jC" if jK < jC else " jT>jC" if jK > jC else " jT=jC"), txt, mine
    if k == 5:
        mC = m_of(C.sizes)
        if K.sizes == (3, 1, 1):
            if jK < jC: return "(3,1,1) jK<jC", 8 * 4448, 8 * 4448
            if jK == jC:
                if main: return "(3,1,1) jK=jC main", 2 * 4448 + 3 * 12870 + 6 * 136, 2 * 4448 + 3 * 12870 + 6 * 136
                c2 = 4448 if len(C.sizes) == 2 else col_II17(C.sizes)
                return "(3,1,1) jK=jC not main", 2 * 4448 + 6 * 15344, min(2 * 4448 + 6 * c2, 2 * 4448 + 3 * eq_sum(C.sizes, 17))
            return "(3,1,1) jK>jC", 2 * 17394 + 6 * 9308, 2 * 17394 + 6 * mC
        if K.sizes == (3, 2):
            if jK >= jC: return "(3,2) jK>=jC", 2 * 17394 + 4 * 9308, 2 * 17394 + 4 * mC
            return "(3,2) jK<jC", 2 * 4448 + 4 * 17394, 2 * 4448 + 4 * 17394
        return "five, other", 2 * 17394, 2 * 17394
    if k == 7:
        ii, iii = S7II[K.sizes], S7III[K.sizes]
        if jK < jC:
            oth = min(28 - iii, 8 + (0 if K.sizes == (5, 2) else ii))
            return "%s jK<jC" % (K.sizes,), iii * 4654 + (28 - iii) * 1202, iii * 4654 + oth * 1202
        if jK > jC:
            return "%s jK>jC" % (K.sizes,), 8 * 4654 + (ii + iii) * 2520, 8 * 4654 + (ii + iii) * m_of(C.sizes)
        if main:
            if K.sizes == (5, 1, 1): t = 10 * 3432 + 20 * 34
            elif K.sizes == (3, 3, 1): t = 9 * 3432 + 18 * 34
            else: t = ii * 3466
            return "%s jK=jC main" % (K.sizes,), 9616 + t, 9616 + t
        c2 = 1202 if (len(C.sizes) == 2 and C.sizes[1] >= 2) else col_II(C.sizes)
        mine = 9616 + ii * min(c2, 2796) + iii * m_of(C.sizes)
        if K.sizes in ((5, 1, 1), (3, 3, 1)): mine = min(mine, 9616 + (ii // 2) * eq_sum(C.sizes, 15))
        return "%s jK=jC not main" % (K.sizes,), 9616 + ii * 4384 + iii * 2520, mine


def col_II17(s):
    return col_II(s)


def col_II19(s):
    return col_II(s)


def full_count(B, n):
    """from the definition, all 2^22 signings, every divisor: dictionary of the pieces."""
    p = pieces(B, n)
    F0, N, II, III = p["F0"], p["N"], p["II"], p["III"]
    out = dict(j0=p["j0"], sizes=p["sizes"], bad=int(p["bad"].sum()), F0=int(F0.sum()), Np=int((N & ~F0).sum()),
               III_out=int((III & ~F0).sum()), II_out=int((II & ~F0).sum()), bad_out=int((p["bad"] & ~F0).sum()),
               lemT=not (p["low"] & ~N).any(), R0=not (p["bad"] & ~F0 & ~N & ~II & ~III).any(),
               II_in_N=not (II & ~N).any(), III_and_Np=int((III & N & ~F0).sum()),
               III_only=int((III & ~N & ~F0).sum()))
    return out
