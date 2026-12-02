# Referee's own library for Lemma A128 (a class of twelve X and a class of eight Y on Z_n, n odd).
# Written from the text's definitions, not from the author's code.
# Badness at d: the signing with coefficient function c on Z_d (c(r) = sum of the signs of the elements = r mod d)
# vanishes at the primitive d-th roots iff  c * prod_{p | d} (1 - T_{d/p}) = 0  on Z_d  (T_s = shift by s).
# Sparse: only the points (b mod d) + sum_{p in S} d/p are touched, so the modulus may be large.
# A second, independent criterion (floating point, bad iff |sum| < 1e-7) is used as a cross-check on request.
import itertools, math, cmath
import numpy as np

INF = 99

def prime_factors(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps

def divisors(n):
    ds = [1]
    m = n
    p = 2
    fac = []
    while p * p <= m:
        if m % p == 0:
            a = 0
            while m % p == 0:
                m //= p
                a += 1
            fac.append((p, a))
        p += 1
    if m > 1:
        fac.append((m, 1))
    for p, a in fac:
        ds = [x * p ** i for x in ds for i in range(a + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

_SIGN = {}
def signmat(k):
    if k not in _SIGN:
        idx = np.arange(1 << k, dtype=np.int64)
        E = np.empty((1 << k, k), dtype=np.int32)
        for i in range(k):
            E[:, i] = 1 - 2 * ((idx >> i) & 1)
        _SIGN[k] = E
    return _SIGN[k]

def bad_at(elems, d):
    """boolean vector over all signings of elems: bad at the primitive d-th roots (exact, integers)"""
    k = len(elems)
    E = signmat(k)
    ps = prime_factors(d)
    shifts = []
    for r in range(len(ps) + 1):
        for S in itertools.combinations(ps, r):
            shifts.append((sum(d // p for p in S) % d, -1 if r % 2 else 1))
    pos = {}
    rows = []
    for i, b in enumerate(elems):
        r0 = b % d
        for s, sg in shifts:
            q = (r0 + s) % d
            if q not in pos:
                pos[q] = len(rows)
                rows.append([0] * k)
            rows[pos[q]][i] += sg
    M = np.array(rows, dtype=np.int32)          # positions x k
    R = E @ M.T                                  # signings x positions
    return ~R.any(axis=1)

def bad_at_float(elems, d):
    k = len(elems)
    E = signmat(k).astype(np.float64)
    z = np.array([cmath.exp(2j * math.pi * (b % d) / d) for b in elems])
    S = E @ z
    return np.abs(S) < 1e-7

class Prof:
    """everything about one multiset C on Z_n that the lemma speaks of"""
    def __init__(self, elems, n, check_float=False):
        self.elems = list(elems)
        self.n = n
        self.k = k = len(elems)
        E = signmat(k)
        self.sig = E.sum(axis=1)
        self.divs = divisors(n)
        self.bad = {}
        for d in self.divs:
            self.bad[d] = bad_at(self.elems, d)
            if check_float:
                assert (self.bad[d] == bad_at_float(self.elems, d)).all(), ("float criterion differs", elems, d)
        assert (self.bad[1] == (self.sig == 0)).all()
        self.F0 = self.sig == 0
        # split level
        self.K = v3(n)
        self.j = INF
        self.split = (k,)
        for j in range(1, self.K + 1):
            cl = {}
            for b in self.elems:
                cl.setdefault(b % 3 ** j, []).append(b)
            if len(cl) > 1:
                self.j = j
                self.classes = sorted(cl.values(), key=lambda c: -len(c))
                self.split = tuple(len(c) for c in self.classes)
                break
        # by exponent of 3
        self.badv = {}          # v -> bad at some d with v_3(d) = v
        for d in self.divs:
            v = v3(d)
            if v not in self.badv:
                self.badv[v] = np.zeros(1 << k, dtype=bool)
            self.badv[v] |= self.bad[d]
        anybad = np.zeros(1 << k, dtype=bool)
        for v in self.badv:
            anybad |= self.badv[v]
        self.anybad = anybad
        self.O = anybad & ~self.F0
        self.N = self.badv[0]
        self.Np = self.N & ~self.F0
        ge = np.zeros(1 << k, dtype=bool)       # bad at some d with v >= j
        gt = np.zeros(1 << k, dtype=bool)       # bad at some d with v > j
        eq = np.zeros(1 << k, dtype=bool)
        for v in self.badv:
            if v >= self.j:
                ge |= self.badv[v]
            if v > self.j:
                gt |= self.badv[v]
            if v == self.j:
                eq |= self.badv[v]
        self.II = eq
        self.III = gt
        self.Ostar = self.O & ge
        self.Zge = self.F0 & ge
        self.M = int(self.Zge.sum())
        self.o = int(self.O.sum())
        self.np_ = int(self.Np.sum())
        # levels of the signings of O
        self.levels_of = {}
        for s in np.nonzero(self.O)[0]:
            self.levels_of[int(s)] = frozenset(v for v in self.badv if self.badv[v][s])
        self.levelset = set()
        for L in self.levels_of.values():
            self.levelset |= L
        self.onelevel = all(len(L) == 1 for L in self.levels_of.values())

    def W(self):
        """signings of sum 0 with a d = 3^v e, v >= j, bad at d and not bad at e; also the set of v that occur"""
        w = np.zeros(1 << self.k, dtype=bool)
        vs = set()
        pairs = []
        for d in self.divs:
            v = v3(d)
            if v >= self.j and v >= 1:
                e = d // 3 ** v
                t = self.F0 & self.bad[d] & ~self.bad[e]
                if t.any():
                    vs.add(v)
                    w |= t
        return w, vs

def pi_set(PX, PY):
    """the set Pi(X, Y) from its definition; returns the boolean matrix (signings of X) x (signings of Y)"""
    assert PX.n == PY.n
    P = np.zeros((1 << PX.k, 1 << PY.k), dtype=bool)
    for d in PX.divs:
        v = v3(d)
        if v == 0:
            continue
        e = d // 3 ** v
        ax, ay = PX.bad[d], PY.bad[d]
        if not ax.any() or not ay.any():
            continue
        both_d = np.outer(ax, ay)
        both_e = np.outer(PX.bad[e], PY.bad[e])
        P |= both_d & ~both_e
    nz = (PX.sig[:, None] + PY.sig[None, :]) != 0
    return P & nz

def pi_types(PX, PY, P):
    """numbers of pairs of type A (sum of kappa not 0), and of type B with / without a common d with v < j_X"""
    A = int(P[:, ~PY.F0].sum())
    # B1: type B pairs that have a common d with v < j_X (or X without split level)
    B1 = np.zeros_like(P)
    for d in PX.divs:
        v = v3(d)
        if v == 0 or not (v < PX.j):
            continue
        e = d // 3 ** v
        ax, ay = PX.bad[d], PY.bad[d]
        if not ax.any() or not ay.any():
            continue
        B1 |= np.outer(ax, ay) & ~np.outer(PX.bad[e], PY.bad[e])
    B1 &= P
    B1[:, ~PY.F0] = False
    b1 = int(B1.sum())
    B = int(P[:, PY.F0].sum())
    return A, b1, B - b1

C2TAB = {(4, 2, 2): 10896, (6, 2): 6032, (5, 3): 8268, (6, 1, 1): 7392, (4, 3, 1): 5544, (3, 3, 2): 6128}
ZTAB = {(4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
MTAB = {(4, 2, 2): 24, (6, 2): 40, (5, 3): 6, (6, 1, 1): 8, (4, 3, 1): 0, (3, 3, 2): 4}   # Lemma S8's M
OTAB = {(4, 2, 2): 8, (6, 2): 4, (5, 3): 8, (6, 1, 1): 8, (4, 3, 1): 6, (3, 3, 2): 6}    # Lemma S8's |O|
C3TAB = {(8, 2, 2): 10988, (6, 4, 2): 10896, (4, 4, 4): 10828, (7, 5): 10752, (5, 4, 3): 10568, (10, 2): 10552,
         (9, 3): 10356, (6, 6): 9752, (6, 3, 3): 9524, (7, 3, 2): 7756, (5, 5, 2): 7744, (8, 4): 7104,
         (10, 1, 1): 6440, (6, 5, 1): 5600, (8, 3, 1): 5460, (7, 4, 1): 4900, (11, 1): 0, (9, 2, 1): 0}
T12II = {(12,): 0, (11, 1): 0, (10, 2): 4, (9, 3): 0, (8, 4): 0, (7, 5): 16, (6, 6): 0, (10, 1, 1): 92, (9, 2, 1): 0,
         (8, 3, 1): 78, (8, 2, 2): 114, (7, 4, 1): 70, (7, 3, 2): 26, (6, 5, 1): 80, (6, 4, 2): 120, (6, 3, 3): 78,
         (5, 5, 2): 32, (5, 4, 3): 80, (4, 4, 4): 130}
T12III = {(12,): 0, (11, 1): 0, (10, 2): 80, (9, 3): 126, (8, 4): 48, (7, 5): 128, (6, 6): 84, (10, 1, 1): 0, (9, 2, 1): 0,
          (8, 3, 1): 0, (8, 2, 2): 32, (7, 4, 1): 0, (7, 3, 2): 72, (6, 5, 1): 0, (6, 4, 2): 24, (6, 3, 3): 48,
          (5, 5, 2): 64, (5, 4, 3): 60, (4, 4, 4): 0}

def case_of(PX, PY):
    """the case of Lemma A128 for the pair, its label, the bound with the pair's own numbers (fine) and the
    stated number of the case (coarse); from the statement of the lemma"""
    npr = PX.np_
    ostar = int(PX.Ostar.sum())
    o = PY.o
    if o == 0:
        return 'C1', 'C1', 70 * ostar + 24 * npr, 10220 + 24 * npr
    lv = PY.levelset
    if all(a <= PX.j for a in lv):
        sp = PY.split
        z = PY.M if sp == (6, 1, 1) else ZTAB[sp]
        fine = o * (924 + npr) + z * ostar + 24 * npr
        return 'C2', 'C2 Y=%s' % (sp,), fine, C2TAB[sp] + 32 * npr
    if all(a > PX.j for a in lv):
        sx = PX.split
        if sx == (8, 2, 2):
            X8 = PX.classes[0]
            P8 = Prof(X8, PX.n)
            small = int((PX.II & ~PX.F0).sum()) <= 112
            less = 140 if small else 0
            if P8.o == 0:
                return 'C3', 'C3 X=(8,2,2) (i)' + (' II<=112' if small else ''), 10220 - less, 10220 - less
            m8 = min(P8.levelset)
            if m8 < PY.j:
                return 'C3', 'C3 X=(8,2,2) (ii)' + (' II<=112' if small else ''), 10988 - less, 10988 - less
            fine = 7980 + 32 * PY.M + 280 * o - less
            coarse = 7980 + 32 * MTAB[PY.split] + 280 * OTAB[PY.split] - less
            if PY.split == (6, 1, 1):
                coarse = 10220 - less
            return 'C3', 'C3 X=(8,2,2) (iii) Y=%s' % (PY.split,) + (' II<=112' if small else ''), fine, coarse
        if sx == (6, 4, 2):
            X6 = PX.classes[0]
            P6 = Prof(X6, PX.n)
            if P6.o == 0:
                return 'C3', 'C3 X=(6,4,2) (i)', 10320, 10320
            assert len(P6.levelset) == 1, ('O(X_6) with two levels', PX.elems, PX.n)
            v6 = min(P6.levelset)
            if v6 < PY.j:
                return 'C3', 'C3 X=(6,4,2) (ii)', 10848, 10848
            fine = 8400 + 24 * PY.M + 240 * o
            coarse = 8400 + 24 * MTAB[PY.split] + 240 * OTAB[PY.split]
            if PY.split == (6, 1, 1):
                coarse = 10320
            return 'C3', 'C3 X=(6,4,2) (iii) Y=%s' % (PY.split,), fine, coarse
        if sx == (7, 5):
            X5 = PX.classes[1]
            P5 = Prof(X5, PX.n)
            s3 = P5.anybad & (np.abs(P5.sig) == 3)
            if not s3.any():
                return 'C3', 'C3 X=(7,5) (i)', 5488, 5488
            lv5 = set()
            for s in np.nonzero(s3)[0]:
                lv5 |= P5.levels_of[int(s)]
            assert len(lv5) == 1, ('signings of sum +-3 of X_5 with two levels', PX.elems, PX.n)
            v5 = min(lv5)
            if v5 < PY.j:
                return 'C3', 'C3 X=(7,5) (ii)', 10080, 10080
            fine = min(10080, 5040 + 168 * PY.M) + 168 * o
            coarse = min(10080, 5040 + 168 * MTAB[PY.split]) + 168 * OTAB[PY.split]
            if PY.split == (6, 1, 1):
                coarse = 6384
            return 'C3', 'C3 X=(7,5) (iii) Y=%s' % (PY.split,), fine, coarse
        return 'C3', 'C3 X=%s' % (sx,), C3TAB[sx], C3TAB[sx]
    return "C3'", "C3'", 4976, 4976

def crt(res, mods):
    """the residue modulo the product with the given residues modulo the pairwise coprime mods"""
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n
