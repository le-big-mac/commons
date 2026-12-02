# Referee's program for the second look: the clauses added after the reports, as the author wrote them,
# held against the set of pairs itself: Lemma P+ (O1) to (O5) and the last sentence of Statement 1 (O6).
# Every pair also goes through refpairs.analyse (all assertions of the first look).
import sys, re, glob, time, random
from math import comb
import numpy as np
import refpairs as R

FAIL2 = []
CNT = {}
BEST = {}


def c2(cond, what, X, Y, n):
    CNT[what.split(':')[0]] = CNT.get(what.split(':')[0], 0) + 1
    if not cond:
        FAIL2.append((what, list(X), list(Y), n))
        print('ASSERTION FAILED (second look): %s on Z_%d X = %s Y = %s' % (what, n, list(X), list(Y)), flush=True)
    return cond


def pairs_pp(IC, IY):
    """the set PP(C, Y) of the text's definition, as a boolean matrix; and by level of the divisor"""
    es = IC.es
    P = np.zeros((len(IC.sum), len(IY.sum)), bool)
    lev = {}
    nz = (IC.sum[:, None] + IY.sum[None, :]) != 0
    H = {}
    for e in es:
        h = np.zeros_like(P)
        for e2 in es:
            if e % e2 == 0:
                h |= np.outer(IC.T[(0, e2)], IY.T[(0, e2)])
        H[e] = h
    for v in range(1, IC.K + 1):
        pl = np.zeros_like(P)
        for e in es:
            bx = IC.T[(v, e)]
            by = IY.T[(v, e)]
            if bx.any() and by.any():
                pl |= np.outer(bx, by) & ~H[e] & nz
        lev[v] = pl
        P |= pl
    return P, lev


def common_bad(IC, IY):
    """pairs of bad signings of two multisets, bad at one common divisor, not both of sum 0"""
    P = np.zeros((len(IC.sum), len(IY.sum)), bool)
    for key in IC.T:
        P |= np.outer(IC.T[key], IY.T[key])
    P &= ~np.outer(IC.sum == 0, IY.sum == 0)
    return P


def part_index(m_all, idx):
    a = np.arange(1 << m_all)
    out = np.zeros(1 << m_all, dtype=np.int64)
    for t, i in enumerate(idx):
        out |= ((a >> i) & 1) << t
    return out


def nprime_count(elems, n):
    I = R.Info(elems, n)
    return int(I.Np.sum())


def plus(X, Y, n):
    IX = R.Info(X, n)
    IY = R.Info(Y, n)
    c = lambda cond, what: c2(cond, what, X, Y, n)
    split = IX.split
    jX = IX.j
    nz = IX.sum != 0
    # ---- (O6): Fact II14 row by row
    if jX is not None and len(split) == 3:
        Nn = {2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
        a = split[0]
        z0 = Nn[14 - a] * comb(a, a // 2)
        nII = int(IX.II.sum())
        c(int((IX.II & ~nz).sum()) <= z0, 'O6: sum 0 in II(X) at most the number of the largest class')
        c(nII <= z0 + R.T14[split][0], 'O6: |II(X)| at most the number of the row')
        c(nII <= (2178 if split == (12, 1, 1) else 1948), 'O6: |II(X)| <= 2178, and <= 1948 outside (12,1,1)')
    P, lev = pairs_pp(IX, IY)
    nP = int(P.sum())
    lv = sorted(set(v for L in IY.Olevels.values() for v in L))
    vY = lv[0] if lv else None
    jY = IY.j
    info = dict(nP=nP, split=split)
    c2b = vY is not None and jX is not None and vY > jX
    # ---- (O5), first half, on every pair
    if nP > 11856:
        ok = c2b and split == (6, 4, 4)
        c(ok, 'O5: more than 11856 pairs only in (C2b) with X of 3-split (6,4,4)')
    if split == (6, 4, 4) and jX is not None:
        # class sums of every signing
        cs = []
        for cl in IX.classes:
            s = np.zeros(len(IX.sum), dtype=np.int64)
            for i in cl:
                s += ((np.arange(len(IX.sum)) >> i) & 1) * 2 - 1
            cs.append(s)
        uneq = ~((cs[0] == cs[1]) & (cs[1] == cs[2]))
        s_uneq = IX.II & nz & uneq
        n6D = nprime_count(R.sub(X, IX.classes[0] + IX.classes[1]), n)
        n6D2 = nprime_count(R.sub(X, IX.classes[0] + IX.classes[2]), n)
        info.update(uneq=int(s_uneq.sum()), n6D=n6D, n6D2=n6D2, ZII=int(IX.ZII.sum()), II0=int((IX.II & nz).sum()))
        if s_uneq.any():
            c(n6D > 0 and n6D2 > 0, 'O5: a signing of II(X) outside F_0 with unequal class sums needs both N\' not empty')
        eq = int((IX.II & nz & ~uneq).sum())
        c(eq <= 492, 'O5: at most 492 signings with three equal class sums other than 0 in II(X)')
        if nP > 11856:
            c(s_uneq.any(), 'O5: more than 11856 pairs needs a signing of II(X) outside F_0 with unequal class sums')
            c(n6D > 0 and n6D2 > 0, 'O5: more than 11856 pairs needs N\'(X_6 u D) and N\'(X_6 u D\') not empty')
    if not c2b:
        return info
    # ---- the pairs with a divisor of a level above j_X (a set that holds the author's rho)
    other = np.zeros_like(P)
    for v in lev:
        if v != jX:
            other |= lev[v]
    rho = int((P & ~lev[jX]).sum())
    part2 = int(other.sum())
    c(rho <= part2, 'rho <= pairs with a divisor above j_X')
    c(int(lev[jX].sum()) <= 20 * int(IX.ZII.sum()), 'P+: pairs with a divisor at level j_X <= 20 |Z_II|')
    c(nP <= 20 * int(IX.ZII.sum()) + rho, 'P+: |PP| <= 20 |Z_II| + rho')
    info.update(rho=rho, part2=part2)
    rows, cols = np.nonzero(other)
    if split == (10, 2, 2):
        idx = IX.classes[0]
        I10 = R.Info(R.sub(X, idx), n)
        P10, _ = pairs_pp(I10, IY)
        n10 = int(P10.sum())
        p10 = part_index(14, idx)
        c(P10[p10[rows], cols].all(), 'O1: the parts (eta_10, kappa) lie in PP(X_10, Y)')
        c(part2 <= 4 * n10, 'O1: rho <= 4 |PP(X_10, Y)|')
        c(n10 <= 824, 'O1: |PP(X_10, Y)| <= 824')
        j10 = I10.j
        if j10 is None or vY <= j10:
            c(n10 <= 816, 'O1: |PP(X_10, Y)| <= 816 if v_Y <= j_10')
        c(nP <= 11856, 'O1: (10,2,2) at most 11856')
        info.update(n10=n10, sub='a' if (j10 is None or vY <= j10) else 'b')
    elif split == (6, 6, 2):
        IK = R.Info(R.sub(X, IX.classes[0]), n)
        IK2 = R.Info(R.sub(X, IX.classes[1]), n)
        T3 = np.zeros((64, 64, 64), bool)
        for key in IK.T:
            a, b, d = IK.T[key], IK2.T[key], IY.T[key]
            if a.any() and b.any() and d.any():
                T3 |= a[:, None, None] & b[None, :, None] & d[None, None, :]
        zz = (IK.sum == 0)[:, None, None] & (IK2.sum == 0)[None, :, None] & (IY.sum == 0)[None, None, :]
        T3 &= ~zz
        n3 = int(T3.sum())
        pk = part_index(14, IX.classes[0])
        pk2 = part_index(14, IX.classes[1])
        c(T3[pk[rows], pk2[rows], cols].all(), 'O2: the parts are triples of Lemma 666')
        c(n3 <= 1248, 'O2: at most 1248 triples (Lemma 666)')
        c(part2 <= 2 * n3, 'O2: rho <= 2 * triples')
        c(nP <= 11496, 'O2: (6,6,2) at most 11496')
        info.update(n3=n3)
    elif split == (8, 4, 2):
        I8 = R.Info(R.sub(X, IX.classes[0]), n)
        P8 = common_bad(I8, IY)
        n8 = int(P8.sum())
        p8 = part_index(14, IX.classes[0])
        c(P8[p8[rows], cols].all(), 'O3: the parts are pairs of Remark P86\'')
        c(n8 <= 208, 'O3: at most 208 pairs (Remark P86\')')
        c(part2 <= 12 * n8, 'O3: rho <= 12 * pairs')
        c(nP <= 11696, 'O3: (8,4,2) at most 11696')
        if I8.O.any():
            levs = [min(L) for L in I8.Olevels.values()]
            if min(levs) >= jY:
                if vY < I8.j:
                    c(part2 <= 12 * 204, 'O3: sub-case (iii), v_Y < j_8: rho <= 12 * 204')
                    info.update(sub='iii<')
                else:
                    c(part2 <= 12 * 160, 'O3: sub-case (iii), v_Y >= j_8: rho <= 12 * 160')
                    info.update(sub='iii>=')
                    msum0 = np.zeros(len(I8.sum), bool)
                    for v in range(I8.j, I8.K + 1):
                        msum0 |= I8.level[v]
                    c(int((msum0 & (I8.sum == 0)).sum()) <= 40, 'O3: Lemma S8, M <= 40')
            else:
                info.update(sub='ii')
        info.update(n8=n8)
    elif split == (6, 4, 4):
        I6 = R.Info(R.sub(X, IX.classes[0]), n)
        P6 = common_bad(I6, IY)
        n6 = int(P6.sum())
        p6 = part_index(14, IX.classes[0])
        c(P6[p6[rows], cols].all(), 'O4: the parts are pairs of Statement 66+')
        c(n6 <= 56, 'O4: at most 56 pairs (Statement 66+)')
        if not I6.O.any():
            c(n6 <= 40, 'O4: at most 40 pairs if O(X_6) is empty')
        c(part2 <= 36 * n6, 'O4: rho <= 36 * pairs')
        c(nP <= 20 * info['ZII'] + 36 * 56, 'O5: |PP| <= 20 |Z_II| + 36 * 56')
        info.update(n6=n6)
    key = str(split)
    if nP > BEST.get(key, (-1,))[0]:
        BEST[key] = (nP, n, list(X), list(Y), dict(info))
    return info


def install():
    orig = R.analyse

    def wrapped(X, Y, n, full=True):
        res = orig(X, Y, n)
        plus(X, Y, n)
        return res
    R.analyse = wrapped


def summary(t0):
    print('--- second look: assertions made, by clause (the count is the number of times the clause was tested)')
    for k in sorted(CNT):
        print('   %-12s %7d' % (k, CNT[k]))
    print('--- largest |PP| met in case (C2b) by the 3-split of X, where the clauses apply')
    for k in sorted(BEST, key=lambda q: -BEST[q][0]):
        b = BEST[k]
        print('   %-12s %6d on Z_%d X=%s Y=%s %s' % (k, b[0], b[1], b[2], b[3], b[4]))
    print('failures of the second look: %d; failures of the assertions of the first look: %d; %.0f s' % (len(FAIL2), len(R.FAIL), time.time() - t0), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'pair':
        X = [56, 56, 103, 103, 412, 412, 756, 756, 974, 974, 1539, 1539, 1945, 1945]
        Y = [405, 405, 1305, 1305, 2043, 2043]
        n = 2835
        res = R.analyse(X, Y, n)
        info = plus(X, Y, n)
        print('the pair with 11880 of the author\'s run climb-75 on Z_2835: |PP| = %d, case %s, frame %d, number %d, %s' % (res[0], res[1], res[3], res[2], res[4]))
        print('   second look: %s' % info)
        IX = R.Info(X, n)
        print('   classes of X modulo 3^(j_X): %s; modulo 5: %s; modulo 7: %s' % ([R.sub(X, cl) for cl in IX.classes], [[b % 5 for b in R.sub(X, cl)] for cl in IX.classes], [[b % 7 for b in R.sub(X, cl)] for cl in IX.classes]))
        # the named pair with 11896 and the tree, for comparison
        for name, X, Y, n in (('the pair with 11896 on Z_135', [0, 0, 111, 111, 87, 87, 28, 28, 109, 109, 83, 83, 29, 29], [0, 0, 90, 90, 45, 45], 135),
                              ('the tree on Z_27', [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 9, 9, 18, 18], 27),
                              ('X (10,2,2) of the run deep-31 on Z_8505', [1460, 1460, 1461, 1461, 2679, 2679, 3903, 3903, 4617, 4617, 5856, 5856, 8020, 8020], [0, 0, 2835, 2835, 5670, 5670], 8505),
                              ('(10,2,2), v_Y < j_6, on Z_2835', [324, 324, 918, 918, 1431, 1431, 327, 327, 1869, 1869, 325, 325, 2270, 2270], [574, 574, 259, 259, 2779, 2779], 2835),
                              ('(6,6,2) on Z_243', [0, 0, 9, 9, 18, 18, 1, 1, 82, 82, 163, 163, 2, 2], [0, 0, 27, 27, 54, 54], 243),
                              ('(8,4,2) tree on Z_243', [0, 0, 0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2], [0, 0, 9, 9, 18, 18], 243),
                              ('(C1): T14\'s multiset, six equal elements', [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], [0] * 6, 945)):
            res = R.analyse(X, Y, n)
            info = plus(X, Y, n)
            print('%s: |PP| = %d, case %s; second look: %s' % (name, res[0], res[1], info))
        summary(t0)
    elif mode == 'author':
        files = sorted(glob.glob('../r1464/t_pairs24-*.out') + glob.glob('../r1464/deep644-*.out') + glob.glob('../r1464/named2*.out') + glob.glob('../r1464/named3.out'))
        pat = re.compile(r'largest \|PP\| met\s+(\d+).*?on Z_(\d+) X = \[(.*?)\] Y = \[(.*?)\]')
        pat2 = re.compile(r'Z_(\d+) X = \[(.*?)\] Y = \[(.*?)\]: \|PP\| = (\d+)')
        seen = {}
        nl = 0
        diff = 0
        for f in files:
            for line in open(f, encoding='utf-8'):
                m = pat.search(line)
                if m:
                    theirs, n, X, Y = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
                else:
                    m = pat2.search(line)
                    if not m:
                        continue
                    n, X, Y, theirs = int(m.group(1)), m.group(2), m.group(3), int(m.group(4))
                nl += 1
                X = [int(x) for x in X.split(',')]
                Y = [int(x) for x in Y.split(',')]
                key = (n, tuple(X), tuple(Y))
                if key not in seen:
                    res = R.analyse(X, Y, n)
                    R.record(res, X, Y, n)
                    plus(X, Y, n)
                    seen[key] = res[0]
                if seen[key] != theirs:
                    diff += 1
                    print('DIFFERS: the author has %d, my count %d, on Z_%d X=%s Y=%s (%s)' % (theirs, seen[key], n, X, Y, f))
        print('lines of the author\'s outputs read: %d in %d files; different pairs recounted: %d; counts that differ: %d' % (nl, len(files), len(seen), diff))
        R.report()
        summary(t0)
    else:
        install()
        import refgen as G
        import refgen2 as G2
        seed = int(sys.argv[2])
        secs = float(sys.argv[3])
        if mode in ('m1022', 'splits', 'c2a', 'c1'):
            G.run(mode, seed, secs)
        else:
            G2.run(mode, seed, secs)
        summary(t0)
