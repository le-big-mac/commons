"""R18b: built multisets of twenty-two elements with first split (18,2,2); every piece counted exactly (lib22.py);
the clauses of the text ASSERTED (a failure prints a line FAIL), hypotheses tested apart (HYPFAIL), a multiset with
more than 131498 bad signings outside sum 0 prints RECORD.
usage: test22.py MODE SEED SECONDS      MODE in a b c d mix heavy free m25 e11
"""
import sys, time, random, re
from collections import Counter
import numpy as np
import lib22
from lib22 import exactn

MODE, SEED, SECS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(SEED)
T0 = time.time()

# ---------- T18's table (Theorem A18), read from the text ----------
T18 = '/home/agent3/lean/lift-check/even/round19/t18/result.final.md'
ROWS18 = {}
for line in open(T18, encoding='utf-8'):
    mm = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|\s*$', line)
    if mm:
        key = tuple(int(x) for x in mm.group(1).split(','))
        cells = mm.group(2).split('|')
        if len(cells) != 6:
            continue
        def last_int(c):
            return int(re.findall(r'\d+', c.split(';')[-1])[0])
        ROWS18[key] = tuple(last_int(c) for c in cells[:3])
assert len(ROWS18) == 37, len(ROWS18)
assert ROWS18[(6, 6, 6)] == (7184, 96, 1248) and ROWS18[(14, 2, 2)] == (6006, 272, 2456)
assert ROWS18[(10, 4, 4)] == (6960, 204, 1440) and ROWS18[(8, 6, 4)] == (7056, 178, 1344)
SPECIAL = {(6, 6, 6): (7184 + 1248, 96), (8, 6, 4): (7056 + 1344, 178), (10, 4, 4): (6960 + 1440, 204), (14, 2, 2): (6006 + 4 * 596, 136)}
NU_CAP = {(6, 6, 6): 0, (8, 6, 4): 0, (10, 4, 4): 2, (14, 2, 2): 8}


def zbound(split):
    """Lemma W22: the bound for |Z(C)| outside the four special rows"""
    if len(split) <= 1:
        return 0
    e, s2, s3 = ROWS18[split]
    return s3 if len(split) == 2 else e + s2 + s3


for k in ROWS18:
    if k not in SPECIAL:
        assert zbound(k) <= 8432, (k, zbound(k))

# ---------- the generator ----------
REC_PAIRS = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]   # the record, Z_93555


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n, n


def gen_tree(slots, level, dig):
    if level > 4 or len(slots) <= 1:
        return
    if rng.random() < 0.3:
        gen_tree(slots, level + 1, dig)
        return
    k = len(slots)
    sl = slots[:]
    rng.shuffle(sl)
    if k == 2:
        parts = [[sl[0]], [sl[1]]]
    else:
        nparts = rng.choice([2, 3, 3])
        cuts = sorted(rng.sample(range(1, k), nparts - 1))
        parts = [sl[a:b] for a, b in zip([0] + cuts, cuts + [k])]
    digs = rng.sample([0, 1, 2], len(parts))
    for p, dg in zip(parts, digs):
        for s in p:
            dig[s][level] = dg
        gen_tree(p, level + 1, dig)


TYPES = [(3, 3, 3), (3, 3, 3), (3, 3, 3), (7, 1, 1), (7, 1, 1), (5, 2, 2), (5, 2, 2), (4, 3, 2), (4, 3, 2), (6, 2, 1), (5, 3, 1), (4, 4, 1), (8, 1), (7, 2), (6, 3), (5, 4)]


def tree_C(kind):
    """digits d1..d4 for the nine pair slots of C (the residue modulo 243 is 3*(d1 + 3 d2 + 9 d3 + 27 d4))"""
    dig = [[0, 0, 0, 0, 0] for _ in range(9)]
    slots = list(range(9))
    rng.shuffle(slots)
    if kind == 'rec':
        for g in range(3):
            for t in range(3):
                s = slots[3 * g + t]
                dig[s][1] = g
                dig[s][2 + g] = t
        return dig, 'rec'
    typ = rng.choice(TYPES)
    pos = 0
    digs = rng.sample([0, 1, 2], len(typ))
    for sz, dg in zip(typ, digs):
        grp = slots[pos:pos + sz]
        pos += sz
        for s in grp:
            dig[s][1] = dg
        if kind == 'best' and sz == 3:
            lev = rng.choice([2, 3, 4])
            for t, s in enumerate(grp):
                dig[s][lev] = t
        else:
            gen_tree(grp, 2, dig)
    return dig, 'T' + ''.join(str(x) for x in typ)


def place(sizes_in_pairs, fixed):
    """assign class labels (0..k-1) to the 11 pair slots (0..8 C, 9 P, 10 P'); fixed: {slot: class}; returns list"""
    need = list(sizes_in_pairs)
    lab = [None] * 11
    for s, c in fixed.items():
        lab[s] = c
        need[c] -= 1
    assert min(need) >= 0
    rest = [c for c, k in enumerate(need) for _ in range(k)]
    rng.shuffle(rest)
    it = iter(rest)
    for s in range(11):
        if lab[s] is None:
            lab[s] = next(it)
    return lab


HEAVY = [(3, 3, 2, 2, 1), (4, 2, 2, 2, 1), (3, 3, 3, 1, 1), (4, 3, 2, 1, 1), (5, 2, 2, 1, 1), (6, 2, 1, 1, 1), (5, 3, 1, 1, 1), (4, 4, 1, 1, 1), (7, 1, 1, 1, 1)]
SEVEN = [(2, 2, 2, 2, 1, 1, 1), (2, 2, 2, 2, 1, 1, 1), (3, 2, 2, 1, 1, 1, 1), (3, 3, 1, 1, 1, 1, 1), (4, 2, 1, 1, 1, 1, 1), (5, 1, 1, 1, 1, 1, 1)]


def make(mode):
    """returns (B, n, tag): B has C first (18), then P, then P'"""
    use11 = (mode == 'e11') or (mode in 'ab' and rng.random() < 0.25)
    m25 = (mode == 'm25')
    sub = mode
    if mode in ('mix', 'm25', 'e11'):
        sub = rng.choice(['a', 'a', 'b', 'b', 'c', 'd'])
    # ---- modulo 5: residues of the 22 elements
    r5 = [None] * 22            # element level; slot s has the elements 2s, 2s+1
    perm5 = rng.sample(range(5), 5)
    brokenC = None
    if sub == 'a':
        lab = place((3, 2, 2, 2, 2), {9: 1, 10: 1})
    elif sub == 'b':
        lab = place((3, 2, 2, 2, 2), {9: 0, 10: 0})
    elif sub == 'c':
        lab = place((3, 2, 2, 2, 2), rng.choice([{9: 0, 10: 1}, {9: 1, 10: 2}, {9: 1, 10: 0}]))
    elif sub == 'd':
        s_, t_ = rng.choice([(0, 1), (1, 2), (1, 0)])
        sizes = [3, 2, 2, 2, 2]
        sizes[s_] -= 1
        sizes[t_] -= 1
        if rng.random() < 0.5:
            # P' and one pair of C broken over the two classes
            brokenC = rng.randrange(9)
            need = list(sizes)
            lab = [None] * 11
            rest = [c for c, k in enumerate(need) for _ in range(k)]
            rng.shuffle(rest)
            it = iter(rest)
            for s in range(11):
                if s not in (brokenC, 10):
                    lab[s] = next(it)
            lab[brokenC] = (s_, t_)
            lab[10] = (s_, t_)
        else:
            need = list(sizes)
            lab = [None] * 11
            rest = [c for c, k in enumerate(need) for _ in range(k)]
            rng.shuffle(rest)
            it = iter(rest)
            for s in range(9):
                lab[s] = next(it)
            lab[9] = (s_, t_)
            lab[10] = (s_, t_)
    elif sub == 'heavy':
        lab = place(rng.choice(HEAVY), {})
    elif sub == 'free':
        lab = [rng.randrange(5) for _ in range(11)]
    else:
        raise SystemExit('mode?')
    for s in range(11):
        if isinstance(lab[s], tuple):
            r5[2 * s], r5[2 * s + 1] = perm5[lab[s][0]], perm5[lab[s][1]]
        else:
            r5[2 * s] = r5[2 * s + 1] = perm5[lab[s]]
    mod5 = 5
    if m25:
        mod5 = 25
        six = perm5[0]
        pat = rng.choice(['one5', 'two5', 'rand', 'pairs', 'same'])
        el = [k for k in range(22) if r5[k] == six]
        rng.shuffle(el)
        hi = {}
        if pat == 'one5':
            for t, k in enumerate(el):
                hi[k] = t % 5
        elif pat == 'two5':
            for t, k in enumerate(el):
                hi[k] = min(t, 4) if t < 5 else rng.randrange(5)
        elif pat == 'rand':
            for k in el:
                hi[k] = rng.randrange(5)
        elif pat == 'pairs':
            for k in el:
                hi[k] = (k // 2) % 5
        else:
            for k in el:
                hi[k] = 0
        for k in range(22):
            r5[k] = r5[k] + 5 * hi.get(k, rng.randrange(5) if rng.random() < 0.3 else 0)
    # ---- modulo 7
    r7 = [None] * 22
    perm7 = rng.sample(range(7), 7)
    u = rng.random()
    if u < 0.45:
        lab7 = place((2, 2, 2, 2, 1, 1, 1), {9: 0, 10: 0})        # the record's: P u P' a class of four of 7
        t7 = 'rec7'
    elif u < 0.8:
        lab7 = place(rng.choice(SEVEN), {})
        t7 = 'lst7'
    else:
        lab7 = [rng.randrange(7) for _ in range(11)]
        t7 = 'rnd7'
    for s in range(11):
        r7[2 * s] = r7[2 * s + 1] = perm7[lab7[s]]
    if sub == 'd' and rng.random() < 0.5:
        # the split elements differ modulo 7 as well
        for s in range(11):
            if isinstance(lab[s], tuple):
                r7[2 * s + 1] = perm7[rng.randrange(7)]
    # ---- modulo 11
    r11 = None
    if use11:
        p11 = rng.sample(range(11), 11)
        r11 = [p11[k // 2] for k in range(22)]
    # ---- modulo 243
    kind = rng.choice(['rec', 'rec', 'best', 'tree', 'tree'])
    dig, ttag = tree_C(kind)
    r3 = []
    for s in range(9):
        v = 3 * (dig[s][1] + 3 * dig[s][2] + 9 * dig[s][3] + 27 * dig[s][4])
        r3 += [v, v]
    for cls3 in (1, 2):
        v = cls3 + 3 * rng.randrange(81)
        w = v if rng.random() < 0.85 else cls3 + 3 * rng.randrange(81)
        r3 += [v, w]
    if rng.random() < 0.12:
        k = rng.randrange(18)
        r3[k] = (r3[k] + 81 * rng.choice([1, 2])) % 243
        ttag += 'x'
    mods = [243, mod5, 7] + ([11] if use11 else [])
    B = []
    for k in range(22):
        res = [r3[k], r5[k], r7[k]] + ([r11[k]] if use11 else [])
        x, n = crt(res, mods)
        B.append(x)
    return B, n, '%s/%s/%s/%s%s' % (mode, sub, ttag, t7, '/11' if use11 else '')


# ---------- the clauses ----------
STAT = Counter()
MAXV = {}
FAILS = 0


def mx(key, v):
    if key not in MAXV or v > MAXV[key]:
        MAXV[key] = v


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def hyp(cond, name, info):
    STAT['hyp ' + name] += 1
    if not cond:
        print('HYPFAIL %s %s' % (name, info), flush=True)


def sizes_of(cls):
    return tuple(sorted((len(v) for v in cls.values()), reverse=True))


def one_full_group(B, n, p):
    i, cls = lib22.struct(B, n, p)
    if i is None or len(cls) != p:
        return None, None, None
    return i, cls, sizes_of(cls)


def sub_struct(U, p, i):
    """sizes of the classes modulo p^i of the multiset U (dict residue -> count)"""
    return Counter(u % p ** i for u in U)


def fact_K20(A, n, dat, info):
    """Fact K20 on a multiset A of twenty elements: every signing of E(A): its minimal divisors prime to 15 number one,
    and the sum belongs to the kind of that divisor"""
    idx = np.flatnonzero(dat['E'])
    if len(idx) == 0:
        return
    cnt, mins = lib22.minimal_counts(dat, idx, only15=True)
    check(bool(np.all(cnt == 1)), 'K20 chain', info)
    sm = lib22.ssum(idx, range(len(A)))
    for d, mn in mins.items():
        if not mn.any():
            continue
        q = max(exactn.factor(d))
        allowed = {7: (14,), 11: (4, 18), 13: (6, 20)}.get(q, ())
        check(bool(np.all(np.isin(np.abs(sm[mn]), allowed))), 'K20 sums', (info, d))
        check(lib22.top_live(A, n, d), 'K20 minimal divisor has its top levels live', (info, d))
        if q == 7:
            check(d == 7 ** lib22.vp(d, 7), 'K20 kind 7 is a power of 7', (info, d))
        else:
            check(lib22.vp(d, 7) >= 1 and d == q ** lib22.vp(d, q) * 7 ** lib22.vp(d, 7), 'K20 form q^c 7^m', (info, d))


def exc_count(dat):
    idx = np.flatnonzero(dat['Np'])
    if len(idx) == 0:
        return 0, idx, np.zeros(0, dtype=bool)
    cnt, mins = lib22.minimal_counts(dat, idx, only15=False)
    return int((cnt >= 2).sum()), idx, cnt >= 2


def analyse(B, n, tag):
    info = (tag, n, B)
    pc = lib22.pieces(B, n)
    C, P, P2 = B[:18], B[18:20], B[20:22]
    A, A2 = C + P, C + P2
    # ---- Proposition 1
    check(pc['T'] == 87516, 'P1 |T| = 87516', info)
    check(pc['cover'], 'P1 cover', info)
    check(pc['tau_ok'], 'P1 sigma(P) = sigma(P\') on S\'', info)
    datA = lib22.nprime_data(A, n)
    datA2 = lib22.nprime_data(A2, n)
    S = pc['_S']
    NA = datA['N']
    check(bool(np.all(datA['Np'][pc['_eta']])), 'P1 eta maps S into N\'(A)', info)
    check(bool(np.all(datA2['Np'][pc['_eta2']])), 'P1 eta\' maps S into N\'(A\')', info)
    # two-to-one, one-to-one where tau != 0
    for nm, et in (('eta', pc['_eta']), ('eta\'', pc['_eta2'])):
        if len(et):
            u_, c_ = np.unique(et, return_counts=True)
            check(int(c_.max()) <= 2, 'P1 %s at most two-to-one' % nm, info)
            tn = pc['_sP_S'] != 0
            check(len(np.unique(et[tn])) == int(tn.sum()), 'P1 %s one-to-one where tau != 0' % nm, info)
    # ---- Lemma I22, Fact K20
    excA, idxA, isexcA = exc_count(datA)
    excA2, idxA2, isexcA2 = exc_count(datA2)
    check(pc['S'] <= int(datA['Np'].sum()) + excA, 'I22 |S| <= |N\'(A)| + |Exc(A)|', info)
    check(pc['S'] <= int(datA2['Np'].sum()) + excA2, 'I22 |S| <= |N\'(A\')| + |Exc(A\')|', info)
    # an eta with two preimages in S lies in Exc(A)
    for et, idx_, isexc in ((pc['_eta'], idxA, isexcA), (pc['_eta2'], idxA2, isexcA2)):
        if len(et):
            u_, c_ = np.unique(et, return_counts=True)
            two = u_[c_ == 2]
            if len(two):
                STAT['[number] multisets with an eta of two preimages'] += 1
                check(bool(np.all(np.isin(two, idx_[isexc]))), 'I22 an eta with two preimages lies in Exc', info)
    fact_K20(A, n, datA, info)
    fact_K20(A2, n, datA2, info)
    mx('E(A) or E(A\') (R16b Lemma E20: at most 128)', max(int(datA['E'].sum()), int(datA2['E'].sum())))
    check(int(datA['E'].sum()) <= 128 and int(datA2['E'].sum()) <= 128, 'E20 |E(A)| <= 128', info)
    mx('N\'(A) or N\'(A\') (T20: at most 2178)', max(int(datA['Np'].sum()), int(datA2['Np'].sum())))
    mx('Exc(A) or Exc(A\')', max(excA, excA2))
    if excA or excA2:
        STAT['[number] multisets with Exc(A) or Exc(A\') not empty'] += 1
    # ---- the class of eighteen: Z(C), Y(C)
    Z, byj, setsC, F0C, badC = lib22.z_of(C, n)
    j1, partsC = lib22.split3(C, n)
    splitC = tuple(len(p) for p in partsC)
    zc = int(Z.sum())
    check(bool(np.all(Z[pc['_wc']])), 'W22 (star): the restrictions of W lie in Z(C)', info)
    check(pc['W'] <= 4 * pc['XW'], 'W22 |W| <= 4 X_W', info)
    yc = 0
    Y = np.zeros(1 << 18, dtype=bool)
    if len(splitC) == 3 and j1 in byj:
        ar = np.flatnonzero(byj[j1])
        s0 = lib22.ssum(ar, partsC[0]); s1 = lib22.ssum(ar, partsC[1]); s2 = lib22.ssum(ar, partsC[2])
        uneq = ~((s0 == s1) & (s1 == s2))
        Y[ar[uneq]] = True
        yc = int(Y.sum())
    nu = None
    if splitC in SPECIAL:
        base, cap = SPECIAL[splitC]
        check(zc - yc <= base, 'W22 |Z(C) minus Y(C)| <= base of the row %s' % (splitC,), (info, zc, yc))
        check(yc <= cap, 'W22 |Y(C)| <= cap of the row %s' % (splitC,), (info, yc))
        mx('Z(C) - Y(C) in the row %s (base %d)' % (splitC, base), zc - yc)
        mx('Y(C) in the row %s (cap %d)' % (splitC, cap), yc)
        mx('x_C = Z(C) - 8432 in the row %s' % (splitC,), zc - 8432)
        # condition (nu): for each union of two classes of C, N' = E
        nu = True
        for a_ in range(3):
            for b_ in range(a_ + 1, 3):
                U = [C[k] for k in partsC[a_] + partsC[b_]]
                dU = lib22.nprime_data(U, n)
                if not np.array_equal(dU['Np'], dU['E']):
                    nu = False
        if nu:
            STAT['[number] multisets with (nu) for C in the row %s' % (splitC,)] += 1
            check(yc <= NU_CAP[splitC], 'H22 (a\') under (nu): |Y(C)| <= %d in the row %s' % (NU_CAP[splitC], splitC), (info, yc))
            check(zc <= 8432, 'H22 (a\') under (nu): |Z(C)| <= 8432', (info, zc))
    else:
        zb = zbound(splitC) if splitC in ROWS18 else None
        if zb is not None:
            check(zc <= zb, 'W22 |Z(C)| <= the number of T18\'s table in the row %s' % (splitC,), (info, zc, zb))
            mx('Z(C) in the other rows minus the bound of the row', zc - zb)
    mx('X_W', pc['XW'])
    mx('Z(C)', zc)
    check(pc['XW'] <= zc, 'W22 X_W <= |Z(C)|', info)
    check(zc <= 8432 + 172, 'W22 |Z(C)| <= 8604', (info, zc))
    xc = max(0, pc['XW'] - 8432)
    # ---- the structure of 5
    i5, cls5, s5 = one_full_group(B, n, 5)
    case = 'other'
    NpB = pc['_Np']
    if s5 is not None and all(x % 2 == 0 for x in s5):
        pure = pc['_P5'].get(i5, np.zeros(1 << 22, dtype=bool)) & ~pc['_F0']
        mx('N\'(B) under the list %s' % (s5,), pc['NP'])
        mx('S + 4 x_C + N\'(B) under the list %s (needed: at most 10254)' % (s5,), pc['S'] + 4 * xc + pc['NP'])
        mx('S under the list %s' % (s5,), pc['S'])
    if s5 == (6, 4, 4, 4, 4):
        q5 = 5 ** i5
        c1 = [r for r, v in cls5.items() if len(v) == 6][0]
        check(np.array_equal(NpB, pure | pc['_E']), 'F22 (F.3) N\'(B) = Pure u E(B)', info)
        check(int(pure.sum()) == 7692, 'F22 (F.3) |Pure minus F_0| = 7692', info)
        check(pc['E'] <= 514, 'N22 |E(B)| <= 514', info)
        rp = [p % q5 for p in P]
        rp2 = [p % q5 for p in P2]
        if rp[0] == rp[1] and rp2[0] == rp2[1]:
            if rp[0] == rp2[0]:
                case = 'b' if rp[0] == c1 else 'a'
            else:
                case = 'c'
        else:
            case = 'd'
        # Lemma F22 on A and A'
        for U, dU, nm in ((A, datA, 'A'), (A2, datA2, 'A\'')):
            cu = sub_struct(U, 5, i5)
            szs = sorted(cu.values(), reverse=True)
            pu = dU['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~dU['F0']
            if len(cu) == 5 and all(x % 2 == 0 for x in szs):
                check(np.array_equal(dU['Np'], pu | dU['E']), 'F22 (F.3) N\'(%s) = Pure u E' % nm, info)
                if szs == [6, 4, 4, 4, 2]:
                    check(int(pu.sum()) == 1920, 'F22 (F.3) 1920 for (6,4,4,4,2)', info)
                    check(not (pu & dU['E']).any(), 'S22 Pure and E disjoint for (6,4,4,4,2)', info)
                if szs == [4, 4, 4, 4, 4]:
                    check(int(pu.sum()) == 2050, 'F22 (F.3) 2050 for (4,4,4,4,4)', info)
                    mx('E(A) meets Pure(A) under (4,4,4,4,4) [number of signings]', int((pu & dU['E']).sum()))
            elif len(cu) < 5:
                check(np.array_equal(dU['Np'], dU['E']), 'F22 (F.1\') N\'(%s) = E when a class is missed' % nm, info)
            else:
                rest = int((dU['Np'] & ~dU['E']).sum())
                cap = 12 if szs == [6, 4, 4, 3, 3] else (10 if szs == [5, 4, 4, 4, 3] else None)
                if cap is not None:
                    check(rest <= cap, 'F22 (F.4) |N\'(%s) minus E| <= %d for %s' % (nm, cap, szs), (info, rest))
                    mx('N\'(A) - E(A) for classes %s (F.4: at most %d)' % (szs, cap), rest)
        # Lemma S22
        puA = datA['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA['F0']
        puA2 = datA2['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA2['F0']
        inP = puA[pc['_eta']] if len(S) else np.zeros(0, dtype=bool)
        inP2 = puA2[pc['_eta2']] if len(S) else np.zeros(0, dtype=bool)
        s_1 = int(inP.sum())
        s_2 = pc['S'] - s_1
        Cmiss = len(sub_struct(C, 5, i5)) < 5
        if case == 'a':
            check(Cmiss, 'case a: C misses a class', info)
            check(pc['S'] <= 2048, 'S22 (a) |S| <= 2048', (info, pc['S']))
            check(s_1 <= 1920, 'S22 (a) at most 1920 with eta in Pure', info)
            check(s_2 <= 128, 'S22 (a) at most 128 others', info)
            check(pc['etaS'] == pc['S'] and pc['eta2S'] == pc['S'], 'S22 (a) eta, eta\' injective on S', info)
            check(pc['S'] <= int(datA['Np'].sum()), 'S22 (a) |S| <= |N\'(A)|', info)
            # the pattern Q5
            if s_1:
                Sq = S[inP]
                ok = np.ones(len(Sq), dtype=bool)
                sgn = lib22.ssum(Sq, [18, 19, 20, 21])
                ok &= np.abs(sgn) == 4
                for r, v in cls5.items():
                    vc = [k for k in v if k < 18]
                    if vc:
                        ok &= lib22.ssum(Sq, vc) == -sgn // 2
                check(bool(ok.all()), 'S22 (a) the pattern Q5', info)
            check(xc == 0, 'H22 (a) X_W <= 8432 when C misses a class', (info, pc['XW']))
            check(zc <= 8432, 'H22 (a) |Z(C)| <= 8432 when C misses a class', (info, zc))
            if nu is not None:
                check(nu, 'H22 (a): (nu) holds when C misses a class', info)
            mx('a: S (at most 2048)', pc['S']); mx('a: S with eta in Pure (at most 1920)', s_1); mx('a: S others (at most 128)', s_2)
            mx('a: X_W (at most 8432)', pc['XW'])
        elif case == 'b':
            check(not Cmiss, 'case b: C meets all five', info)
            check(s_1 <= 1026, 'S22 (b) at most 1026 with eta in Pure', (info, s_1))
            eo = int((datA['E'] & ~puA).sum())
            check(s_2 <= eo, 'S22 (b) the others at most |E(A) minus Pure(A)|', (info, s_2, eo))
            check(pc['S'] <= 1154, 'S22 (b) |S| <= 1154', (info, pc['S']))
            if s_2:
                e2 = pc['_eta'][~inP]
                check(len(np.unique(e2)) == len(e2), 'S22 (b) eta injective on the others', info)
            mx('b: S (at most 1154)', pc['S']); mx('b: S with eta in Pure (at most 1026)', s_1); mx('b: S others (at most 128)', s_2)
            mx('b: X_W - 8432 (at most 172)', pc['XW'] - 8432); mx('b: S + 4 x_C (at most 1842)', pc['S'] + 4 * xc)
        elif case == 'c':
            check(not bool((inP & inP2).any()), 'S22 (c) no signing of S has eta in Pure(A) and eta\' in Pure(A\')', info)
            eo = int((datA['E'] & ~puA).sum()) + int((datA2['E'] & ~puA2).sum())
            check(pc['S'] <= eo, 'S22 (c) |S| <= |E(A) minus Pure| + |E(A\') minus Pure|', (info, pc['S'], eo))
            check(pc['S'] <= 256, 'S22 (c) |S| <= 256', (info, pc['S']))
            mx('c: S (at most 256)', pc['S']); mx('c: X_W - 8432 (at most 172)', pc['XW'] - 8432); mx('c: S + 4 x_C (at most 944)', pc['S'] + 4 * xc)
        else:
            check(pc['S'] <= 280, 'S22 (d) |S| <= 280', (info, pc['S']))
            mx('d: S (at most 280)', pc['S']); mx('d: X_W - 8432 (at most 172)', pc['XW'] - 8432); mx('d: S + 4 x_C (at most 968)', pc['S'] + 4 * xc)
        check(pc['S'] + 4 * xc <= 2048, 'H22 (c) |S| + 4 x_C <= 2048 under (6,4,4,4,4)', (info, pc['S'], xc))
        check(pc['BAD'] <= 123292 + 7692 + pc['E'], 'R22 (ii) Bad minus F_0 <= 130984 + |E(B)|', (info, pc['BAD']))
        mx('(6,4,4,4,4), case %s: Bad minus F_0' % case, pc['BAD'])
    else:
        hyp(pc['S'] + 4 * xc + pc['NP'] <= 10254, '(H) S + 4 x_C + N\'(B) <= 10254 outside (6,4,4,4,4)', (info, pc['S'], xc, pc['NP']))
        mx('not (6,4,4,4,4): S + 4 x_C + N\'(B) (needed: at most 10254)', pc['S'] + 4 * xc + pc['NP'])
        mx('not (6,4,4,4,4): N\'(B)', pc['NP'])
        mx('not (6,4,4,4,4): S', pc['S'])
        mx('not (6,4,4,4,4): Bad minus F_0', pc['BAD'])
        if lib22.live_levels(B, n, 5) == []:
            check(np.array_equal(NpB, pc['_E']), 'R22 (v) no live level of 5: N\'(B) = E(B)', info)
    # ---- the theorem
    check(pc['BAD'] <= 121244 + 4 * xc + pc['S'] + pc['NP'], 'R22 (i) Bad minus F_0 <= 121244 + 4 x_C + |S| + |N\'(B)|', info)
    if pc['NP'] <= 5210:
        check(pc['BAD'] <= 131498, 'R22 (v) closed when |N\'(B)| <= 5210', info)
    mx('Bad minus F_0', pc['BAD'])
    mx('S', pc['S'])
    if pc['etaS'] < pc['S'] or pc['eta2S'] < pc['S']:
        STAT['[number] multisets where eta or eta\' is not injective on S'] += 1
    if pc['BAD'] > 131498:
        print('RECORD %d %s' % (pc['BAD'] + 705432, info), flush=True)
    STAT['multisets'] += 1
    STAT['case ' + case] += 1
    STAT['case %s, 3-split of C %s' % (case, splitC)] += 1
    key = 'case %s, C %s' % (case, splitC)
    for nm, v in (('BAD', pc['BAD']), ('S', pc['S']), ('W', pc['W']), ('XW', pc['XW']), ('ZC', zc), ('YC', yc), ('NP', pc['NP']), ('E', pc['E'])):
        mx('TABLE|%s|%s' % (key, nm), v)
    print('%s n=%d 5:%s case %s C%s BAD %d T %d S %d (%d eta) W %d XW %d ZC %d YC %d NP %d E %d NA %d/%d ExcA %d/%d' % (
        tag, n, s5, case, splitC, pc['BAD'], pc['T'], pc['S'], pc['etaS'], pc['W'], pc['XW'], zc, yc, pc['NP'], pc['E'],
        int(datA['Np'].sum()), int(datA2['Np'].sum()), excA, excA2), flush=True)
    return pc


if __name__ == '__main__':
    if MODE == 'named':
        from collections import Counter as _C
        _c3 = _C(b % 3 for b in REC_PAIRS)
        B = sorted(REC_PAIRS + REC_PAIRS, key=lambda b: (-_c3[b % 3], b % 3, b))
        analyse(B, 93555, 'record')
    else:
        while time.time() - T0 < SECS:
            B, n, tag = make(MODE)
            j0, parts = lib22.split3(B, n)
            if j0 != 1 or [len(p) for p in parts] != [18, 2, 2]:
                STAT['skipped (not first split (18,2,2))'] += 1
                continue
            analyse(B, n, tag)
    print('SUMMARY mode %s seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (MODE, SEED, time.time() - T0, STAT['multisets'], FAILS))
    for k in sorted(STAT):
        print('STAT %s: %d' % (k, STAT[k]))
    for k in sorted(MAXV):
        print('MAX %s: %d' % (k, MAXV[k]))
