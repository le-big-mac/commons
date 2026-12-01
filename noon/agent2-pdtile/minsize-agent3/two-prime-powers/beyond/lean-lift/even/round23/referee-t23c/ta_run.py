# Copy A of the referee: the statements of the part "outside the setting M" of T23 against exact counts.
# usage: python -B ta_run.py FAMILY SEED COUNT
import sys, time, random, re
import numpy as np
from collections import defaultdict
from ta_lib import Cnt, divisors, factor, tree, live_levels, first_split, heavy_level, build

M23 = 23
OM5 = [None, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 330, 3466, 924, 13006]
L23TAB = {((7, 6, 2, 2, 2, 2, 2), 0): 1280, ((11, 2, 2, 2, 2, 2, 2), 0): 1280, ((7, 4, 4, 2, 2, 2, 2), 0): 1152,
          ((9, 4, 2, 2, 2, 2, 2), 0): 1152, ((2,) * 7, 9): 768, ((4, 2, 2, 2, 2, 2, 2), 7): 768,
          ((7, 2, 2, 2, 2, 2, 2), 4): 768, ((7, 4, 2, 2, 2, 2, 2), 2): 768, ((9, 2, 2, 2, 2, 2, 2), 2): 768}

# the rows of Lemma S23, read from the author's text as data
ROWS = {}
with open('/home/agent3/lean/lift-check/even/round23/t23/result.as-returned.md') as fh:
    for line in fh:
        if line.startswith('(23): 0 + 0, 240278;'):
            for mm in re.finditer(r'\(([\d,]+)\): (\d+) \+ (\d+), (\d+)', line):
                ROWS[tuple(int(x) for x in mm.group(1).split(','))] = (int(mm.group(2)), int(mm.group(3)), int(mm.group(4)))
assert len(ROWS) == 55, len(ROWS)

BIG = defaultdict(int)      # largest values met
BIGWHO = {}
KINDS = defaultdict(int)
ASSERTED = defaultdict(int)
CUR = [None]


def note(key, val, who=None):
    if val > BIG[key] or key not in BIG:
        BIG[key] = val
        BIGWHO[key] = who


def check(cond, name, extra=''):
    ASSERTED[name] += 1
    if not cond:
        print('FAILURE of clause', name, extra, 'multiset', CUR[0], flush=True)
        report()
        sys.exit(1)


def r7rule(sizes):
    sizes = sorted(sizes, reverse=True)
    c = sizes.count(2)
    if c == 0:
        return {(3,) * 7: 4376, (4, 3, 3, 3, 3, 3, 3): 1458, (5, 3, 3, 3, 3, 3, 3): 14590,
                (4, 4, 3, 3, 3, 3, 3): 2916}[tuple(sizes)]
    prod = 1
    for r in sizes:
        if r >= 3:
            prod *= OM5[r + 2] // 2
    return 2 * prod if 3 in sizes else (2 + 2 ** c) * prod


def maxp(d):
    return max(factor(d))


def analyseD(D, n, tag):
    """the twenty-two elements: N'(D) and the parts of Lemma C22"""
    f = factor(n)
    CD = Cnt(D, n)
    es = [e for e in divisors(n) if e % 3]
    bd = {e: CD.bad_at(e) for e in es}
    trees = {p: tree(CD.e, p, a) for p, a in f.items()}
    lv = {p: live_levels(trees[p], p) for p in f}

    def mk(dl):
        mm = np.zeros(CD.size, bool)
        for d in dl:
            mm[bd[d]] = True
        return mm

    def alllive(d):
        return all(k in lv[p] for p, k in factor(d).items())

    F0 = mk([1])
    Np = mk([e for e in es if e > 1]) & ~F0
    out = {'Np': 2 * int(Np.sum())}
    Nq = {q: mk([e for e in es if e > 1 and alllive(e) and maxp(e) == q]) for q in f if q != 3}
    un = np.zeros(CD.size, bool)
    for q in Nq:
        un |= Nq[q] & ~F0
    check(bool((un == Np).all()), "N'(D) = union of N_q(D) minus F_0")
    a5 = f.get(5, 0)
    a7 = f.get(7, 0)
    out['N5D'] = 2 * int(Nq[5].sum()) if 5 in Nq else 0
    out['live5D'] = lv.get(5, [])
    out['pure5notF0'] = 2 * int((mk([5 ** i for i in range(1, a5 + 1)]) & ~F0).sum())
    p7 = {l: 2 * int((mk([7 ** l]) & ~F0).sum()) for l in range(1, a7 + 1)}
    pure7u = mk([7 ** l for l in range(1, a7 + 1)]) & ~F0
    out['pure7_by_level'] = p7
    out['pure7'] = 2 * int(pure7u.sum())
    mixed = mk([7 ** l * 5 ** k for l in range(1, a7 + 1) for k in range(1, a5 + 1)])
    out['mixed75_all'] = 2 * int(mixed.sum())
    if 7 in Nq:
        out['others7'] = 2 * int((Nq[7] & ~F0 & ~pure7u).sum())
        out['N7D_notF0'] = 2 * int((Nq[7] & ~F0).sum())
    else:
        out['others7'] = 0
        out['N7D_notF0'] = 0
    out['N11D_notF0'] = 2 * int((Nq[11] & ~F0).sum()) if 11 in Nq else 0
    for q in (13, 17, 19):
        out['N%dD' % q] = 2 * int(Nq[q].sum()) if q in Nq else 0
    out['mask'] = Np
    out['CD'] = CD
    return out


def analyse(B, n, kind):
    CUR[0] = (kind, n, list(B))
    KINDS[kind] += 1
    f = factor(n)
    C = Cnt(B, n)
    ds = divisors(n)
    bad = {d: C.bad_at(d) for d in ds if d > 1}
    trees = {p: tree(C.e, p, a) for p, a in f.items()}
    lv = {p: live_levels(trees[p], p) for p in f}

    def mk(dl):
        mm = np.zeros(C.size, bool)
        for d in dl:
            mm[bad[d]] = True
        return mm

    def alllive(d):
        return all(k in lv[p] for p, k in factor(d).items())

    allbad = mk(ds[1:])
    nbad = 2 * int(allbad.sum())
    line = {'kind': kind, 'n': n, 'bad': nbad}
    if nbad > 947100:
        print('REFUTATION: more than 947100 bad signings:', nbad, CUR[0], flush=True)
    check(nbad <= 947100, '(0) |Bad| <= 947100')
    note('|Bad|', nbad, CUR[0])

    # ---- (1) Lemma B23
    eN = [d for d in ds if d > 1 and d % 3]
    Nm = mk(eN)
    Nq = {q: mk([d for d in eN if alllive(d) and maxp(d) == q]) for q in f if q != 3}
    un = np.zeros(C.size, bool)
    for q in Nq:
        un |= Nq[q]
    check(bool((un == Nm).all()), '(1) N(B) = union of N_q(B)')
    nN = 2 * int(Nm.sum())
    line['N'] = nN
    check(nN <= 240278, '(1) |N(B)| <= 240278')
    note('|N(B)|', nN, CUR[0])
    cntq = {q: 2 * int(Nq[q].sum()) for q in Nq}
    line['Nq'] = cntq
    h5 = heavy_level(trees[5], 5, M23) if 5 in f else None
    h7 = heavy_level(trees[7], 7, M23) if 7 in f else None
    line['heavy5'] = h5
    line['heavy7'] = h7
    if 5 in f:
        nonempty = [i for i in range(1, f[5] + 1) if len(bad[5 ** i])]
        check(len(nonempty) <= 1, '(B5) at most one level of 5 has pure signings')
        check(cntq[5] <= 184756, '(B5) |N_5| <= 184756')
        if h5 is not None:
            check(cntq[5] == 184756 and 2 * len(bad[5 ** h5]) == 184756 and bool((mk([5 ** h5]) == Nq[5]).all()),
                  '(B5) heavy at 5: N_5 = Pure_i, 184756')
        else:
            check(cntq[5] <= 145860, '(B5) not heavy at 5: |N_5| <= 145860')
            note('|N_5| not heavy', cntq[5], CUR[0])
    if 7 in f:
        check(cntq[7] <= 51032, '(B7) |N_7| <= 51032')
        note('|N_7|', cntq[7], CUR[0])
        if h7 is None:
            check(cntq[7] <= 39018, '(B7) not heavy at 7: |N_7| <= 39018')
            note('|N_7| not heavy', cntq[7], CUR[0])
    if 11 in f:
        check(cntq[11] <= 3466, '(B11) |N_11| <= 3466')
        note('|N_11|', cntq[11])
        if lv[11]:
            a11 = lv[11][0]
            deeper = [d for d in ds if d > 1 and factor(d).get(11, 0) in lv[11][1:]]
            if len(lv[11]) > 1:
                KINDS['(two live levels of 11)'] += 1
                check(all(len(bad[d]) == 0 for d in deeper), '(B11) no signing at a live level of 11 above the first')
    for q, bq in ((13, 932), (17, 70), (19, 20), (23, 2)):
        if q in f:
            check(cntq[q] <= bq, '(B%d) |N_%d| <= %d' % (q, q, bq))
            note('|N_%d|' % q, cntq[q])

    # ---- (2) Lemma L23 and (3) Rule R7'
    if 7 in f:
        a7 = f[7]
        a5 = f.get(5, 0)
        t7 = trees[7]
        if lv[7]:
            l = lv[7][0]
            higher = lv[7][1:]
            Lp = mk([7 ** l2 * 5 ** k for l2 in higher for k in range(a5 + 1)])
            nL = 2 * int(Lp.sum())
            fulls = [g for g in t7[l - 1] if len(g) == 7]
            key = None
            if len(fulls) == 1:
                key = (tuple(sorted((len(c) for c in fulls[0]), reverse=True)), M23 - sum(len(c) for c in fulls[0]))
            line['L23'] = (key, nL, len(higher))
            check(nL <= 1280, "(L23) |L'| <= 1280")
            if higher:
                KINDS['(a further live level of 7)'] += 1
            if nL:
                KINDS["(L' nonempty)"] += 1
                check(len(fulls) == 1, '(L23) one full group at level l')
                check(min(len(c) for c in fulls[0]) >= 2, '(L23) G has no single element')
                cl = defaultdict(int)
                for b in C.e:
                    cl[b % 7 ** l] += 1
                check(sum(1 for v in cl.values() if v >= 7) == 1, '(L23) exactly one class of at least seven')
                check(len(higher) == 1, '(L23) exactly one further live level')
                check(key in L23TAB and nL <= L23TAB[key], "(L23) |L'| <= the number of its structure", str((key, nL)))
                note("|L'| at %s" % (key,), nL, CUR[0])
            elif higher and key is not None:
                note("|L'| at %s" % (key,), nL)
        # Rule R7': every full group at every level of 7 with all sizes at least 2
        for l in range(1, a7 + 1):
            for g in t7[l - 1]:
                if len(g) == 7 and min(len(c) for c in g) >= 2:
                    sizes = tuple(sorted((len(c) for c in g), reverse=True))
                    S = mk([7 ** l * 5 ** k for k in range(a5 + 1)])
                    idx = np.flatnonzero(S)
                    els = [j for c in g for j in c]
                    pat = np.zeros(len(idx), dtype=np.int64)
                    for t, j in enumerate(els):
                        bit = ((idx >> j) & 1) if j < M23 - 1 else np.ones(len(idx), dtype=np.int64)
                        pat |= bit.astype(np.int64) << t
                    full = (1 << len(els)) - 1
                    pats = set(int(x) for x in np.unique(pat))
                    pats |= set(full ^ x for x in pats)
                    rule = r7rule(sizes)
                    line.setdefault('R7', []).append((l, sizes, len(pats), rule))
                    check(len(pats) <= rule, "(R7') patterns <= the rule's number", str((sizes, len(pats), rule)))
                    note("R7' patterns at %s (rule %d)" % (sizes, rule), len(pats), CUR[0])
                    KINDS["(a full group of 7 without a single element)"] += 1

    # ---- the 3-split
    fs = first_split(trees[3]) if 3 in f else None
    split = fs[1] if fs else (23,)
    line['split'] = split
    if split == (21, 1, 1):
        j0, _, cls = fs
        Ccls = [c for c in cls if len(c) == 21][0]
        us = [c[0] for c in cls if len(c) == 1]
        X = mk([3 ** j0])
        check(2 * int(X.sum()) == 705432, '(D23) |X| = 705432')
        Y = mk([3 ** j0 * e for e in eN]) & ~X
        check(bool((allbad == (X | Nm | Y)).all()), '(D23) Bad = X u N u Y')
        nY = 2 * int(Y.sum())
        line['Y'] = nY
        nps = []
        for which, (u1, u2) in enumerate(((us[0], us[1]), (us[1], us[0]))):
            D = [C.e[j] for j in Ccls] + [C.e[u1]]
            oD = analyseD(D, n, which)
            nps.append(oD['Np'])
            check(nY <= oD['Np'], "(D23) |Y| <= |N'(D)|")
            # the map: eps in Y  ->  (eps on C, -eps(u1) at u1) lies in N'(D)
            yi = np.flatnonzero(Y)
            if len(yi):
                def bit(j):
                    return ((yi >> j) & 1) if j < M23 - 1 else np.ones(len(yi), dtype=np.int64)
                check(bool((bit(u1) == bit(u2)).all()), '(D23) on Y the two single elements have one sign')
                flip = bit(u1)        # normalise to sign -1 at u1, so that the image has +1 at u1 (D's last element)
                code = np.zeros(len(yi), dtype=np.int64)
                for t, j in enumerate(Ccls):
                    code |= (bit(j) ^ flip).astype(np.int64) << t
                check(bool(oD['mask'][code].all()) and len(np.unique(code)) == len(code),
                      "(D23) the map sends Y one-to-one into N'(D)")
            note("|N'(D)|", oD['Np'], CUR[0])
            if h5 is None:
                check(nbad <= 906814 + oD['Np'], "(B) |Bad| <= 906814 + |N'(D)|")
                note("|N'(D)|, B not heavy at 5", oD['Np'], CUR[0])
                note('|Bad|, case (B)', nbad, CUR[0])
                note("|Bad| - 906814 - |N'(D)| + 10^6, case (B)", nbad - 906814 - oD['Np'] + 10 ** 6)
                if not lv.get(5):
                    KINDS['(case (B0))'] += 1 if which == 0 else 0
                    check(oD['Np'] <= 1968, "(B0) |N'(D)| <= 1968")
                    check(nbad <= 762922, '(B0) |Bad| <= 762922')
                    note("|N'(D)|, case (B0)", oD['Np'], CUR[0])
                    note('|Bad|, case (B0)', nbad, CUR[0])
                    check(all(v <= 512 for v in oD['pure7_by_level'].values()), '(B0) pure powers of 7: at most 512 a level')
                    note("(B0) pure 7 on D outside F_0, all levels", oD['pure7'])
            else:
                KINDS['(Lemma C22: (21,1,1) and heavy at 5)'] += 1 if which == 0 else 0
                check(oD['N5D'] == 0, '(C22) N_5(D) empty')
                note('(C22) signings of D outside F_0 bad at a power of 5 (not claimed 0)', oD['pure5notF0'])
                check(all(v <= 512 for v in oD['pure7_by_level'].values()), '(C22) pure powers of 7: at most 512 a level')
                check(oD['pure7'] <= 3 * 512, '(C22) pure powers of 7: at most 3*512')
                check(oD['others7'] <= 3432, '(C22) the others of N_7(D) minus F_0: at most 3432')
                check(oD['N11D_notF0'] <= 330, '(C22) |N_11(D) minus F_0| <= 330')
                check(oD['N13D'] <= 92, '(C22) |N_13(D)| <= 92')
                check(oD['N17D'] <= 8, '(C22) |N_17(D)| <= 8')
                check(oD['N19D'] <= 2, '(C22) |N_19(D)| <= 2')
                check(oD['Np'] <= 5400, "(C22) |N'(D)| <= 5400")
                note("(C22) |N'(D)|, B heavy at 5", oD['Np'], CUR[0])
                note('(C22) pure 7 on D outside F_0, one level', max(list(oD['pure7_by_level'].values()) + [0]), CUR[0])
                note('(C22) pure 7 on D outside F_0, all levels', oD['pure7'], CUR[0])
                note('(C22) number of levels of 7 with pure signings of D outside F_0',
                     sum(1 for v in oD['pure7_by_level'].values() if v), CUR[0])
                note('(C22) others of N_7(D) minus F_0', oD['others7'], CUR[0])
                note('(C22) all signings of D bad at some 7^l 5^k, l, k >= 1', oD['mixed75_all'])
                note('(C22) N_11(D) minus F_0', oD['N11D_notF0'])
                note('(C22) N_13(D)', oD['N13D'])
                note('(C22) N_17(D)', oD['N17D'])
                note('(C22) N_19(D)', oD['N19D'])
                if h7 is None:
                    if which == 0:
                        KINDS['(case (C))'] += 1
                    check(nbad <= 939096, '(C) |Bad| <= 939096')
                    note('|Bad|, case (C)', nbad, CUR[0])
                    note("|N'(D)|, case (C)", oD['Np'], CUR[0])
                else:
                    if which == 0:
                        KINDS['(setting M)'] += 1
        line['NpD'] = nps
    else:
        KINDS['(other 3-split)'] += 1
        check(nbad <= 900650, '(6) other 3-split: |Bad| <= 900650')
        note('|Bad|, case (A)', nbad, CUR[0])
        if split in ROWS:
            II, III, tot = ROWS[split]
            check(nbad <= tot, '(S23) |Bad| <= its row')
            check(nbad - nN <= II + III, '(S23) |Bad minus N| <= II + III of its row')
            note('case (A): |Bad| / row, per mille, split %s' % (split,), (1000 * nbad) // tot)
        else:
            check(False, 'the 3-split has a row', str(split))
    print(line, flush=True)
    return line


def report():
    print('--- kinds:', sorted(KINDS.items()))
    print('--- clauses asserted (number of checks):')
    for k in sorted(ASSERTED):
        print('    ', k, ':', ASSERTED[k])
    print('--- largest values met:')
    for k in sorted(BIG):
        print('    ', k, ':', BIG[k], BIGWHO.get(k) if BIGWHO.get(k) and k.startswith(("|N'(D)|", "|Bad|", "(C22) |N'", "(C22) pure 7 on D outside F_0, all", "|N_7| not", "|N_5| not")) else '')
    sys.stdout.flush()


# ------------------------------------------------------------------ the families
def rsplit(total, parts, rng, minsize=1):
    """random composition of total into `parts` sizes of at least minsize"""
    s = [minsize] * parts
    for _ in range(total - minsize * parts):
        s[rng.randrange(parts)] += 1
    return s


def randtree(m, p, a, rng, level=0):
    """a random spec for m elements at prime p with a levels"""
    if a - level <= 0 or m == 1 or rng.random() < 0.15:
        return m
    k = rng.choice([1, 2, 3, p, p, p, min(p, m)])
    k = max(1, min(k, p, m))
    sizes = rsplit(m, k, rng)
    if rng.random() < 0.5:
        # one large class
        sizes = [m - (k - 1)] + [1] * (k - 1)
    out = []
    for s in sizes:
        if a - level - 1 > 0 and s > 1:
            out.append(randtree(s, p, a, rng, level + 1))
        else:
            out.append(s)
    return out if not (len(out) == 1 and isinstance(out[0], int)) else m


def as_list(sp, m):
    return sp if isinstance(sp, list) else [m]


E = list(range(23))


def order_with(rng, last=None, lastpos=None, n=23):
    """a random order of the elements; if last is given, element `last` is put at slot lastpos"""
    o = list(range(n))
    rng.shuffle(o)
    if last is not None:
        o.remove(last)
        o.insert(lastpos, last)
    return o


def fam_a(rng, count):
    """3-split (21,1,1), heavy at 5; the structure at 7 chosen to try Lemma C22 and case (C)"""
    specs7_1 = [[5, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 3, 2, 2], [6, 4, 4, 2, 2, 2, 3], [16, 2, 1, 1, 1, 1, 1],
                [15, 3, 1, 1, 1, 1, 1], [13, 5, 1, 1, 1, 1, 1], [16, 1, 1, 1, 1, 1, 2], [13, 4, 2, 1, 1, 1, 1],
                [14, 4, 1, 1, 1, 1, 1], [17, 1, 1, 1, 1, 1, 1], [7, 6, 2, 2, 2, 2, 2], [11, 2, 2, 2, 2, 2, 2],
                [3, 4, 4, 4, 4, 2, 2], [6, 6, 2, 2, 2, 2, 3], [10, 2, 2, 2, 2, 2, 3], [9, 4, 2, 2, 2, 2, 2]]
    specs7_2 = [[[5, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[1] * 7, 6, 2, 2, 2, 2, 2], [[3, 3, 1, 1, 1, 1, 1], [3, 3, 1, 1, 1, 1, 1], 1],
                [[2, 2, 2, 2, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1], 2], [[4, 4, 2, 2, 2, 2, 2], 5], [[4, 4, 4, 2, 2, 2, 2], 3],
                [[3, 1, 1, 1, 1, 1, 1], 4, 2, 2, 2, 2, 2], [[2, 2, 2, 2, 2, 2, 2], [3, 1, 1, 1, 1, 1, 1]],
                [[4, 2, 2, 2, 2, 2, 2], [1] * 7], [[11, 1, 1, 1, 1, 1, 1], 6], [[13, 1, 1, 1, 1, 1, 1], 4]]
    specs7_3 = [[[2, 2, 2, 2, 2, 2, 2], [[3, 1, 1, 1, 1, 1, 1]]], [[[1] * 7, 2, 2, 2, 2, 2, 2], 4],
                [[[3, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], 2], [[[1] * 7, 4, 2, 2, 2, 2, 2], 2],
                [[[2, 2, 2, 2, 2, 2, 2], [1] * 7, 2]], [[[1] * 7, [1] * 7, 2, 2, 2, 2, 1]]]
    for t in range(count):
        r = rng.random()
        if r < 0.45:
            n, s7 = 3 * 5 * 7, rng.choice(specs7_1)
        elif r < 0.65:
            n, s7 = 3 * 5 * 49, rng.choice(specs7_2)
        elif r < 0.75:
            n, s7 = 3 * 5 * 343, rng.choice(specs7_3)
        elif r < 0.9:
            n, s7 = 3 * 5 * 7 * rng.choice([11, 13]), rng.choice(specs7_1)
        else:
            n, s7 = 9 * 5 * 7, rng.choice(specs7_1)
        specs = {3: ([21, 1, 1], E), 5: ([19, 1, 1, 1, 1], None)}
        if n % 9 == 0:
            specs[3] = (rng.choice([[[21, 1, 1]], [[20, 1], 1, 1], [[10, 6, 5], 1, 1]]), E)
        # the order at 7: often put u_2 = element 22 into the first class (so that D has it one smaller)
        specs[7] = (s7, order_with(rng, 22, rng.choice([0, 0, 0, 22, rng.randrange(23)])) if rng.random() < 0.8 else None)
        if rng.random() < 0.6:
            # S_5 inside one class of 7: put four neighbours of the order at 7 as S_5
            o7 = specs[7][1]
            if o7 is not None:
                st = rng.randrange(0, 20)
                s5 = o7[st:st + 4]
                rest = [x for x in E if x not in s5]
                rng.shuffle(rest)
                specs[5] = ([19, 1, 1, 1, 1], rest + s5)
        if n % 11 == 0:
            specs[11] = (rng.choice([[13] + [1] * 10, [12, 2] + [1] * 9, [3] + [2] * 10, [11, 3] + [1] * 9]), order_with(rng, 22, 0))
        if n % 13 == 0:
            specs[13] = (rng.choice([[11] + [1] * 12, [10, 2] + [1] * 11, [9, 3] + [1] * 11]), order_with(rng, 22, 0))
        analyse(build(n, specs, rng), n, 'a: (21,1,1), heavy at 5')


def fam_b(rng, count):
    """3-split (21,1,1), not heavy at 5"""
    s5_1 = [[7, 4, 4, 4, 4], [5, 6, 4, 4, 4], [9, 4, 4, 4, 2], [7, 6, 4, 4, 2], [17, 3, 1, 1, 1], [15, 5, 1, 1, 1],
            [7, 6, 6, 2, 2], [9, 8, 2, 2, 2], [5, 5, 5, 5, 3], [18, 2, 1, 1, 1], [13, 4, 2, 2, 2], [15, 2, 2, 2, 2]]
    s5_2 = [[[5, 2, 2, 2, 2], [2, 2, 2, 2, 2]], [[7, 4, 4, 4, 4]], [[3, 2, 2, 2, 2], 4, 4, 2, 2], [[4, 4, 2, 2, 2], [3, 2, 2, 2]],
            [[3, 1, 1, 1, 1], 4, 4, 4, 4], [[5, 1, 1, 1, 1], 4, 4, 4, 2], [[13, 1, 1, 1, 1], 6], [[2, 2, 2, 2, 2], [2, 2, 2, 2, 2], 3],
            [[6, 4, 4, 4, 4], 1], [[1, 1, 1, 1, 1], 6, 4, 4, 4], [[3, 3, 3, 1, 1], 4, 4, 2, 2]]
    s7_1 = [[5, 4, 4, 4, 2, 2, 2], [7, 4, 4, 2, 2, 2, 2], [15, 3, 1, 1, 1, 1, 1], [17, 1, 1, 1, 1, 1, 1], [3, 4, 4, 4, 4, 2, 2],
            [11, 2, 2, 2, 2, 2, 2], [9, 4, 2, 2, 2, 2, 2], [13, 5, 1, 1, 1, 1, 1], [7, 6, 2, 2, 2, 2, 2]]
    for t in range(count):
        r = rng.random()
        specs = {3: ([21, 1, 1], E)}
        if r < 0.2:
            n = 15
            specs[5] = (rng.choice(s5_1), order_with(rng, 22, 0))
        elif r < 0.5:
            n = 105
            specs[5] = (rng.choice(s5_1), order_with(rng, 22, 0))
            specs[7] = (rng.choice(s7_1), order_with(rng, 22, 0) if rng.random() < 0.8 else None)
        elif r < 0.6:
            n = 1155
            specs[5] = (rng.choice(s5_1[:4]), order_with(rng, 22, 0))
            specs[7] = (rng.choice(s7_1[:2]), order_with(rng, 22, 0))
            specs[11] = (rng.choice([[3] + [2] * 10, [13] + [1] * 10, [12, 2] + [1] * 9]), order_with(rng, 22, 0))
        elif r < 0.75:
            n = 3 * rng.choice([25, 125])
            sp = rng.choice(s5_2) if rng.random() < 0.6 else as_list(randtree(23, 5, 2, rng), 23)
            specs[5] = (sp, order_with(rng, 22, 0))
        elif r < 0.85:
            n = 3 * 25 * 7
            sp = rng.choice(s5_2)
            specs[5] = (sp, order_with(rng, 22, 0))
            specs[7] = (rng.choice(s7_1), order_with(rng, 22, 0))
        else:
            # case (B0): 5 does not divide n
            n = 3 * rng.choice([7 * 11, 7 * 13, 49 * 11, 7 * 11 * 13, 49, 343])
            fct = factor(n)
            if fct[7] == 1:
                specs[7] = (rng.choice(s7_1), order_with(rng, 22, 0))
            elif fct[7] == 2:
                specs[7] = (rng.choice([[[5, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[2, 2, 2, 2, 2, 2, 2], [1] * 7, 2],
                                        [[3, 3, 1, 1, 1, 1, 1], [3, 3, 1, 1, 1, 1, 1], 1], [[5, 4, 4, 4, 2, 2, 2]]]), order_with(rng, 22, 0))
            else:
                specs[7] = (rng.choice([[[[1] * 7, [1] * 7, 2, 2, 2, 2, 1]], [[2, 2, 2, 2, 2, 2, 2], [[3, 1, 1, 1, 1, 1, 1]]],
                                        [[[2, 2, 2, 2, 2, 2, 2], [1] * 7, 2]]]), order_with(rng, 22, 0))
            if n % 11 == 0:
                specs[11] = (rng.choice([[13] + [1] * 10, [12, 2] + [1] * 9, [3] + [2] * 10]), order_with(rng, 22, 0))
            if n % 13 == 0:
                specs[13] = (rng.choice([[11] + [1] * 12, [10, 2] + [1] * 11]), order_with(rng, 22, 0))
        analyse(build(n, specs, rng), n, 'b: (21,1,1), not heavy at 5')


def fam_c(rng, count):
    """other first splits"""
    splits = [[13, 5, 5], [15, 5, 3], [17, 3, 3], [19, 3, 1], [18, 5], [11, 7, 5], [9, 9, 5], [21, 2], [20, 3], [22, 1],
              [20, 2, 1], [19, 2, 2], [9, 7, 7], [17, 5, 1], [16, 7], [13, 7, 3]]
    for t in range(count):
        n = rng.choice([105, 105, 105, 315, 135, 45, 3 * 5 * 7 * 11, 945, 63, 225])
        fct = factor(n)
        sp = rng.choice(splits)
        if fct[3] >= 2 and rng.random() < 0.7:
            # split the classes again at the next level
            sp = [as_list(randtree(s, 3, fct[3] - 1, rng), s) if s > 1 and rng.random() < 0.7 else s for s in sp]
        specs = {3: (sp, None)}
        if 5 in fct:
            specs[5] = (rng.choice([[19, 1, 1, 1, 1], [19, 1, 1, 1, 1], [17, 3, 1, 1, 1], [15, 5, 1, 1, 1], [7, 4, 4, 4, 4]])
                        if fct[5] == 1 else rng.choice([[[19, 1, 1, 1, 1]], [[15, 1, 1, 1, 1], 4], [19, 1, 1, 1, 1]]), None)
        if 7 in fct:
            specs[7] = (rng.choice([[17, 1, 1, 1, 1, 1, 1], [17, 1, 1, 1, 1, 1, 1], [15, 3, 1, 1, 1, 1, 1], [5, 4, 4, 4, 2, 2, 2]]), None)
        if 11 in fct:
            specs[11] = ([13] + [1] * 10, None)
        analyse(build(n, specs, rng), n, 'c: other first split')


def fam_d(rng, count):
    """two live levels of 7"""
    two = [[[5, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[1] * 7, 6, 2, 2, 2, 2, 2], [[1] * 7, 4, 4, 2, 2, 2, 2],
           [[3, 1, 1, 1, 1, 1, 1], 4, 2, 2, 2, 2, 2], [[3, 3, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[4, 2, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2],
           [[2, 2, 2, 1, 1, 1, 1, ], 3, 2, 2, 2, 2, 2], [[1] * 7, 3, 3, 3, 3, 2, 2], [[1] * 7, 5, 3, 2, 2, 2, 2], [[4, 1, 1, 1, 1, 1, 1], 3, 2, 2, 2, 2, 2],
           [[[1] * 7, 2], 4, 2, 2, 2, 2, 2] if False else [[2, 1, 1, 1, 1, 1, 1], 5, 2, 2, 2, 2, 2], [[1] * 7, [1] * 7, 2, 2, 2, 2, 1],
           [[1] * 7, [1] * 7, 3, 2, 2, 1, 1], [[3, 1, 1, 1, 1, 1, 1], 9, 1, 1, 1, 1, 1], [[1] * 7, 11, 1, 1, 1, 1, 1], [[11, 1, 1, 1, 1, 1, 1], 1, 1, 1, 1, 1, 1],
           [[2, 2, 2, 2, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[1] * 7, 6, 2, 2, 2, 2, 2]]
    three = [[[2, 2, 2, 2, 2, 2, 2], [[3, 1, 1, 1, 1, 1, 1]]], [[2, 2, 2, 2, 2, 2, 2], [[1] * 7, 2]], [[4, 2, 2, 2, 2, 2, 2], [[1] * 7]],
             [[[1] * 7, 2, 2, 2, 2, 2, 2], [4]], [[[1] * 7, 2, 2, 2, 2, 2, 2], [2, 2]], [[[1] * 7, 4, 2, 2, 2, 2, 2], [2]],
             [[[3, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [2]], [[[1] * 7, 2, 2, 2, 2, 2, 2], 4], [[2, 2, 2, 2, 2, 2, 2], [[1] * 7], [2]],
             [[[[1] * 7, 2, 2, 2, 2, 1, 1], 2, 2, 2, 2, 2, 2]] if False else [[2, 2, 2, 2, 2, 2, 2], [[2, 2, 1, 1, 1, 1, 1]]],
             [[3, 2, 2, 2, 2, 2, 2], [[1] * 7, 1]], [[2, 2, 2, 2, 2, 2, 2], [[1] * 7], 2]]
    for t in range(count):
        r = rng.random()
        if r < 0.6:
            s7 = rng.choice(two)
            n = 49 * rng.choice([5, 5, 15, 25, 1, 3])
        else:
            s7 = rng.choice(three)
            n = 343 * rng.choice([5, 5, 15, 1])
        fct = factor(n)
        specs = {7: (s7, None)}
        if 5 in fct:
            if fct[5] == 1:
                specs[5] = (rng.choice([[23], [23], [19, 1, 1, 1, 1], [21, 2], as_list(randtree(23, 5, 1, rng), 23), [7, 4, 4, 4, 4]]), None)
            else:
                specs[5] = (rng.choice([[23], [[19, 1, 1, 1, 1]], as_list(randtree(23, 5, 2, rng), 23)]), None)
        if 3 in fct:
            specs[3] = (rng.choice([[21, 1, 1], [21, 1, 1], [23], [13, 5, 5]]), None)
        analyse(build(n, specs, rng), n, 'd: two live levels of 7')


def fam_e(rng, count):
    """full groups of 7 without a single element, the new shapes among them; random structures at 5"""
    one = [[5, 3, 3, 3, 3, 3, 3], [4, 4, 3, 3, 3, 3, 3], [5, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 3, 2, 2], [6, 5, 4, 2, 2, 2, 2],
           [7, 4, 4, 2, 2, 2, 2], [8, 5, 2, 2, 2, 2, 2], [11, 2, 2, 2, 2, 2, 2], [5, 5, 5, 2, 2, 2, 2], [6, 6, 3, 2, 2, 2, 2],
           [9, 4, 2, 2, 2, 2, 2], [7, 6, 2, 2, 2, 2, 2], [4, 4, 4, 3, 3, 3, 2], [5, 5, 3, 3, 3, 2, 2]]
    two = [[[3, 3, 3, 3, 3, 3, 3], 2], [[4, 3, 3, 3, 3, 3, 3], 1], [[4, 4, 2, 2, 2, 2, 2], 5], [[2, 2, 2, 2, 2, 2, 2], 9],
           [[4, 4, 4, 2, 2, 2, 2], 3], [[3, 3, 3, 3, 3, 3, 3], [2]], [[6, 4, 2, 2, 2, 2, 2], 3], [[5, 3, 3, 3, 3, 2, 2], 2]]
    for t in range(count):
        r = rng.random()
        if r < 0.7:
            s7 = rng.choice(one[:2]) if rng.random() < 0.5 else rng.choice(one)
            n = 7 * rng.choice([5, 5, 5, 25, 15])
        else:
            s7 = rng.choice(two)
            n = 49 * rng.choice([5, 5, 25, 15])
        fct = factor(n)
        specs = {7: (s7, E)}
        # the structure at 5: classes of 5 cut the classes of 7 in a planned way or at random
        if fct[5] == 1:
            ch = rng.random()
            if ch < 0.3:
                sp5 = [23]
            elif ch < 0.6:
                sp5 = as_list(randtree(23, 5, 1, rng), 23)
            else:
                sp5 = rng.choice([[19, 1, 1, 1, 1], [3, 5, 5, 5, 5], [7, 4, 4, 4, 4], [11, 3, 3, 3, 3], [15, 2, 2, 2, 2], [9, 5, 3, 3, 3]])
        else:
            sp5 = as_list(randtree(23, 5, 2, rng), 23)
        specs[5] = (sp5, None)
        if 3 in fct:
            specs[3] = (rng.choice([[21, 1, 1], [23]]), None)
        analyse(build(n, specs, rng), n, 'e: full group of 7 without a single element')


def fam_f(rng, count):
    """random trees; moduli with 9, 25, 49; moduli prime to 3, to 5, to 7"""
    mods = [9 * 5 * 7, 3 * 25 * 7, 3 * 5 * 49, 5 * 7 * 11, 3 * 7 * 11, 3 * 5 * 11, 5 * 7 * 11 * 13, 3 * 5 * 7 * 23, 5 * 7 * 23, 27 * 5,
            9 * 25, 9 * 49, 25 * 49, 3 * 5 * 7 * 121, 3 * 5 * 7 * 11 * 13, 3 * 5 * 7 * 17, 3 * 5 * 7 * 19, 5 * 121, 3 * 121 * 7, 5 * 7 * 13, 3 * 11 * 13 * 17]
    for t in range(count):
        n = rng.choice(mods)
        fct = factor(n)
        specs = {}
        for p, a in fct.items():
            if p == 3:
                sp = [21, 1, 1] if rng.random() < 0.6 else as_list(randtree(23, 3, a, rng), 23)
                if a >= 2 and rng.random() < 0.5:
                    sp = [[21, 1, 1]] if rng.random() < 0.5 else [as_list(randtree(21, 3, a - 1, rng), 21), 1, 1]
            elif p == 23:
                sp = [1] * 23 if rng.random() < 0.8 else as_list(randtree(23, 23, a, rng), 23)
            elif p == 11 and a == 2:
                sp = rng.choice([[[3] + [1] * 10] + [1] * 10, [[2] + [1] * 10, 2] + [1] * 9, [[1] * 11, 3] + [1] * 9, [[13] + [1] * 10]])
            elif p >= 11:
                k = 24 - p
                sp = rng.choice([[k] + [1] * (p - 1), [k - 2, 3] + [1] * (p - 2) if k >= 3 else [k] + [1] * (p - 1), as_list(randtree(23, p, a, rng), 23)])
            else:
                heavy = [24 - p] + [1] * (p - 1)
                ch = rng.random()
                if ch < 0.4:
                    sp = heavy if a == 1 else rng.choice([heavy, [heavy]])
                elif ch < 0.6:
                    sp = [22 - p, 3] + [1] * (p - 2)
                else:
                    sp = as_list(randtree(23, p, a, rng), 23)
            specs[p] = (sp, None)
        analyse(build(n, specs, rng), n, 'f: random trees')


def fam_g(rng, count):
    """Rule R7' under stress: a full group of 7 without a single element at level 1, the residues modulo 5
    (or 25) chosen class by class, mostly equal, so that the pairs of subclasses have signings bad at powers of 5"""
    from ta_lib import crt
    shapes = [[5, 3, 3, 3, 3, 3, 3], [4, 4, 3, 3, 3, 3, 3], [5, 3, 3, 3, 3, 3, 3], [4, 4, 3, 3, 3, 3, 3], [11, 2, 2, 2, 2, 2, 2],
              [5, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 3, 2, 2], [6, 5, 4, 2, 2, 2, 2], [7, 4, 4, 2, 2, 2, 2], [8, 5, 2, 2, 2, 2, 2],
              [9, 4, 2, 2, 2, 2, 2], [7, 6, 2, 2, 2, 2, 2], [6, 6, 3, 2, 2, 2, 2], [5, 5, 5, 2, 2, 2, 2], [10, 3, 2, 2, 2, 2, 2],
              [5, 5, 3, 3, 3, 2, 2], [6, 4, 4, 3, 2, 2, 2], [9, 3, 3, 2, 2, 2, 2], [7, 5, 3, 2, 2, 2, 2], [4, 4, 4, 3, 3, 3, 2]]
    sh = rng.choice(shapes)
    a5 = 1 if rng.random() < 0.85 else 2
    n = 7 * 5 ** a5
    r7 = []
    digs = rng.sample(range(7), 7)
    for sz, dg in zip(sh, digs):
        r7 += [dg] * sz
    mode = rng.choice([0, 1, 2, 3, 4, 4, 4, 5, 5, 5, 5])
    r5 = []
    others5 = None
    q = rng.choice([0.5, 0.7, 0.85])
    pair = (rng.randrange(5), rng.randrange(5))
    big = rng.randrange(5)
    for sz in sh:
        if mode == 0:
            r5 += [big if rng.random() < q else rng.randrange(5) for _ in range(sz)]
        elif mode == 5:
            # one common residue `big`; a class is all `big`, or has the other residues once each and the rest `big`
            others5 = [x for x in range(5) if x != big]
            ty = rng.random()
            if ty < 0.6:
                r5 += [big] * sz
            elif sz >= 4 and ty < 0.9:
                r5 += others5 + [big] * (sz - 4)
            elif sz >= 5:
                r5 += others5 + [others5[0]] + [big] * (sz - 5)
            else:
                r5 += rng.sample(others5, min(sz, 4)) + [big] * max(0, sz - 4)
        elif mode == 1:
            if sz == 2:
                r5 += list(pair) if rng.random() < 0.9 else [rng.randrange(5), rng.randrange(5)]
            else:
                # the other residues once each, the rest in one class
                others = [x for x in range(5) if x not in pair]
                k = rng.choice([0, len(others), len(others), rng.randrange(0, 4)])
                k = min(k, sz - 1)
                cl = rng.sample(range(5), k) if rng.random() < 0.3 else (others + list(pair))[:k]
                r5 += cl + [rng.choice(others) if rng.random() < 0.7 else rng.randrange(5)] * (sz - k)
        elif mode == 4:
            # a type for each class: one residue (often a common one); all different; a random composition
            ty = rng.random()
            if ty < 0.6:
                r5 += [big if rng.random() < 0.5 else rng.randrange(5)] * sz
            elif ty < 0.85 and sz <= 5:
                pool5 = [x for x in range(5) if x != big] + [big]
                r5 += pool5[:sz] if rng.random() < 0.7 else rng.sample(range(5), sz)
            else:
                k = rng.randrange(1, min(sz, 5) + 1)
                parts = [1] * k
                for _ in range(sz - k):
                    parts[rng.randrange(k)] += 1
                rs = rng.sample(range(5), k)
                for pz, rr in zip(parts, rs):
                    r5 += [rr] * pz
        elif mode == 2:
            base = rng.randrange(5)
            k = rng.choice([0, 0, 1, 2, 4])
            k = min(k, sz - 1)
            r5 += [rng.randrange(5) for _ in range(k)] + [base] * (sz - k)
        else:
            base = big
            k = min(rng.choice([0, 1, 1, 2, 3, 4]), sz)
            r5 += rng.sample([x for x in range(5) if x != base], k) + [base] * (sz - k)
    if a5 == 2:
        r5 = [x + 5 * (rng.randrange(5) if rng.random() < 0.3 else 0) for x in r5]
    B = [crt([r7[j], r5[j]], [7, 5 ** a5]) for j in range(23)]
    analyse(B, n, "g: Rule R7' under stress")


if __name__ == '__main__':
    fam, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed * 1000 + ord(fam))
    t0 = time.time()
    limit = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
    done = 0
    for _ in range(count):
        if time.time() - t0 > limit:
            break
        {'a': fam_a, 'b': fam_b, 'c': fam_c, 'd': fam_d, 'e': fam_e, 'f': fam_f, 'g': fam_g}[fam](rng, 1)
        done += 1
    print('DONE family %s seed %d: %d multisets, no failure; seconds %.0f' % (fam, seed, done, time.time() - t0))
    report()
