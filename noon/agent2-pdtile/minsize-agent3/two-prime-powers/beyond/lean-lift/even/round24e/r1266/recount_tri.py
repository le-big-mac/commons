"""R1266, after the reports: the first referee's triple on Z_405 (X = T12's multiset with its residues modulo 9 and
modulo 5 kept) recounted: |TT| with its three parts and their bounds of Lemma F12, and the data of X for Lemma L12 (2)
(O* at and above j_X, n', alpha by level).  Exact (exactn.py through lib1266.py); the sets are formed from the definition."""
import numpy as np
import lib1266 as L
n = 405
X = [5, 5, 247, 247, 251, 251, 162, 162, 164, 164, 83, 83]; Y = [0, 0, 90, 90, 180, 180]; Z = [0, 0, 270, 270, 135, 135]
D = L.divisors(n); idx = {d: t for t, d in enumerate(D)}
PAIRS = [(t, idx[L.e_of(d)]) for t, d in enumerate(D) if d % 3 == 0]
LEV = {}; M0 = 0
for t, d in enumerate(D):
    v = L.v3(d)
    if v == 0: M0 |= 1 << t
    else: LEV[v] = LEV.get(v, 0) | (1 << t)
ok = lambda w: any((w >> t) & 1 and not (w >> te) & 1 for t, te in PAIRS)
S12 = L.sums(12); S6 = L.sums(6); INF = 99
def groups(a, s):
    key = a * 2 + (s == 0); u, c = np.unique(key, return_counts=True)
    return [(int(k) >> 1, bool(int(k) & 1), int(q)) for k, q in zip(u, c) if (int(k) >> 1)]
def six(B):
    _, a = L.sig(B, n); j, sp = L.split(B, n)
    O = np.flatnonzero((a != 0) & (S6 != 0)); lv = sorted({v for i in O for v in LEV if int(a[i]) & LEV[v]})
    assert len(lv) <= 1
    return a, j, (lv[0] if lv else None), sp, len(O)
_, aX = L.sig(X, n); jX, spX = L.split(X, n)
aY, jY, vY, spY, oY = six(Y); aZ, jZ, vZ, spZ, oZ = six(Z)
alpha = {v: int(((aX & LEV[v]) != 0).sum()) for v in LEV}
npr = int((((aX & M0) != 0) & (S12 != 0)).sum())
mu = np.full(1 << 12, INF, dtype=np.int64)
for v in sorted(LEV, reverse=True):
    if v >= jX: mu[(aX & LEV[v]) != 0] = v
ost = (mu < INF) & (S12 != 0)
bad12 = int((aX != 0).sum())
print("X = %s on Z_%d: %d bad signings of 4096; 3-split %s at level %d; n' = %d; |O*| = %d: %d with mu = j_X, %d above; alpha by level %s" % (
    X, n, bad12, spX, jX, npr, int(ost.sum()), int((ost & (mu == jX)).sum()), int((ost & (mu > jX)).sum()), ", ".join("%d: %d" % (v, alpha[v]) for v in sorted(alpha))))
print("Y = %s: 3-split %s at level %s, |O(Y)| = %d at level %s;  Z = %s: 3-split %s at level %s, |O(Z)| = %d at level %s" % (Y, spY, jY, oY, vY, Z, spZ, jZ, oZ, vZ))
qb = lambda j, vK, v: 8 if (vK is not None and v >= j) else 20
tA = tB = tC = 0
for ay, zy, cy in groups(aY, S6):
    for az, zz, cz in groups(aZ, S6):
        w = ay & az
        if not w: continue
        for ax, zx, cx in groups(aX, S12):
            if zx and zy and zz: continue
            if ok(ax & w):
                if not zy: tA += cx * cy * cz
                elif not zz: tB += cx * cy * cz
                else: tC += cx * cy * cz
bA = 2 * alpha[vY] * (qb(jZ, vZ, vY) + (2 if vY == vZ else 0)); bB = 2 * alpha[vZ] * qb(jY, vY, vZ)
bC = int(sum(qb(jY, vY, int(m)) * qb(jZ, vZ, int(m)) for m in mu[ost])) + (npr * 8 * qb(jZ, vZ, vY) if vY < jX else 0) + (npr * 8 * qb(jY, vY, vZ) if vZ < jX else 0)
print("|TT| = %d = %d (T_A; bound %d) + %d (T_B; bound %d) + %d (T_C; bound %d)" % (tA + tB + tC, tA, bA, tB, bB, tC, bC))
assert tA + tB + tC == 63776 and (tA, tB, tC) == (bA, bB, bC) and spX == (8, 2, 2)
assert int(ost.sum()) == 146 and npr == 8 and bad12 == 1078
print("ASSERTED: |TT| = 63776 with X of 3-split (8,2,2), each of the three parts equal to its bound of Lemma F12; |O*(X)| = 146 with n' = 8; X has 1078 bad signings")
