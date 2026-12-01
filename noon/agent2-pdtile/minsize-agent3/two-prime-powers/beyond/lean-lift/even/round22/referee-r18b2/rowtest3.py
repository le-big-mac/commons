# rowtest.py MODE SEED SECONDS -- multisets of twenty-two elements with first split (18,2,2), exact pieces by row22/rlib,
# held against Lemma H22 (a), (b), (c), Theorem R22 (i) to (iv+), Remark P's rows, and (H) outside the six lists.
# MODE: six (the six lists, every case), big (the four lists with a class of ten or more), loose (not heavy),
#       nbr (neighbours of the record and of its variants), named (the record with P, P' moved into the class of six).
import sys, time, random
import numpy as np
from rlib import Count
from row22 import pieces, list5
from gen import crt, tree3

MODE = sys.argv[1]; SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3])
rng = random.Random(SEED)
SIX = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
BIG = [(10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2), (14, 2, 2, 2, 2)]
NU = {(6, 4, 4, 4, 4): 8206, (8, 4, 4, 4, 2): 7682, (6, 6, 4, 4, 2): 7714, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234,
      (8, 8, 2, 2, 2): 6786, (10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}
MS = dict(zip(SIX, [2048, 1920, 1928, 1716, 2496, 1600]))
BOUND = dict(zip(SIX, [131498, 130846, 130886, 130224, 130974, 129630]))
# Lemma S22 (I): Q(s, a) + 128 by the size of the class that holds P and P'
SI = {(6, 4, 4, 4, 4): {4: 2048, 6: 1154}, (8, 4, 4, 4, 2): {4: 1920, 8: 1024}, (6, 6, 4, 4, 2): {4: 1928, 6: 1088},
      (6, 6, 6, 2, 2): {6: 1028}, (8, 6, 4, 2, 2): {4: 1808, 6: 1024, 8: 968}, (8, 8, 2, 2, 2): {8: 912}}
SIII = dict(zip(SIX, [152, 128, 480, 508, 528, 644]))
RECORD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
stats = {}
fails = 0
count = 0


def mx(key, val):
    if key not in stats or val > stats[key]:
        stats[key] = val


def check(name, ok, info):
    global fails
    stats['asserted ' + name] = stats.get('asserted ' + name, 0) + 1
    if not ok:
        fails += 1
        print('FAIL', name, info, flush=True)


def case_of(B, n, res, i):
    """where P and P' lie among the classes modulo 5^i: ('I', size), ('II',), ('III',)"""
    q = 5 ** i
    cl = {}
    for b in B:
        cl[b % q] = cl.get(b % q, 0) + 1
    p = [x % q for x in res['P']]; pp = [x % q for x in res['Pp']]
    if p[0] != p[1] or pp[0] != pp[1]:
        return ('III',)
    if p[0] == pp[0]:
        return ('I', cl[p[0]])
    return ('II', cl[p[0]], cl[pp[0]])


def examine(B, n, tag):
    global count
    try:
        res = pieces(B, n, want_sets=True)
    except AssertionError:
        return None
    count += 1
    Sset = res['sets']['S']
    inj = int(Sset.reshape(1 << 11, 4, 512).sum(axis=1).max()) <= 1 if Sset.any() else True      # eta: P' dropped
    injp = int(Sset.reshape(1 << 11, 4, 4, 128).sum(axis=2).max()) <= 1 if Sset.any() else True  # eta': P dropped
    info = (tag, n, sorted(B))
    bad, S, W, XW, NP, T = res['BAD'], res['S'], res['W'], res['XW'], res['NP'], res['T']
    xC = max(0, XW - 8432)
    C = res['C']
    cc = Count(C, n)
    Z = int(cc.Z().sum()); Y = int(cc.Y().sum())
    csplit = tuple(sorted((len(c) for c in cc.classes), reverse=True))
    check('|T| = 87516', T == 87516, info)
    check('W22 (1) |W| <= 4 X_W', W <= 4 * XW, info)
    check('W22 (1) X_W <= |Z(C)|', XW <= Z, info + (XW, Z))
    check('X146 x_C <= 146', xC <= 146, info + (XW,))
    check('R22-U (a) |S| <= 2178', S <= 2178, info + (S,))
    check('R22 (i)', bad <= 121244 + 4 * xC + S + NP, info)
    check('R22 (iv+) |S| <= 3812', S <= 3812, info + (S,))
    if NP <= 5210:
        check('R22 (iv) closed when N\' <= 5210', bad <= 131498, info + (bad,))
    if bad > 131498:
        print('RECORD', bad, info, flush=True)
    i, s = list5(B, n)
    mx('BAD overall', bad); mx('X_W overall', XW); mx('Z(C) overall', Z); mx('S overall', S); mx('N\' overall', NP)
    mx('Y(C) %s' % (csplit,), Y)
    if s in SIX:
        cs = case_of(B, n, res, i)
        key = '%s %s' % (s, cs)
        stats['multisets ' + key] = stats.get('multisets ' + key, 0) + 1
        mx('BAD ' + key, bad); mx('S ' + key, S); mx('X_W ' + key, XW); mx('S + 4x_C ' + key, S + 4 * xC)
        check('H22 (c) |S| + 4 x_C <= M_s %s' % (s,), S + 4 * xC <= MS[s], info + (S, XW))
        check('R22 (ii),(iii) BAD <= bound %s' % (s,), bad <= BOUND[s], info + (bad,))
        check('N22 (b) |N\'(B)| <= nu_s', NP <= NU[s], info + (NP,))
        if cs[0] == 'I':
            check('S22 (I) |S| <= Q + 128', S <= SI[s][cs[1]], info + (S,))
            check('S22+ (0+) eta and eta\' injective on S (case I)', inj and injp, info)
            if cs[1] == 4 and s in (SIX[0], SIX[1]):
                check('H22 (a) X_W <= 8432, Z(C) <= 8432', XW <= 8432 and Z <= 8432, info + (XW, Z))
                mx('Z(C) under H22 (a)', Z)
            if cs[1] == 4 and s == SIX[2]:
                check('H22 (b) x_C <= 146', xC <= 146 and Z <= 8432 + 146, info + (XW, Z))
                if csplit == (10, 4, 4):
                    check('H22 (b) |Y(C)| <= 84, |Z(C)| <= 8484', Y <= 84 and Z <= 8484, info + (Y, Z))
                    mx('Y(C) under H22 (b), (10,4,4)', Y)
                mx('Z(C) under H22 (b)', Z)
                check('MINE (E1) Z(C) <= 8432, X_W <= 8432, BAD <= 130886 under (6,6,4,4,2), class of four', Z <= 8432 and XW <= 8432 and bad <= 130886, info + (XW, Z, bad))
                capm = {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}
                if csplit in capm:
                    check('MINE (E1) Y by row %s' % (csplit,), Y <= capm[csplit], info + (Y,))
            if s == SIX[0] and cs[1] == 6:
                check('R22 (ii) 131292', bad <= 131292, info + (bad,))
                if csplit == (6, 6, 6):
                    check('R22 (ii) 130636 for (6,6,6)', bad <= 130636 and Y <= 8, info + (bad, Y))
                    mx('BAD (6,4,4,4,4), P+P\' in the six, C (6,6,6)', bad)
        elif cs[0] == 'II':
            check('S22+ (II+) |S| <= 128', S <= 128, info + (S,))
            mx('S in case II %s' % (s,), S)
            if min(cs[1:]) >= 4:
                check('S22+ (0+) eta and eta\' injective on S (case II)', inj and injp, info)
            if s == SIX[0]:
                check('Remark P 130394', bad <= 130394, info + (bad,))
        else:
            check('S22+ (III+) |S| <= 152, 128, 480, 508, 528, 644', S <= SIII[s], info + (S,))
            mx('S in case III %s' % (s,), S)
            if s == SIX[0]:
                check('Remark P 130418', bad <= 130418, info + (bad,))
    else:
        h = S + 4 * xC + NP
        key = 'list %s' % (s,) if s in BIG else 'not heavy'
        stats['multisets ' + key] = stats.get('multisets ' + key, 0) + 1
        mx('(H) S + 4 x_C + N\' ' + key, h); mx('BAD ' + key, bad); mx('S ' + key, S); mx('N\' ' + key, NP)
        mx('X_W ' + key, XW)
        if h > 10254:
            print('HYPFAIL', h, info, flush=True)
        if s in BIG:
            check('N22 (b) |N\'(B)| <= nu_s', NP <= NU[s], info + (NP,))
            check('R22-U (c) |S| <= 2026 and the sum <= 2026 + 688 + nu_s', S <= 2026 and h <= 2026 + 688 + NU[s], info + (S, h))
        else:
            check('U20 Statement 8: |N\'(B)| <= 6780 (not heavy); R22-U (b) sum <= 9646', NP <= 6780 and h <= 9646, info + (NP, h))
    return res


def units_from_slots(labels):
    """labels: class label of each of the 18 places of C; returns units [(size, label)] with pairs where possible."""
    out = []
    for lab in sorted(set(labels)):
        r = labels.count(lab)
        if rng.random() < 0.12 and r >= 2:
            out += [(1, lab), (1, lab)]
            r -= 2
        out += [(2, lab)] * (r // 2) + [(1, lab)] * (r % 2)
    return out


def split_units(units, target):
    for _ in range(30):
        us = units[:]
        rng.shuffle(us)
        room = list(target)
        cls = []
        ok = True
        for u in us:
            cand = [t for t in range(len(room)) if room[t] >= u[0]]
            if not cand:
                ok = False
                break
            t = rng.choice(cand)
            room[t] -= u[0]
            cls.append(t)
        if ok and all(r == 0 for r in room):
            return us, cls
    return None, None


CSPLITS = [(6, 6, 6)] * 5 + [(8, 6, 4), (8, 6, 4), (10, 4, 4), (10, 4, 4), (14, 2, 2), (14, 2, 2), (12, 4, 2), (10, 6, 2),
                             (8, 8, 2), (16, 2), (12, 6)]


def build_row(s, case, k=5, with11=True, r25=False):
    """B one full group s at level 1 of 5, P and P' by case; returns (B, n) or None."""
    s = list(s)
    labs = list(range(5))
    rng.shuffle(labs)
    size = dict(zip(labs, s))
    if case == 'I4':
        cand = [l for l in labs if size[l] == 4]
        if not cand:
            return None
        a = rng.choice(cand); pl = [a, a]; ppl = [a, a]
    elif case == 'Ibig':
        cand = [l for l in labs if size[l] >= 6]
        if not cand:
            return None
        a = rng.choice(cand); pl = [a, a]; ppl = [a, a]
    elif case == 'II':
        a, b = rng.sample(labs, 2); pl = [a, a]; ppl = [b, b]
    elif case == 'III':
        a, b = rng.sample(labs, 2); pl = [a, b]
        ppl = [a, b] if rng.random() < 0.5 else rng.choice([[x, x] for x in labs] + [rng.sample(labs, 2)])
    else:
        return None
    left = dict(size)
    for l in pl + ppl:
        left[l] -= 1
        if left[l] < 0:
            return None
    labels = [l for l in labs for _ in range(left[l])]
    units = units_from_slots(labels)
    target = rng.choice(CSPLITS)
    us, cls = split_units(units, target)
    if us is None:
        return None
    # residues modulo 3^k: C = 0 mod 3, classes at level 2
    order = [0, 1, 2]
    rng.shuffle(order)
    res3 = [None] * len(us)
    reclike = (target == (6, 6, 6) and rng.random() < 0.7)
    levs = [2, 3, 4]
    rng.shuffle(levs)
    for t in range(len(target)):
        idx = [j for j in range(len(us)) if cls[j] == t]
        base = order[t] * 3
        if reclike and len(idx) == 3 and k >= 5:
            lv = levs[t]
            for d, j in enumerate(idx):
                res3[j] = base + sum(rng.randrange(3) * 3 ** q for q in range(2, lv)) * 0 + d * 3 ** lv
        else:
            sub = tree3(len(idx), 2, k, rng, base=base, stay=0.3)
            for j, a3 in zip(idx, sub):
                res3[j] = a3
    elems = []      # (res3, lab5, pairid)
    for u, a3 in zip(us, res3):
        elems.append([u[0], a3, u[1]])
    hi = lambda: sum(rng.randrange(3) * 3 ** q for q in range(1, k)) if rng.random() < 0.5 else 0
    hp = hi(); hq = hi()
    if pl[0] == pl[1] and rng.random() < 0.9:
        elems.append([2, 1 + hp, pl[0]])
    else:
        elems += [[1, 1 + hp, pl[0]], [1, 1 + (hp if rng.random() < 0.7 else hi()), pl[1]]]
    if ppl[0] == ppl[1] and rng.random() < 0.9:
        elems.append([2, 2 + hq, ppl[0]])
    else:
        elems += [[1, 2 + hq, ppl[0]], [1, 2 + (hq if rng.random() < 0.7 else hi()), ppl[1]]]
    # residues modulo 7 (and 11), by unit
    nu = len(elems)
    m7 = rng.choice(['rec', 'rec', 'recP', 'rand', 'few'])
    if m7 in ('rec', 'recP'):
        slots = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6]
        rng.shuffle(slots)
        r7 = [slots[j % 11] for j in range(nu)]
        if m7 == 'recP' and nu >= 2:
            # the last two units (P, P') into one class of 7, exchanging with whoever holds it
            tgt = r7[nu - 1]
            for j in range(nu - 2):
                if r7[j] == tgt and r7[nu - 2] != tgt:
                    r7[j], r7[nu - 2] = r7[nu - 2], r7[j]
                    break
    elif m7 == 'rand':
        r7 = [rng.randrange(7) for _ in range(nu)]
    else:
        q7 = rng.randrange(1, 4)
        r7 = [rng.randrange(q7) for _ in range(nu)]
    r11 = list(range(11)) * 2
    rng.shuffle(r11)
    if rng.random() < 0.3:
        r11 = [rng.randrange(11) for _ in range(nu)]
    n = 3 ** k * 5 * 7 * (11 if with11 else 1) * (5 if r25 else 1)
    B = []
    for j, (sz, a3, l5) in enumerate(elems):
        x = crt(a3, 3 ** k, l5, 5)
        mod = 3 ** k * 5
        if r25:
            l25 = l5 + 5 * rng.randrange(5)
            x = crt(a3, 3 ** k, l25, 25)
            mod = 3 ** k * 25
        x = crt(x, mod, r7[j], 7)
        mod *= 7
        if with11:
            x = crt(x, mod, r11[j % len(r11)], 11)
        B += [x] * sz
    return B, n


def loose_row():
    """a multiset of the row whose classes modulo 5 are laid at random (mostly not heavy)."""
    s = [1] * 5
    for _ in range(17):
        s[rng.randrange(5)] += 1
    s = tuple(sorted(s, reverse=True))
    labs = list(range(5))
    size = dict(zip(labs, s))
    # put P and P' anywhere
    places = [l for l in labs for _ in range(size[l])]
    rng.shuffle(places)
    pl = places[:2]; ppl = places[2:4]
    if rng.random() < 0.7:
        pl = [pl[0], pl[0]]; ppl = [ppl[0], ppl[0]]
    return s, pl, ppl


def nbr():
    n = 93555
    base = [RECORD, [19483, 785, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047],
            [19483, 19496, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]][rng.randrange(3) if rng.random() < 0.4 else 0]
    pairs = list(base)
    B = [p for p in pairs for _ in range(2)]
    for _ in range(rng.choice([1, 1, 2, 2, 3])):
        j = rng.randrange(22) if rng.random() < 0.25 else 2 * rng.randrange(11)
        both = (j % 2 == 0) and rng.random() < 0.85
        q = rng.choice([5, 5, 7, 7, 11, 243, 243, 81 * 5])
        x = B[j]
        if q == 243:
            # keep the class modulo 3, change the higher digits
            newr = x % 3 + 3 * rng.randrange(81)
            y = crt(newr, 243, x % 385, 385)
        elif q == 81 * 5:
            newr = x % 3 + 3 * rng.randrange(81)
            y = crt(newr, 243, crt(rng.randrange(5), 5, x % 77, 77), 385)
        else:
            rest = n // q
            y = crt(x % rest, rest, rng.randrange(q), q)
        B[j] = y
        if both:
            B[j + 1] = y
    return B, n


t0 = time.time()
if MODE == 'named':
    # the record with P and P' moved (modulo 5) into the class of six, two pairs of that class into the old class of P, P'
    n = 93555
    import itertools
    r5 = [p % 5 for p in RECORD]
    cnt5 = {t: r5.count(t) for t in set(r5)}
    six = [t for t in cnt5 if cnt5[t] == 3][0]
    B0 = [p for p in RECORD for _ in range(2)]
    res0 = pieces(B0, n)
    pval = res0['P'][0]; qval = res0['Pp'][0]
    old = pval % 5
    insix = [p for p in RECORD if p % 5 == six]
    for keep in insix:
        newpairs = []
        for p in RECORD:
            if p in (pval, qval):
                newpairs.append(crt(p % 18711, 18711, six, 5))
            elif p % 5 == six and p != keep:
                newpairs.append(crt(p % 18711, 18711, old, 5))
            else:
                newpairs.append(p)
        B = [p for p in newpairs for _ in range(2)]
        res = examine(B, n, 'named-six keep %d' % keep)
        print('NAMED P+P\' in the class of six, keep', keep, {k_: v for k_, v in res.items() if k_ in ('BAD', 'T', 'S', 'W', 'XW', 'NP', 'E', 'total')},
              'list', list5(B, n), 'pairs', newpairs, flush=True)
else:
    while time.time() - t0 < SECONDS:
        if MODE == 'nbr':
            B, n = nbr()
            examine(B, n, 'nbr')
            continue
        if MODE == 'six':
            s = rng.choice(SIX)
            case = rng.choice(['I4', 'I4', 'Ibig', 'II', 'III'])
            out = build_row(s, case, k=rng.choice([4, 5, 5]), with11=rng.random() < 0.6, r25=rng.random() < 0.2)
        elif MODE == 'big':
            s = rng.choice(BIG)
            case = rng.choice(['I4', 'Ibig', 'Ibig', 'II', 'III'])
            out = build_row(s, case, k=rng.choice([4, 5]), with11=rng.random() < 0.4, r25=rng.random() < 0.6)
        else:
            s = [1] * 5
            for _ in range(17):
                s[rng.randrange(5)] += 1
            if rng.random() < 0.5:
                s = rng.choice([(5, 5, 4, 4, 4), (7, 4, 4, 4, 3), (6, 5, 4, 4, 3), (6, 4, 4, 4, 3, ), (5, 5, 5, 4, 3), (7, 5, 4, 4, 2), (6, 5, 5, 4, 2)])
                s = list(s) + [0] * (5 - len(s))
                if sum(s) != 22:
                    s[-1] += 22 - sum(s)
            case = rng.choice(['Ibig', 'II', 'III', 'I4'])
            out = build_row(tuple(s), case, k=rng.choice([4, 5]), with11=rng.random() < 0.4, r25=rng.random() < 0.3)
        if out is None:
            continue
        examine(out[0], out[1], MODE + ' ' + str(s))

print('SUMMARY mode %s seed %d seconds %d: multisets %d, failures %d' % (MODE, SEED, SECONDS, count, fails))
for key in sorted(stats):
    print(key, stats[key])
