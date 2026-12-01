"""R18b: built multisets of twenty-two elements with first split (18,2,2); every piece counted exactly (lib22.py);
the clauses of the text ASSERTED (a failure prints a line FAIL), hypotheses tested apart (HYPFAIL), a multiset with
more than 131498 bad signings outside sum 0 prints RECORD.
usage: test22b.py MODE SEED SECONDS      MODE in a b c d mix heavy free m25 e11 h8 h8m named
(second round: the six lists with all sizes at most 8, with their clauses; the first round's program is test22.round1.py)
"""
import sys, time, random, re
from collections import Counter
import numpy as np
import lib22
from lib22 import exactn
import tables22 as tb
import tables22c as tc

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
    m25 = (mode in ('m25', 'h8m'))
    sub = mode
    if mode in ('mix', 'm25', 'e11'):
        sub = rng.choice(['a', 'a', 'b', 'b', 'c', 'd'])
    L8 = None
    if mode in ('h8', 'h8m'):
        L8 = rng.choice([(4, 2, 2, 2, 1), (4, 2, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 3, 1, 1), (4, 3, 2, 1, 1), (4, 4, 1, 1, 1), (3, 2, 2, 2, 2)])
        sub = rng.choice(['I', 'I', 'I', 'II', 'split', 'split'])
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
    elif sub == 'I':
        a_ = rng.choice([c for c in range(5) if L8[c] >= 2])
        if L8 == (3, 3, 2, 2, 1) and rng.random() < 0.6:
            a_ = rng.choice([2, 3])
        lab = place(L8, {9: a_, 10: a_})
    elif sub == 'II':
        a_, b_ = rng.sample(range(5), 2)
        lab = place(L8, {9: a_, 10: b_})
    elif sub == 'split':
        s_, t_ = rng.sample(range(5), 2)
        if rng.random() < 0.6:
            big = [c for c in range(5) if L8[c] >= 3]
            if len(big) >= 2:
                s_, t_ = rng.sample(big, 2)
        sizes = list(L8)
        sizes[s_] -= 1
        sizes[t_] -= 1
        rest = [c for c, k in enumerate(sizes) for _ in range(k)]
        rng.shuffle(rest)
        it = iter(rest)
        lab = [None] * 11
        if rng.random() < 0.5:
            brokenC = rng.randrange(9)
            for s in range(11):
                if s not in (brokenC, 10):
                    lab[s] = next(it)
            lab[brokenC] = (s_, t_)
            lab[10] = (s_, t_)
        else:
            for s in range(9):
                lab[s] = next(it)
            lab[9] = (s_, t_)
            lab[10] = (s_, t_)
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
        hi = {}
        for res in set(r5):
            el = [k for k in range(22) if r5[k] == res]
            if len(el) < 5:
                continue
            pat = rng.choice(['one5', 'one5', 'five', 'five', 'five3', 'rand', 'pairs', 'same'])
            # the elements that stay when a split pair is taken away come first, so that 'five' makes them a full group
            el.sort(key=lambda k: (k >= 20, rng.random()))
            if pat == 'one5':
                for t, k in enumerate(el):
                    hi[k] = t % 5
            elif pat == 'five':
                for t, k in enumerate(el):
                    hi[k] = t if t < 5 else rng.randrange(5)
            elif pat == 'five3':
                for t, k in enumerate(el):
                    hi[k] = t if t < 5 else 0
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
            r5[k] = r5[k] + 5 * hi.get(k, rng.randrange(5) if rng.random() < 0.2 else 0)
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
    if sub in ('d', 'split') and rng.random() < 0.5:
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


def make_f4():
    perm5 = rng.sample(range(5), 5)
    slots = list(range(9))
    rng.shuffle(slots)
    cl5 = {}
    for s in slots[:3]:
        cl5[s] = 0
    cl5[slots[3]] = 1
    cl5[slots[4]] = 2
    for s in slots[5:7]:
        cl5[s] = 3
    for s in slots[7:9]:
        cl5[s] = 4
    r5 = [None] * 22
    for s in range(9):
        r5[2 * s] = r5[2 * s + 1] = perm5[cl5[s]]
    r5[18] = r5[20] = perm5[1]
    r5[19] = r5[21] = perm5[2]
    p7 = rng.sample(range(7), 7)
    abcd, efg = p7[:4], p7[4:]
    h = rng.randrange(7)
    r7 = [None] * 22
    six = [k for k in range(18) if r5[k] == perm5[0]]
    pat = abcd + [h, h]
    rng.shuffle(pat)
    for k, r in zip(six, pat):
        r7[k] = r
    for lab_, pk, qk in ((1, 18, 20), (2, 19, 21)):
        el = [k for k in range(18) if r5[k] == perm5[lab_]] + [pk]
        pat = efg[:]
        rng.shuffle(pat)
        for k, r in zip(el, pat):
            r7[k] = r
        r7[qk] = r7[pk]
    for lab_ in (3, 4):
        el = [k for k in range(18) if r5[k] == perm5[lab_]]
        pat = abcd[:]
        rng.shuffle(pat)
        for k, r in zip(el, pat):
            r7[k] = r
    if rng.random() < 0.15:
        r7[rng.randrange(22)] = rng.randrange(7)
    kind = rng.choice(['rec', 'best', 'tree'])
    dig, ttag = tree_C(kind)
    r3 = []
    for s in range(9):
        v = 3 * (dig[s][1] + 3 * dig[s][2] + 9 * dig[s][3] + 27 * dig[s][4])
        r3 += [v, v]
    for cls3 in (1, 2):
        v = cls3 + 3 * rng.randrange(81)
        r3 += [v, v]
    B = []
    for k in range(22):
        x, n = crt([r3[k], r5[k], r7[k]], [243, 5, 7])
        B.append(x)
    return B, n, 'f4/d/%s' % ttag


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
        if splitC == (10, 4, 4):
            check(yc <= 170, 'A: X146 |Y(C)| <= 170 in the row (10,4,4) (R10\'s Lemma W (2))', (info, yc))
        check(zc <= 8432 + 146, 'A: X146 |Z(C)| <= 8578', (info, zc))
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
    if s5 in tb.LISTS:
        q5 = 5 ** i5
        size_of = {r: len(v) for r, v in cls5.items()}
        check(np.array_equal(NpB, pure | pc['_E']), 'F22 (F.3) N\'(B) = Pure u E(B)', info)
        check(int(pure.sum()) == tb.PURE22[s5], 'F22 (F.3) |Pure minus F_0| of the list', info)
        check(pc['E'] <= 514, 'N22 |E(B)| <= 514', info)
        check(pc['NP'] <= tb.NU[s5], 'N22 (b) |N\'(B)| <= the number of the list', info)
        rp = [p % q5 for p in P]
        rp2 = [p % q5 for p in P2]
        inside = rp[0] == rp[1]
        inside2 = rp2[0] == rp2[1]
        if inside and inside2:
            case = ('I%d' % size_of[rp[0]]) if rp[0] == rp2[0] else 'II'
        else:
            case = 'split'
        if s5 == (6, 4, 4, 4, 4):
            case = {'I4': 'a', 'I6': 'b', 'II': 'c', 'split': 'd'}[case]
        # Lemma F22 on A and A'
        NPU = {}
        NPU1 = {}
        for U, dU, nm in ((A, datA, 'A'), (A2, datA2, 'A\'')):
            cu = sub_struct(U, 5, i5)
            szs = tuple(sorted(cu.values(), reverse=True))
            pu = dU['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~dU['F0']
            if len(cu) == 5 and all(x % 2 == 0 for x in szs):
                check(np.array_equal(dU['Np'], pu | dU['E']), 'F22 (F.3) N\'(%s) = Pure u E' % nm, info)
                check(int(pu.sum()) == tb.pure(szs), 'F22 (F.3) |Pure minus F_0| for the sizes of %s' % nm, info)
                both = int((pu & dU['E']).sum())
                if szs != (4, 4, 4, 4, 4):
                    check(both == 0, 'F22 (F.3) Pure and E disjoint (twenty elements with a class of two)', info)
                else:
                    check(both <= 2, 'F22 (F.3) at most two signings in Pure and E under (4,4,4,4,4)', info)
                    mx('E(A) meets Pure(A) under (4,4,4,4,4) [number of signings]', both)
                ex_, idx_, is_ = exc_count(dU)
                if ex_:
                    check(bool(np.all((pu & dU['E'])[idx_[is_]])), 'F22 (F.3) Exc lies in Pure and E', info)
            elif len(cu) < 5 and all(x % 2 == 0 for x in szs):
                check(np.array_equal(dU['Np'], dU['E']), 'F22 (F.4) N\'(%s) = E when a class is missed' % nm, info)
            elif len(cu) == 5:
                # two odd classes: sizes in the order of the classes of B, largest first
                order = sorted(cls5, key=lambda r: (-len(cls5[r]), r))
                u_ = tuple(cu.get(r, 0) for r in order)
                capU = tb.Li(u_) + tb.Lh(u_)
                rest = int((dU['Np'] & ~dU['E']).sum())
                check(rest <= capU, 'F22 (F.4) |N\'(%s) minus E| <= Li + Lh' % nm, (info, u_, rest, capU))
                mx('N\'(A) - E(A) for the sizes %s (F.4: at most %d)' % (tuple(sorted(u_, reverse=True)), capU), rest)
                NPU[nm] = 128 + capU
                capU1 = tb.Li(u_) + tc.Lh1(u_)
                check(rest <= capU1, 'A: F22 (F.4+) |N\'(%s) minus E| <= Li + Lh1' % nm, (info, u_, rest, capU1))
                exo_, idxo_, iso_ = exc_count(dU)
                check(exo_ <= capU1, 'A: S22+ |Exc(%s)| <= Li + Lh1 for two odd classes' % nm, (info, u_, exo_, capU1))
                mx('A: Exc(A) for two odd classes', exo_)
                NPU1[nm] = (capU1, exo_, int(dU['Np'].sum()))
        # Lemma S22
        puA = datA['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA['F0']
        puA2 = datA2['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA2['F0']
        inP = puA[pc['_eta']] if len(S) else np.zeros(0, dtype=bool)
        inP2 = puA2[pc['_eta2']] if len(S) else np.zeros(0, dtype=bool)
        s_1 = int(inP.sum())
        if inside2 and size_of[rp2[0]] >= 4:
            check(pc['etaS'] == pc['S'] and pc['S'] <= int(datA['Np'].sum()), 'A: S22+ eta injective on S, |S| <= |N\'(A)|, when A is one full group of five even sizes', info)
        if inside and size_of[rp[0]] >= 4:
            check(pc['eta2S'] == pc['S'] and pc['S'] <= int(datA2['Np'].sum()), 'A: S22+ eta\' injective on S, |S| <= |N\'(A\')|, when A\' is one full group of five even sizes', info)
        s_2 = pc['S'] - s_1
        Cmiss = len(sub_struct(C, 5, i5)) < 5
        order = sorted(cls5, key=lambda r: (-len(cls5[r]), r))
        sizes_sorted = [len(cls5[r]) for r in order]
        if inside and inside2 and rp[0] == rp2[0]:
            x_ = size_of[rp[0]]
            a_ = order.index(rp[0])
            qq = tb.Q(tuple(sizes_sorted), a_)
            check(s_1 <= qq, 'S22 (I) |S_1| <= Q(s, a)', (info, s_1, qq))
            eo = int((datA['E'] & ~puA).sum())
            check(s_2 <= eo and s_2 <= 128, 'S22 (I) the others at most |E(A) minus Pure(A)| <= 128', (info, s_2, eo))
            check(pc['S'] <= qq + 128, 'S22 (I) |S| <= Q + 128', (info, pc['S']))
            if s_1:
                check(bool(np.all(pc['_sP_S'][inP] != 0)), 'S22 (I) no signing of S_1 has tau = 0', info)
            if s_2:
                e2 = pc['_eta'][~inP]
                check(len(np.unique(e2)) == len(e2), 'S22 (0) eta injective on S minus S_1', info)
            mx('%s, P u P\' in a class of %d: S (at most %d)' % (s5, x_, qq + 128), pc['S'])
            mx('%s, P u P\' in a class of %d: S_1 (at most %d)' % (s5, x_, qq), s_1)
            mx('%s, P u P\' in a class of %d: S + 4 x_C' % (s5, x_), pc['S'] + 4 * xc)
            mx('%s, P u P\' in a class of %d: x_C' % (s5, x_), pc['XW'] - 8432)
            if x_ == 4:
                check(Cmiss, 'case I4: C misses a class', info)
                check(pc['etaS'] == pc['S'] and pc['eta2S'] == pc['S'], 'S22 (I) eta, eta\' injective on S when P u P\' is a class of four', info)
                check(pc['S'] <= int(datA['Np'].sum()), 'S22 (I) |S| <= |N\'(A)| when P u P\' is a class of four', info)
                if s_1:
                    Sq = S[inP]
                    ok = np.ones(len(Sq), dtype=bool)
                    sgn = lib22.ssum(Sq, [18, 19, 20, 21])
                    ok &= np.abs(sgn) == 4
                    for r, v in cls5.items():
                        vc = [k for k in v if k < 18]
                        if vc:
                            ok &= lib22.ssum(Sq, vc) == -sgn // 2
                    check(bool(ok.all()), 'S22 (I) the pattern Q5', info)
                if s5 in ((6, 4, 4, 4, 4), (8, 4, 4, 4, 2)):
                    check(xc == 0, 'H22 (a) X_W <= 8432 when C misses a class', (info, pc['XW']))
                    check(zc <= 8432, 'H22 (a) |Z(C)| <= 8432 when C misses a class', (info, zc))
                    if nu is not None:
                        check(nu, 'H22 (a): (nu) holds when C misses a class', info)
                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432, 'A: H22 (b+) |Z(C)| <= 8432 under (6,6,4,4,2) when P u P\' is a class of four', (info, zc))
                    check(yc <= {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}.get(splitC, 10 ** 9), 'A: H22 (b+) |Y(C)| <= 0, 24, 22, 32 by row', (info, splitC, yc))
                    mx('A: (6,6,4,4,2), P u P\' a class of four: Z(C) (at most 8432)', zc)
                    mx('A: (6,6,4,4,2), P u P\' a class of four: Y(C)', yc)
                if s5 == (6, 4, 4, 4, 4):
                    # Remark R22' (3+): if |S| > 1920 and |E(A)| > 26, P and P' are congruent as multisets modulo 7^l
                    if pc['S'] > 1920 and int(datA['E'].sum()) > 26:
                        l7 = lib22.live_levels(A, n, 7)[0]
                        q7 = 7 ** l7
                        check(sorted(p % q7 for p in P) == sorted(p % q7 for p in P2), 'A: R22\' (3+) P and P\' congruent modulo 7^l when |S| > 1920 and |E(A)| > 26', info)
                        STAT['A: [number] multisets with |S| > 1920 and |E(A)| > 26 (case a)'] += 1
                    if pc['BAD'] == 131498:
                        l7 = lib22.live_levels(B, n, 7)[0]
                        q7 = 7 ** l7
                        check(len(set(p % q7 for p in P + P2)) == 1 and sum(1 for b in B if b % q7 == P[0] % q7) == 4, 'A: R22\' (3+) with 131498, P u P\' is one class of four modulo 7^l', info)
                        STAT['A: [number] multisets with 131498'] += 1
                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432 + 146, 'H22 (b) |Z(C)| <= 8578 under (6,6,4,4,2) when P u P\' is a class of four', (info, zc))
                    if splitC == (10, 4, 4):
                        check(yc <= 84, 'H22 (b) |Y(C)| <= 84 in the row (10,4,4) under (6,6,4,4,2), C missing a class of four', (info, yc))
                        mx('(6,6,4,4,2), C missing a class of four, row (10,4,4): Y(C) (at most 84)', yc)
        elif inside and inside2:
            if size_of[rp[0]] >= 4 and size_of[rp2[0]] >= 4:
                check(not bool((inP & inP2).any()), 'S22 (II) no signing of S has eta in Pure(A) and eta\' in Pure(A\')', info)
                eo = int((datA['E'] & ~puA).sum()) + int((datA2['E'] & ~puA2).sum())
                check(pc['S'] <= eo and pc['S'] <= 256, 'S22 (II) |S| <= |E(A) minus Pure| + |E(A\') minus Pure| <= 256', (info, pc['S'], eo))
            else:
                check(pc['S'] <= 128, 'S22 (II) |S| <= 128 when a pair is a class of two', (info, pc['S']))
            mx('%s, P in one class, P\' in another: S (at most 256)' % (s5,), pc['S'])
            check(pc['S'] <= 128, 'A: S22+ (II) |S| <= 128', (info, pc['S']))
            s_1b = int(inP2.sum())
            check(s_1 <= 2 and s_1b <= 2, 'A: S22+ (II) at most 2 signings of S with eta in Pure(A), and with eta\' in Pure(A\')', (info, s_1, s_1b))
            if s_1 or s_1b:
                check(pc['S'] <= 28, 'A: S22+ (II) |S| <= 28 if such a signing exists', (info, pc['S']))
                STAT['A: [number] multisets of case II with a signing of S whose eta is in Pure'] += 1
            mx('A: P in one class, P\' in another: S (at most 128)', pc['S'])
            mx('%s, P in one class, P\' in another: S + 4 x_C' % (s5,), pc['S'] + 4 * xc)
        else:
            if not inside2:
                capS = 2 * NPU['A']
                check(pc['S'] <= 2 * int(datA['Np'].sum()) and int(datA['Np'].sum()) <= NPU['A'], 'S22 (III) |S| <= 2 |N\'(A)|, |N\'(A)| <= 128 + Li + Lh (P\' split)', (info, pc['S']))
            else:
                capS = 2 * NPU['A\'']
                check(pc['S'] <= 2 * int(datA2['Np'].sum()) and int(datA2['Np'].sum()) <= NPU['A\''], 'S22 (III) |S| <= 2 |N\'(A\')|, |N\'(A\')| <= 128 + Li + Lh (P split)', (info, pc['S']))
            check(pc['S'] <= 2 * tb.split_worst(tuple(sizes_sorted)), 'S22 (III) |S| <= the number of the list for a split pair', (info, pc['S']))
            side = 'A' if not inside2 else 'A\''
            cap1_, exo1_, np1_ = NPU1[side]
            check(pc['S'] <= np1_ + exo1_ and np1_ + exo1_ <= 128 + 2 * cap1_, 'A: S22+ (III) |S| <= |N\'| + |Exc| <= 128 + 2 (Li + Lh1) for the side of the split pair', (info, pc['S'], np1_, exo1_, cap1_))
            check(pc['S'] <= 128 + 2 * tc.split_worst1(tuple(sizes_sorted)), 'A: S22+ (III) |S| <= the sharper number of the list', (info, pc['S']))
            mx('A: %s, a pair over two classes: S (at most %d)' % (s5, 128 + 2 * tc.split_worst1(tuple(sizes_sorted))), pc['S'])
            mx('%s, a pair over two classes: S (at most %d)' % (s5, 2 * tb.split_worst(tuple(sizes_sorted))), pc['S'])
            mx('%s, a pair over two classes: S + 4 x_C' % (s5,), pc['S'] + 4 * xc)
        check(pc['S'] + 4 * xc <= tb.M(s5), 'R22 |S| + 4 x_C <= M_s under the list', (info, pc['S'], xc, tb.M(s5)))
        check(pc['BAD'] <= tb.TOT(s5), 'R22 (ii), (iii) Bad minus F_0 <= the number of the list', (info, pc['BAD']))
        check(pc['S'] + 4 * xc <= tc.M1(s5), 'A: H22 (c+) |S| + 4 x_C <= the sharper M_s', (info, pc['S'], xc))
        check(pc['BAD'] <= tc.TOT1(s5), 'A: R22 (iii+) Bad minus F_0 <= the sharper number of the list', (info, pc['BAD']))
        mx('A: %s: Bad minus F_0 (sharper number %d)' % (s5, tc.TOT1(s5)), pc['BAD'])
        if s5 == (6, 4, 4, 4, 4):
            check(pc['BAD'] <= 123292 + 7692 + pc['E'], 'R22 (ii) Bad minus F_0 <= 130984 + |E(B)|', (info, pc['BAD']))
            if case != 'a':
                check(pc['BAD'] <= 131292, 'R22 (ii) at most 131292 when P u P\' is not a class of four', (info, pc['BAD']))
        mx('%s, case %s: Bad minus F_0 (list at most %d)' % (s5, case, tb.TOT(s5)), pc['BAD'])
        mx('%s: Bad minus F_0 (at most %d)' % (s5, tb.TOT(s5)), pc['BAD'])
    else:
        hyp(pc['S'] + 4 * xc + pc['NP'] <= 10254, '(H) S + 4 x_C + N\'(B) <= 10254 outside (6,4,4,4,4)', (info, pc['S'], xc, pc['NP']))
        mx('not (6,4,4,4,4): S + 4 x_C + N\'(B) (needed: at most 10254)', pc['S'] + 4 * xc + pc['NP'])
        mx('not (6,4,4,4,4): N\'(B)', pc['NP'])
        mx('not (6,4,4,4,4): S', pc['S'])
        mx('not (6,4,4,4,4): Bad minus F_0', pc['BAD'])
        if lib22.live_levels(B, n, 5) == []:
            check(np.array_equal(NpB, pc['_E']), 'R22 (v) no live level of 5: N\'(B) = E(B)', info)
        if s5 in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2)):
            q5_ = 5 ** i5
            ten = [r for r, v in cls5.items() if len(v) == 10][0]
            capn = 1920 if s5 == (10, 4, 4, 2, 2) else 1808
            for pair_, dat_, et_, nm_ in ((P2, datA, pc['etaS'], 'A'), (P, datA2, pc['eta2S'], 'A\'')):
                if all(p % q5_ == ten for p in pair_):
                    ex_, idx_, is_ = exc_count(dat_)
                    check(ex_ == 0 and et_ == pc['S'] and pc['S'] <= int(dat_['Np'].sum()) <= capn, 'A: R22 (vii) a pair inside the class of ten: Exc empty, |S| <= |N\'| <= 1920 resp. 1808', (info, nm_, pc['S']))
                    check(pc['S'] + 4 * xc + pc['NP'] <= 10254, 'A: R22 (vii) (H) holds when a pair lies inside the class of ten', (info, pc['S'], xc, pc['NP']))
                    STAT['A: [number] multisets with a pair inside the class of ten, list %s' % (s5,)] += 1
                    mx('A: a pair inside the class of ten, list %s: S + 4 x_C + N\'(B) (at most 10254)' % (s5,), pc['S'] + 4 * xc + pc['NP'])
                    mx('A: a pair inside the class of ten, list %s: S (at most %d)' % (s5, capn), pc['S'])
                    break
    # ---- the theorem
    check(pc['BAD'] <= 121244 + 4 * xc + pc['S'] + pc['NP'], 'R22 (i) Bad minus F_0 <= 121244 + 4 x_C + |S| + |N\'(B)|', info)
    if pc['NP'] <= 5210:
        check(pc['BAD'] <= 131498, 'R22 (v) closed when |N\'(B)| <= 5210', info)
    check(pc['S'] <= 3812, 'R22 (iv) |S| <= 3812', (info, pc['S']))
    if pc['NP'] <= 5754:
        check(pc['BAD'] <= 131498, 'R22 (iv) closed when |N\'(B)| <= 5754', info)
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
    if MODE == 'nbr':
        from collections import Counter as _C
        mods = (243, 5, 7, 11)
        res = [[b % m for m in mods] for b in REC_PAIRS]
        c3 = _C(r[0] % 3 for r in res)
        small = [k for k, r in enumerate(res) if c3[r[0] % 3] == 1]
        big = [k for k, r in enumerate(res) if c3[r[0] % 3] == 9]
        order = big + small
        while time.time() - T0 < SECS:
            new = [list(r) for r in res]
            for _ in range(rng.choice([1, 1, 2])):
                k = rng.randrange(11)
                j = rng.randrange(4)
                if j == 0:
                    new[k][0] = (new[k][0] % 3) + 3 * rng.randrange(81)
                else:
                    new[k][j] = rng.randrange(mods[j])
            el = []
            for kk in order:
                el += [list(new[kk]), list(new[kk])]
            tag = 'nbr'
            if rng.random() < 0.2:
                e_ = rng.randrange(22)
                j = rng.choice([1, 2])
                el[e_][j] = rng.randrange(mods[j])
                tag = 'nbr/broken'
            B = [crt(r, list(mods))[0] for r in el]
            j0, parts = lib22.split3(B, 93555)
            if j0 != 1 or [len(q) for q in parts] != [18, 2, 2]:
                STAT['skipped (not first split (18,2,2))'] += 1
                continue
            analyse(B, 93555, tag)
    elif MODE == 'named8':
        from collections import Counter as _C
        mods = (243, 5, 7, 11)
        res = [[b % m for m in mods] for b in REC_PAIRS]
        c3 = _C(r[0] % 3 for r in res)
        small = [k for k, r in enumerate(res) if c3[r[0] % 3] == 1]
        big = [k for k, r in enumerate(res) if c3[r[0] % 3] == 9]
        assert len(small) == 2 and len(big) == 9
        r_pp = res[small[0]][1]
        assert res[small[1]][1] == r_pp
        c5 = _C(r[1] for r in res)
        r_six = [r for r, v in c5.items() if v == 3][0]
        fours = [r for r, v in c5.items() if v == 2 and r != r_pp]
        best = {}
        for k in big:
            if res[k][1] not in fours:
                continue
            for target in [r_six] + [f for f in fours if f != res[k][1]]:
                new = [list(r) for r in res]
                new[k][1] = target
                pairs = [crt(r, list(mods))[0] for r in new]
                order = big + small
                B = []
                for kk in order:
                    B += [pairs[kk], pairs[kk]]
                pc = analyse(B, 93555, 'named8')
                i5, cls5, s5 = one_full_group(B, 93555, 5)
                if s5 not in best or pc['BAD'] > best[s5][0]:
                    best[s5] = (pc['BAD'], pc['T'], pc['S'], pc['W'], pc['NP'], pairs)
        for s5 in sorted(best):
            b = best[s5]
            print('NAMED8 list %s: the largest Bad minus F_0 among the variants: %d = %d + %d + %d + %d (T + S + W + N\'); in all %d bad signings; pairs %s' % (s5, b[0], b[1], b[2], b[3], b[4], b[0] + 705432, b[5]))
            assert b[0] == b[1] + b[2] + b[3] + b[4]
    elif MODE == 'named636':
        from collections import Counter as _C
        R636 = [56905, 25965, 19496, 81962, 79112, 84641, 49103, 52220, 55094, 91979, 18203]
        _c3 = _C(b % 3 for b in R636)
        B = sorted(R636 + R636, key=lambda b: (-_c3[b % 3], b % 3, b))
        pc = analyse(B, 93555, 'named636')
        print('NAMED636 the second referee\'s eleven pairs %s on Z_93555: Bad minus F_0 = %d = %d + %d + %d + %d (T + S + W + N\'); X_W = %d; in all %d bad signings' % (R636, pc['BAD'], pc['T'], pc['S'], pc['W'], pc['NP'], pc['XW'], pc['BAD'] + 705432))
        assert pc['BAD'] == 130636 and pc['BAD'] == pc['T'] + pc['S'] + pc['W'] + pc['NP']
    elif MODE == 'named':
        from collections import Counter as _C
        _c3 = _C(b % 3 for b in REC_PAIRS)
        B = sorted(REC_PAIRS + REC_PAIRS, key=lambda b: (-_c3[b % 3], b % 3, b))
        analyse(B, 93555, 'record')
    else:
        while time.time() - T0 < SECS:
            B, n, tag = make_f4() if MODE == 'f4' else make(MODE)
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
