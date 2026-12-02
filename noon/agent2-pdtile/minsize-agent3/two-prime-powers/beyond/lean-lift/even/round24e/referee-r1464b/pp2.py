# Referee (second look): Lemma P+ (Statement 3+) and the last sentence of Statement 1 against the set of pairs formed
# from the definition, with my own counter (cnt24.bad_idx).  X fourteen elements, Y six, on one odd modulus.
import sys, time, random
import numpy as np
import cnt24
from cnt24 import bad_idx, divisors, sums_table, crt

FAIL = []
def check(c, msg):
    if not c:
        FAIL.append(msg); print("*** FAILED:", msg); sys.stdout.flush()

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v

def bad_sets(M, n):
    out = {}
    for d in divisors(n):
        a = np.zeros(1 << len(M), dtype=bool); a[bad_idx(M, d)] = True; out[d] = a
    return out

def split(M, K):
    """split level j (None if none up to K) and the lists of INDICES of the classes modulo 3^j, largest first"""
    for j in range(1, K + 1):
        cl = {}
        for i, b in enumerate(M):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, [list(range(len(M)))]

def restrict(idx_list, m):
    """for every signing index of m elements, the index of its part on the elements idx_list"""
    full = np.arange(1 << m)
    out = np.zeros(1 << m, dtype=np.int64)
    for t, i in enumerate(idx_list):
        out |= ((full >> i) & 1) << t
    return out

def level_pairs(bx, by, sx, sy, n):
    """lev[v] = matrix (signings of Y) x (signings of X): the pairs of the definition with a divisor of level v"""
    K = v3(n); n1 = n // 3 ** K
    mask = (sy[:, None].astype(np.int16) + sx[None, :]) != 0
    lev = {v: np.zeros((len(sy), len(sx)), dtype=bool) for v in range(1, K + 1)}
    for e in divisors(n1):
        G = np.zeros((len(sy), len(sx)), dtype=bool)
        for e2 in divisors(e):
            G |= by[e2][:, None] & bx[e2][None, :]
        for v in range(1, K + 1):
            d = 3 ** v * e
            lev[v] |= by[d][:, None] & bx[d][None, :] & ~G & mask
    return lev

def common_pairs(bx, by, sx, sy):
    """pairs bad at one common divisor (any), not both of sum 0"""
    P = np.zeros((len(sy), len(sx)), dtype=bool)
    for d in bx:
        P |= by[d][:, None] & bx[d][None, :]
    P &= ~((sy[:, None] == 0) & (sx[None, :] == 0))
    return P

def one(X, Y, n, stats, label=None, expect=None):
    K = v3(n); n1 = n // 3 ** K
    es = divisors(n1)
    sx = sums_table(14); sy = sums_table(6)
    bx = bad_sets(X, n); by = bad_sets(Y, n)
    lev = level_pairs(bx, by, sx, sy, n)
    P = np.zeros((64, 16384), dtype=bool)
    for v in lev:
        P |= lev[v]
    c = int(P.sum())
    jX, clsX = split(X, K)
    sp = tuple(len(q) for q in clsX)
    # Y
    OY = np.zeros(64, dtype=bool); levO = set()
    for d in by:
        a = by[d] & (sy != 0)
        if a.any():
            OY |= a; levO.add(v3(d))
    check(int(OY.sum()) <= 2 and len(levO) <= 1, "O(Y): %d signings at levels %s" % (int(OY.sum()), levO))
    vY = min(levO) if levO else None
    jY, clsY = split(Y, K)
    c2b = bool(levO) and jX is not None and vY > jX
    case = "C1" if not levO else ("C2b" if c2b else "C2a")
    # Fact II14, the added clause
    if jX is not None:
        II = np.zeros(16384, dtype=bool)
        for d in bx:
            if v3(d) == jX:
                II |= bx[d]
        if len(sp) == 3:
            check(int(II.sum()) <= 2178, "Fact II14: |II(X)| = %d > 2178 for %s" % (int(II.sum()), sp))
            st = stats.setdefault("II(X), three classes", [0, 0]); st[0] += 1; st[1] = max(st[1], int(II.sum()))
    # every pair: 11896, and (O5)
    check(c <= 11896, "|P| = %d > 11896" % c)
    if c > 11856:
        ok = sp == (6, 4, 4)
        if ok:
            X6, D, D2 = [[X[i] for i in q] for q in clsX]
            for U in (X6 + D, X6 + D2):
                su = sums_table(10); a = np.zeros(1024, dtype=bool)
                for e in es:
                    a[bad_idx(U, e)] = True
                ok = ok and bool((a & (su != 0)).any())
            r = [restrict(q, 14) for q in clsX]
            s6 = sums_table(6)[r[0]]; s4 = sums_table(4)
            uneq = ~((s6 == s4[r[1]]) & (s6 == s4[r[2]]))
            ok = ok and bool((II & (sx != 0) & uneq).any())
        check(ok, "(O5): |P| = %d > 11856 without its condition; X %s Y %s n %d" % (c, X, Y, n))
        st = stats.setdefault("(O5): pairs with more than 11856 (all (6,4,4) with both unions in N')", [0, 0]); st[0] += 1; st[1] = max(st[1], c)
    key = "%s %s" % (case, sp)
    if c2b:
        ZII = np.zeros(16384, dtype=bool)
        for e in es:
            nb = np.zeros(16384, dtype=bool)
            for e2 in divisors(e):
                nb |= bx[e2]
            ZII |= bx[3 ** jX * e] & ~nb
        nZ = int(ZII.sum())
        atj = int(lev[jX].sum())
        rho = int((P & ~lev[jX]).sum())
        check(atj <= 20 * nZ, "pairs with a divisor of level j_X: %d > 20 |Z_II| = %d" % (atj, 20 * nZ))
        check(c <= 20 * nZ + rho, "|P| > 20 |Z_II| + rho")
        if sp == (10, 2, 2):
            X10 = [X[i] for i in clsX[0]]
            b10 = bad_sets(X10, n); s10 = sums_table(10)
            l10 = level_pairs(b10, by, s10, sy, n)
            P10 = np.zeros((64, 1024), dtype=bool)
            for v in l10:
                P10 |= l10[v]
            c10 = int(P10.sum())
            j10, _ = split(X10, K)
            sub_a = j10 is None or vY <= j10
            check(rho <= 4 * c10, "(O1): rho = %d > 4 |P(X_10,Y)| = %d" % (rho, 4 * c10))
            check(c10 <= 824, "(O1): |P(X_10,Y)| = %d > 824" % c10)
            if sub_a:
                check(c10 <= 816, "(O1): |P(X_10,Y)| = %d > 816 with v_Y <= j_10; X10 %s Y %s n %d" % (c10, X10, Y, n))
            check(nZ <= 428, "|Z_II(X)| = %d > 428 for (10,2,2)" % nZ)
            check(c <= 11856, "(O1): |P| = %d > 11856 for (10,2,2); X %s Y %s n %d" % (c, X, Y, n))
            # the step: a signing of N'(X_10) outside O*(X_10) has at most 2 partners of sum 0; (U10)
            N10 = np.zeros(1024, dtype=bool)
            for e in es:
                N10 |= b10[e]
            N10 &= (s10 != 0)
            Ostar = np.zeros(1024, dtype=bool)
            if j10 is not None:
                for d in b10:
                    if v3(d) >= j10:
                        Ostar |= b10[d]
                Ostar &= (s10 != 0)
            partners = (P10 & (sy[:, None] == 0)).sum(axis=0)
            sel = np.flatnonzero(N10 & ~Ostar)
            mx = int(partners[sel].max()) if len(sel) else 0
            check(mx <= 2, "(O1): a signing of N'(X_10) outside O* with %d partners of sum 0" % mx)
            for h in np.flatnonzero(N10):
                Dh = [e for e in es if b10[e][h]]
                check(any(all(e % e0 == 0 for e in Dh) for e0 in Dh), "(U10) fails: divisors %s" % Dh)
            st = stats.setdefault("(O1) sub-case %s: [pairs, largest |P(X_10,Y)|, largest |P|, largest number of partners of sum 0 of a signing of N'(X_10) outside O*, pairs where such a signing has a partner]" % ("(a) v_Y <= j_10" if sub_a else "(b) v_Y > j_10"), [0, 0, 0, 0, 0])
            st[0] += 1; st[1] = max(st[1], c10); st[2] = max(st[2], c); st[3] = max(st[3], mx); st[4] += (mx > 0)
        elif sp == (6, 6, 2):
            Kc = [X[i] for i in clsX[0]]; K2 = [X[i] for i in clsX[1]]
            bk = bad_sets(Kc, n); bk2 = bad_sets(K2, n); s6 = sums_table(6)
            T = np.zeros((64, 64, 64), dtype=bool)
            for d in bk:
                T |= by[d][:, None, None] & bk2[d][None, :, None] & bk[d][None, None, :]
            T &= ~((sy[:, None, None] == 0) & (s6[None, :, None] == 0) & (s6[None, None, :] == 0))
            nT = int(T.sum())
            check(nT <= 1248, "(O2): %d triples > 1248" % nT)
            check(rho <= 2 * nT, "(O2): rho = %d > 2 x %d triples" % (rho, nT))
            check(nZ <= 450, "|Z_II| > 450 for (6,6,2)")
            check(c <= 11496, "(O2): |P| = %d > 11496 for (6,6,2); X %s Y %s n %d" % (c, X, Y, n))
            st = stats.setdefault("(O2): [pairs, largest number of triples, largest |P|]", [0, 0, 0]); st[0] += 1; st[1] = max(st[1], nT); st[2] = max(st[2], c)
        elif sp == (8, 4, 2):
            X8 = [X[i] for i in clsX[0]]
            b8 = bad_sets(X8, n)
            n8 = int(common_pairs(b8, by, sums_table(8), sy).sum())
            check(n8 <= 208, "(O3): %d pairs of (X_8, Y) > 208" % n8)
            check(rho <= 12 * n8, "(O3): rho = %d > 12 x %d" % (rho, n8))
            check(nZ <= 460, "|Z_II| > 460 for (8,4,2)")
            check(c <= 11696, "(O3): |P| = %d > 11696 for (8,4,2); X %s Y %s n %d" % (c, X, Y, n))
            st = stats.setdefault("(O3): [pairs, largest number of pairs of (X_8, Y), largest |P|]", [0, 0, 0]); st[0] += 1; st[1] = max(st[1], n8); st[2] = max(st[2], c)
        elif sp == (6, 4, 4):
            X6 = [X[i] for i in clsX[0]]
            b6 = bad_sets(X6, n); s6 = sums_table(6)
            n6 = int(common_pairs(b6, by, s6, sy).sum())
            O6 = False
            for d in b6:
                O6 = O6 or bool((b6[d] & (s6 != 0)).any())
            check(n6 <= 56 and (O6 or n6 <= 40), "(O4): %d pairs of (X_6, Y), O(X_6) %s" % (n6, "not empty" if O6 else "empty"))
            check(rho <= 36 * n6, "(O4): rho = %d > 36 x %d" % (rho, n6))
            check(nZ <= 494, "|Z_II| > 494 for (6,4,4)")
            st = stats.setdefault("(O4): [pairs, largest number of pairs of (X_6, Y), largest |P|, largest |Z_II(X)|]", [0, 0, 0, 0]); st[0] += 1; st[1] = max(st[1], n6); st[2] = max(st[2], c); st[3] = max(st[3], nZ)
    s = stats.setdefault(key, [0, 0]); s[0] += 1; s[1] = max(s[1], c)
    if label:
        print("%s: Z_%d X = %s Y = %s: |P| = %d, case %s, 3-split of X %s%s" % (label, n, X, Y, c, case, sp, "" if expect is None else ("; expected %d: %s" % (expect, "EQUAL" if c == expect else "DIFFERS"))))
        if expect is not None:
            check(c == expect, "named pair: %d, not %d" % (c, expect))
        sys.stdout.flush()
    return c

def tree(rnd, cls, npairs, K, deep=0):
    top = 3 ** (K - 1)
    pal = [rnd.randrange(top) for _ in range(rnd.choice([1, 1, 2, 3]))]
    out = []
    for _ in range(npairs):
        lev = rnd.randrange(deep, K)
        t = (rnd.choice(pal) + 3 ** lev * rnd.randrange(3)) % top
        if rnd.random() < 0.25:
            t = (t + 3 ** rnd.randrange(K - 1) * rnd.randrange(3)) % top
        out.append(cls + 3 * t)
    return out

def gen(rnd):
    K = rnd.choice([3, 4, 4, 5]); m5 = rnd.choice([1, 5, 5, 5, 25]); m7 = rnd.choice([1, 1, 7])
    n = 3 ** K * m5 * m7
    sp = rnd.choice([(10, 2, 2), (10, 2, 2), (6, 6, 2), (8, 4, 2), (6, 4, 4), (6, 4, 4)])
    res3 = []; who = []
    for cls, s in enumerate(sp):
        deep = 0 if s > 2 else K - 1
        if s == 10 and rnd.random() < 0.5:
            deep = rnd.choice([1, 2, K - 1])          # the class of ten splits late or not at all
        pr = tree(rnd, cls, s // 2, K, deep)
        if s <= 4 and rnd.random() < 0.7:
            pr = [pr[0]] * (s // 2)                      # a class of two or four of equal elements
        res3 += pr; who += [cls] * (s // 2)
    # residues modulo 5 and 7 of the seven pairs
    kind5 = rnd.choice(["pal", "ten", "six", "free"])
    r5 = []
    if kind5 == "ten" and m5 > 1:        # the largest class in the five classes (pairs), the others anywhere
        k = 0
        for w in who:
            if w == 0:
                r5.append(k % 5); k += 1
            else:
                r5.append(rnd.randrange(5))
    elif kind5 == "six" and m5 > 1:      # three pairs of class 0 in three classes, the pairs of the others in the two other classes
        k = 0
        for w in who:
            if w == 0:
                r5.append(k % 3); k += 1
            else:
                r5.append(rnd.choice([3, 4]))
    else:
        pal = [rnd.randrange(m5) for _ in range(rnd.choice([1, 2, 3, 5]))]
        r5 = [rnd.choice(pal) for _ in who]
    if m5 == 25:
        r5 = [x % 5 + 5 * rnd.randrange(rnd.choice([1, 5])) for x in r5]
    pal7 = [rnd.randrange(m7) for _ in range(rnd.choice([1, 2, 7]))]
    r7 = [rnd.choice(pal7) for _ in who]
    X = []
    for a, b, c in zip(res3, r5, r7):
        X += [crt([a, b, c], [3 ** K, m5, m7])] * 2
    if rnd.random() < 0.15:      # a single element moved at 5 or 7
        i = rnd.randrange(14); m = rnd.choice([m5, m7])
        if m > 1:
            X[i] = crt([X[i] % (n // m), rnd.randrange(m)], [n // m, m])
    # Y
    ky = rnd.choice(["pairs", "pairs", "pairs", "split5", "split5", "33", "any"])
    base = rnd.randrange(3 ** K)
    if ky in ("pairs", "split5"):
        L = rnd.randrange(1, K + 1)
        ys = [(base + t * 3 ** (L - 1)) % 3 ** K for t in range(3)]
        if ky == "pairs" or m5 * m7 == 1:
            q = [rnd.randrange(m5) for _ in range(3)] if rnd.random() < 0.5 else [rnd.randrange(m5)] * 3
            q7 = [rnd.randrange(m7)] * 3
            Y = []
            for a, b, c in zip(ys, q, q7):
                Y += [crt([a, b, c], [3 ** K, m5, m7])] * 2
        else:       # the two elements of each pair differ modulo 5 (or 7) in the same way
            m = m5 if m5 > 1 else m7
            r, r2 = rnd.sample(range(m), 2)
            oth = rnd.randrange(m7 if m == m5 else m5)
            Y = []
            for a in ys:
                for rr in (r, r2):
                    Y.append(crt([a, rr, oth], [3 ** K, m, (m7 if m == m5 else m5)]))
    elif ky == "33":
        L = rnd.randrange(1, K); L2 = rnd.randrange(L + 1, K + 1)
        Y = []
        for t in range(2):
            for u in range(3):
                Y.append(crt([(base + t * 3 ** (L - 1) + u * 3 ** (L2 - 1)) % 3 ** K, rnd.randrange(m5) if rnd.random() < 0.2 else 0, 0], [3 ** K, m5, m7]))
    else:
        Y = [rnd.randrange(n) for _ in range(6)]
        if rnd.random() < 0.5:
            Y = [Y[0]] * 6
    return X, Y, n

def gena(rnd):
    """aimed at (O1), sub-case (a): X_10 with N'(X_10) not empty and no split level (or a late one); Y three pairs
    split at a level v_Y <= j_10 whose two elements differ modulo 5, 7 or 25 in equal or in mixed ways"""
    K = rnd.choice([3, 4]); m5 = rnd.choice([5, 5, 25]); m7 = rnd.choice([1, 7, 7])
    n = 3 ** K * m5 * m7
    c0 = 3 * rnd.randrange(3 ** (K - 1))
    late = rnd.random() < 0.4
    kind = rnd.choice(["pairs5", "pairs5", "two25", "seven"])
    X = []
    for i in range(10):
        t = c0
        if late:
            t = (c0 + 3 ** (K - 1) * rnd.choice([0, 0, 1, 2]) * (1 if i >= 4 else 0)) % 3 ** K
        if kind == "pairs5" or (kind == "two25" and m5 == 5) or (kind == "seven" and m7 == 1):
            r5 = (i // 2) % 5 + (5 * rnd.randrange(5) if m5 == 25 and rnd.random() < 0.3 else 0); r7 = rnd.choice([0, 0, rnd.randrange(m7)])
        elif kind == "two25":
            r5 = (i // 5) + 5 * (i % 5); r7 = 0
        else:       # (4,1^6) at 7 with (6,1,1,1,1) at 5: the four in one class modulo 7, the six in the six others; the six in one class modulo 5
            r7 = 0 if i < 4 else i - 3
            r5 = (i + 1) if i < 4 else 0
            r5 %= 5
        X.append(crt([t, r5 % m5, r7 % m7], [3 ** K, m5, m7]))
    for cls in (1, 2):
        b = crt([cls + 3 * rnd.randrange(3 ** (K - 1)), rnd.randrange(m5), rnd.randrange(m7)], [3 ** K, m5, m7])
        X += [b, b]
    L = rnd.randrange(2, K + 1)
    base = rnd.randrange(3 ** K)
    Y = []
    dif = [(rnd.randrange(m5), rnd.randrange(m7)) for _ in range(rnd.choice([1, 2, 2, 3]))]
    r0 = (rnd.randrange(m5), rnd.randrange(m7))
    for t in range(3):
        a = (base + t * 3 ** (L - 1)) % 3 ** K
        d5, d7 = rnd.choice(dif)
        if rnd.random() < 0.3:
            d5, d7 = (-d5) % m5, (-d7) % m7
        s5, s7 = r0 if rnd.random() < 0.7 else (rnd.randrange(m5), rnd.randrange(m7))
        Y.append(crt([a, s5, s7], [3 ** K, m5, m7]))
        Y.append(crt([a, (s5 + d5) % m5, (s7 + d7) % m7], [3 ** K, m5, m7]))
    return X, Y, n

def main():
    mode = sys.argv[1]
    stats = {}; t0 = time.time()
    if mode == "named":
        one([0, 0, 111, 111, 87, 87, 28, 28, 109, 109, 83, 83, 29, 29], [0, 0, 90, 90, 45, 45], 135, stats, "the author's pair with 11896", 11896)
        one([0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 9, 9, 18, 18], 27, stats, "the tree of 11856 on Z_27", 11856)
        one([324, 324, 918, 918, 1431, 1431, 327, 327, 1869, 1869, 325, 325, 2270, 2270], [574, 574, 259, 259, 2779, 2779], 2835, stats, "referee r1464a's (10,2,2) with v_Y < j_6", 11856)
        one([1460, 1460, 1461, 1461, 2679, 2679, 3903, 3903, 4617, 4617, 5856, 5856, 8020, 8020], [0, 0, 2835, 2835, 5670, 5670], 8505, stats, "the author's (10,2,2) of the run deep-31", 11856)
        one([0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 2, 2], [0, 0, 27, 27, 54, 54], 81, stats, "the author's tree with X of 3-split (10,2,2) on Z_81", 11696)
        one([0, 0, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2], [0, 0, 27, 27, 54, 54], 243, stats, "MINE: (6,6,2), the classes of six split at the levels 2 and 3, Y at level 4", 11496)
        one([0, 0, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2], [0, 0, 81, 81, 162, 162], 243, stats, "MINE: the same X, Y split at level 5", 11496)
        one([56, 56, 103, 103, 412, 412, 756, 756, 974, 974, 1539, 1539, 1945, 1945], [405, 405, 1305, 1305, 2043, 2043], 2835, stats, "the author's (6,4,4) with 11880 (run climb-75)", 11880)
        one([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], [0] * 6, 945, stats, "referee r1464a's pair of case (C1)", 11600)
        # MINE: a signing of N'(X_10) outside O* WITH two partners of sum 0: X_10 five pairs in the five classes modulo 5
        # and all congruent modulo 81; Y three pairs split at level 2, the two elements of each pair 0 and 1 modulo 5
        X = [crt([0, r], [81, 5]) for r in range(5) for _ in (0, 1)] + [crt([1, 0], [81, 5])] * 2 + [crt([2, 0], [81, 5])] * 2
        Y = [crt([a, r], [81, 5]) for a in (4, 13, 22) for r in (0, 1)]
        one(X, Y, 405, stats, "MINE: (10,2,2) with X_10 a full group at 5, the pairs of Y split at 5")
    else:
        rnd = random.Random(int(sys.argv[2])); seconds = int(sys.argv[3]); k = 0
        while time.time() - t0 < seconds:
            X, Y, n = gena(rnd) if mode == "gena" else gen(rnd)
            one(X, Y, n, stats); k += 1
        print("pairs (X, Y) of the generator: %d in %d s" % (k, time.time() - t0))
    for key in sorted(stats):
        print("   %-40s %s" % (key, stats[key]))
    print("FAILURES: %d %s" % (len(FAIL), FAIL[:6]))

main()
