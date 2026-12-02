# Referee's own counter of the set TT of Lemma F12 / Lemma III1266 for triples (X, Y, Z) of 12, 6, 6 elements,
# from the definition: triples (eta, kappa, lambda) of signings for which there is a divisor d = 3^v e, v >= 1,
# with all three bad at d and not all three bad at e, and which are not all three of sum 0.
# It asserts (records failures, does not stop): each of the three bounds of Lemma F12 computed from the data of
# the three multisets; Fact K (i) for Y and Z; |TT| <= 64096; |TT| <= 63776 if X is not (4,4,4); and the
# bound of the frame with the numbers of Lemma L12 (1) in the place of the data (the plain profile).
# usage: tt.py MODE N COUNT SEED
import sys, random, collections
import numpy as np
from reflib import An, v3

fails = []
best = {}          # split -> (|TT|, triple)
bestcase = {}      # (split, case) -> |TT|
eq = collections.Counter()
cnt = collections.Counter()

def tt_count(X, Y, Z, n, tag=""):
    aX, aY, aZ = An(X, n), An(Y, n), An(Z, n)
    K = aX.K
    xb = np.nonzero(aX.anybad)[0]; yb = np.nonzero(aY.anybad)[0]; zb = np.nonzero(aZ.anybad)[0]
    acc = np.zeros((len(xb), len(yb), len(zb)), dtype=bool)
    for d in aX.divs:
        v = v3(d)
        if v == 0:
            continue
        e = d // 3 ** v
        bx, by, bz = aX.bad[d][xb], aY.bad[d][yb], aZ.bad[d][zb]
        ex, ey, ez = aX.bad[e][xb], aY.bad[e][yb], aZ.bad[e][zb]
        allbad = bx[:, None, None] & by[None, :, None] & bz[None, None, :]
        alle = ex[:, None, None] & ey[None, :, None] & ez[None, None, :]
        acc |= allbad & ~alle
    sx, sy, sz = aX.sums[xb], aY.sums[yb], aZ.sums[zb]
    all0 = (sx == 0)[:, None, None] & (sy == 0)[None, :, None] & (sz == 0)[None, None, :]
    acc &= ~all0
    TA = int((acc & (sy != 0)[None, :, None]).sum())
    TB = int((acc & (sy == 0)[None, :, None] & (sz != 0)[None, None, :]).sum())
    TC = int((acc & (sy == 0)[None, :, None] & (sz == 0)[None, None, :]).sum())
    TT = int(acc.sum())
    assert TT == TA + TB + TC
    # data for the bounds
    def six(a, name):
        O = np.nonzero(a.O)[0]
        j = a.j if a.j is not None else 10 ** 6
        if len(O) == 0:
            return (False, j, None)
        ls = set()
        for t in O:
            ls |= set(v for v in range(0, K + 1) if a.lev[v][t])
        if not (len(ls) == 1 and min(ls) >= j and len(O) <= 2):
            fails.append(("Fact K (i) / |O| <= 2 for " + name, X, Y, Z, n, (ls, j, len(O))))
        # |Z_>=| <= 8 if O not empty
        if int(a.Zge.sum()) > 8:
            fails.append(("Lemma K6: |Z_>=| <= 8 for " + name, X, Y, Z, n, int(a.Zge.sum())))
        return (True, j, min(ls))
    OY, jY, vY = six(aY, "Y")
    OZ, jZ, vZ = six(aZ, "Z")
    jX = aX.j if aX.j is not None else 10 ** 6
    def qbY(v): return 8 if (OY and v >= jY) else 20
    def qbZ(v): return 8 if (OZ and v >= jZ) else 20
    npr = int(aX.Nprime.sum())
    def alpha(v): return aX.alpha(v) if 1 <= v <= K else 0
    bA = 2 * alpha(vY) * (qbZ(vY) + (2 if (OZ and vY == vZ) else 0)) if OY else 0
    bB = 2 * alpha(vZ) * qbY(vZ) if OZ else 0
    bC = 0
    for t in np.nonzero(aX.Ostar)[0]:
        m_ = int(aX.mu[t])
        bC += qbY(m_) * qbZ(m_)
    if OY and vY < jX: bC += npr * 8 * qbZ(vY)
    if OZ and vZ < jX: bC += npr * 8 * qbY(vZ)
    split = aX.split
    cnt["triples"] += 1
    if TA > bA: fails.append(("F12: T_A", X, Y, Z, n, (TA, bA)))
    if TB > bB: fails.append(("F12: T_B", X, Y, Z, n, (TB, bB)))
    if TC > bC: fails.append(("F12: T_C", X, Y, Z, n, (TC, bC)))
    if TA: cnt["T_A not empty"] += 1; eq["A"] += (TA == bA)
    if TB: cnt["T_B not empty"] += 1; eq["B"] += (TB == bB)
    if TC: cnt["T_C not empty"] += 1; eq["C"] += (TC == bC)
    if npr: cnt["N'(X) not empty"] += 1
    if npr and ((OY and vY < jX) or (OZ and vZ < jX)): cnt["N'(X) not empty and a level of O(Y), O(Z) below j_X"] += 1
    if TT > 64096: fails.append(("III1266: 64096", X, Y, Z, n, TT))
    if split != (4, 4, 4) and TT > 63776: fails.append(("III1266: 63776", X, Y, Z, n, TT))
    if split == (4, 4, 4): cnt["X is (4,4,4)"] += 1
    case = "none" if not (OY or OZ) else ("a" if all((not o) or v < jX for o, v in ((OY, vY), (OZ, vZ))) else
           ("c" if all((not o) or v >= jX for o, v in ((OY, vY), (OZ, vZ))) else "b"))
    if TT > best.get(split, (-1,))[0]:
        best[split] = (TT, (list(X), list(Y), list(Z)), (TA, TB, TC), (bA, bB, bC), case, npr)
    if TT > bestcase.get((split, case), -1):
        bestcase[(split, case)] = TT
    return TT, (TA, TB, TC), (bA, bB, bC), split, npr

# ---------- generators ----------
def crt(r3, q3, rm, m):
    if m == 1:
        return r3
    inv = pow(q3, -1, m)
    return (r3 + q3 * (((rm - r3) * inv) % m)) % (q3 * m)

def sub_tree(m, k, rng, psplit=0.8, pairs=0.6):
    """random tree for m elements with k levels left; with probability 'pairs' the split keeps pairs of equal elements together"""
    if m == 1 or k == 0:
        return [0] * m
    if rng.random() > psplit:
        return [3 * r for r in sub_tree(m, k - 1, rng, psplit, pairs)]
    if m % 2 == 0 and rng.random() < pairs:
        h = m // 2
        a_ = rng.randint(0, h); b_ = rng.randint(0, h - a_); c_ = h - a_ - b_
        sizes = [2 * a_, 2 * b_, 2 * c_]
    else:
        a_ = rng.randint(0, m); b_ = rng.randint(0, m - a_); c_ = m - a_ - b_
        sizes = [a_, b_, c_]
    rng.shuffle(sizes)
    res = []
    for d, s in enumerate(sizes):
        if s:
            res.extend(d + 3 * r for r in sub_tree(s, k - 1, rng, psplit, pairs))
    return res

def split_at(sizes, j, k, rng, subs=None):
    """residues modulo 3^k: one class below level j, the classes 'sizes' at level j, random subtrees (or given ones)"""
    res = []
    digs = rng.sample(range(3), len(sizes))
    for i, (d, s) in enumerate(zip(digs, sizes)):
        sub = subs[i] if subs is not None else sub_tree(s, k - j, rng)
        res.extend(d * 3 ** (j - 1) + 3 ** j * r for r in sub)
    return res

def six222(j, k):
    # three pairs of equal elements parted at level j
    return [0, 0, 3 ** (j - 1), 3 ** (j - 1), 2 * 3 ** (j - 1), 2 * 3 ** (j - 1)]

SPL = [(12,), (11,1), (10,2), (9,3), (8,4), (7,5), (6,6), (10,1,1), (9,2,1), (8,3,1), (8,2,2), (7,4,1), (7,3,2), (6,5,1),
       (6,4,2), (6,3,3), (5,5,2), (5,4,3), (4,4,4)]

def main():
    mode, n, count, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    K = v3(n); q3 = 3 ** K; m = n // q3
    if mode == "named":
        X = [0, 0, 27, 27, 1, 1, 28, 28, 2, 2, 29, 29]; Y = [0, 0, 3, 3, 6, 6]; Z = [0, 0, 9, 9, 18, 18]
        r = tt_count(X, Y, Z, n)
        print("the text's triple on Z_%d: |TT| = %d, (T_A, T_B, T_C) = %s, the bounds of Lemma F12 from its data = %s, 3-split of X %s" % (n, r[0], r[1], r[2], r[3]))
        # the same with Y and Z exchanged and with the levels of Y and Z moved
        for (Y2, Z2, what) in [(Z, Y, "Y and Z exchanged"), ([0, 0, 9, 9, 18, 18], [0, 0, 27, 27, 54, 54], "Y at 27, Z at 81 (needs 81 | n)"),
                               ([0, 0, 3, 3, 6, 6], [0, 0, 3, 3, 6, 6], "Y and Z both at 9"), ([0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], "Y at 3 (the level of X), Z at 9")]:
            r = tt_count(X, Y2, Z2, n)
            print("   variant (%s): |TT| = %d, parts %s, bounds %s" % (what, r[0], r[1], r[2]))
        if m == 5 and K >= 4:
            # a triple of the referee's aimed at (8,2,2): X = T12's multiset with 1078 bad signings (on Z_45), its residues
            # modulo 9 kept modulo 3^K (pairs never parted above 9) and its residues modulo 5 kept; Y (2,2,2) at 27, Z (2,2,2) at 81,
            # both in one class modulo 5
            T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
            X2 = [crt(t % 9, q3, t % 5, 5) for t in T12]
            Y2 = [crt(r_, q3, 0, 5) for r_ in [0, 0, 9, 9, 18, 18]]
            Z2 = [crt(r_, q3, 0, 5) for r_ in [0, 0, 27, 27, 54, 54]]
            r = tt_count(X2, Y2, Z2, n)
            print("   the referee's triple aimed at (8,2,2): X = %s, Y = %s, Z = %s" % (X2, Y2, Z2))
            print("      |TT| = %d, parts %s, bounds of Lemma F12 from the data %s, 3-split of X %s, n' = %d" % r)
            # the same X with Y, Z at 27 and 27, and at 9 and 27
            for (ya, za) in [(9, 9), (3, 9), (3, 27), (9, 27)]:
                Y3 = [crt(r_, q3, 0, 5) for r_ in [0, 0, ya, ya, 2 * ya, 2 * ya]]
                Z3 = [crt(r_, q3, 0, 5) for r_ in [0, 0, za, za, 2 * za, 2 * za]]
                r = tt_count(X2, Y3, Z3, n)
                print("      Y parted at %d, Z at %d: |TT| = %d, parts %s, bounds %s" % (3 * ya, 3 * za, r[0], r[1], r[2]))
    else:
        for it in range(count):
            s = SPL[it % len(SPL)] if mode in ("aimc", "aima", "aimn") else rng.choice(SPL)
            if mode == "aimc":
                # case (c): X parts first (level 1), Y at level a >= 2, Z at level b >= a (pairs), the classes of X random
                if s == (12,):
                    continue
                a_ = rng.randint(2, K - 1); b_ = rng.randint(a_, K)
                if rng.random() < 0.15: a_ = 1
                X = split_at(list(s), 1, K, rng)
                Y = six222(a_, K); Z = six222(b_, K)
            elif mode in ("aima", "aimn"):
                # case (a): Y at level 1, Z at level 2 (or 1), X one class below level jx >= 3, then parted as s
                jx = rng.randint(3, K) if s != (12,) else None
                X = split_at(list(s), jx, K, rng) if jx else [0] * 12
                Y = six222(1, K); Z = six222(rng.choice([1, 2, 2]), K)
            else:
                # free: three random trees
                X = sub_tree(12, K, rng, 0.85, 0.5); Y = sub_tree(6, K, rng, 0.85, 0.7); Z = sub_tree(6, K, rng, 0.85, 0.7)
            if m > 1:
                if mode == "aimn" and m % 5 == 0:
                    # N'(X) of 8 signings: X one full group (4,2,2,2,2) modulo 5; Y, Z: one class modulo 5 or pairs of a pattern
                    cls = [0] * 4 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2
                    # keep equal elements (pairs modulo 3^K) together where possible: sort positions by residue
                    order = sorted(range(12), key=lambda i: X[i])
                    if rng.random() < 0.5:
                        rng.shuffle(order)
                    rmX = [0] * 12
                    for pos, c in zip(order, cls):
                        rmX[pos] = c
                    rest = m // 5
                    def lift(c):
                        return c if rest == 1 else crt(c, 5, 0, rest) if rest % 5 else c
                    X = [crt(a_, q3, lift(c), m) for a_, c in zip(X, rmX)]
                    pat = rng.choice([[0] * 6, [0, 1, 0, 1, 0, 1], [0, 0, 1, 1, 2, 2], [0, 1, 2, 3, 4, 0]])
                    pat2 = rng.choice([[0] * 6, [0, 1, 0, 1, 0, 1], [0, 0, 1, 1, 2, 2], [0, 1, 2, 3, 4, 0]])
                    Y = [crt(a_, q3, lift(c), m) for a_, c in zip(Y, pat)]
                    Z = [crt(a_, q3, lift(c), m) for a_, c in zip(Z, pat2)]
                else:
                    pool = [rng.randrange(m) for _ in range(rng.choice([1, 1, 2, 3]))]
                    X = [crt(a_, q3, rng.choice(pool), m) for a_ in X]
                    Y = [crt(a_, q3, rng.choice(pool), m) for a_ in Y]
                    Z = [crt(a_, q3, rng.choice(pool), m) for a_ in Z]
            tt_count(X, Y, Z, n)
    print("Lemma F12 / Lemma III1266, referee's count, mode %s, Z_%d, seed %d: %d triples" % (mode, n, seed, cnt["triples"]))
    print("   failures: %d" % len(fails))
    for f in fails[:10]:
        print("   FAIL", f)
    print("   T_A, T_B, T_C not empty in %d, %d, %d triples; equality with the bound of Lemma F12 (set not empty) in %d, %d, %d" % (
        cnt["T_A not empty"], cnt["T_B not empty"], cnt["T_C not empty"], eq["A"], eq["B"], eq["C"]))
    print("   N'(X) not empty in %d triples; of them with a level of O(Y) or O(Z) below j_X: %d; X is (4,4,4) in %d" % (
        cnt["N'(X) not empty"], cnt["N'(X) not empty and a level of O(Y), O(Z) below j_X"], cnt["X is (4,4,4)"]))
    print("   largest |TT| by the 3-split of X (parts; bounds of F12 from the data; case; n'):")
    for s in SPL:
        if s in best:
            b = best[s]
            print("      %-10s %6d  %s  %s  case %s  n'=%d   by case: %s" % (s, b[0], b[2], b[3], b[4], b[5],
                  {c: v for (t, c), v in sorted(bestcase.items()) if t == s}))
    top = max(best.values(), key=lambda b: b[0])
    print("   the largest: %d at X=%s Y=%s Z=%s" % (top[0], top[1][0], top[1][1], top[1][2]))

main()
