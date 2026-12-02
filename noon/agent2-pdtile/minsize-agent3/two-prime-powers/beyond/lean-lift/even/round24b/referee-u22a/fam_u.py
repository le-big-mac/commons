# Referee u22a: families of multisets of twenty-two elements built from structures (my own generators), every one counted
# exactly by ucount.py and held against the clauses by uanal.py.
# usage: fam_u.py FAMILY SEED SECONDS
import sys, time, random
from collections import Counter
import numpy as np
import ucount as U, uanal as X

fam, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
R = random.Random(seed)
rng = np.random.default_rng(seed)
HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2),
         (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
OTHER5 = [(18, 1, 1, 1, 1), (10, 10, 2), (7, 5, 4, 4, 2), (5, 5, 4, 4, 4), (12, 10), (10, 6, 6), (22,), (9, 4, 4, 3, 2), (6, 6, 5, 3, 2)]


def crt(res):
    """res: dict q -> list of 22 residues modulo q (pairwise coprime q); returns (A, n)"""
    n = 1
    for q in res:
        n *= q
    A = []
    for i in range(22):
        x = 0
        for q, r in res.items():
            m = n // q
            x += r[i] * m * pow(m, -1, q)
        A.append(x % n)
    return A, n


def classes(sizes, q, order=None):
    """residues modulo q: consecutive blocks of the given sizes get distinct random residues; 'order' permutes the elements"""
    rs = R.sample(range(q), len(sizes))
    out = []
    for s, r in zip(sizes, rs):
        out += [r] * s
    assert len(out) == 22
    if order is not None:
        o2 = [0] * 22
        for pos, el in enumerate(order):
            o2[el] = out[pos]
        out = o2
    return out


def balanced(signs, fixed, kappa, p=7):
    """residues modulo p for elements with the given signs so that (number of +) - (number of -) is kappa in every residue
    class; fixed: dict position -> residue (prescribed residues for some positions). Returns list or None."""
    if kappa < 0:
        return balanced([-x for x in signs], fixed, -kappa, p)
    n = len(signs)
    res = [None] * n
    minus = [i for i in range(n) if signs[i] < 0]
    plus = [i for i in range(n) if signs[i] > 0]
    nm = [0] * p
    for i in minus:
        res[i] = fixed[i] if i in fixed else R.randrange(p)
        nm[res[i]] += 1
    need = [kappa + nm[r] for r in range(p)]
    if min(need) < 0 or sum(need) != len(plus):
        return None
    for i in plus:
        if i in fixed:
            if need[fixed[i]] <= 0:
                return None
            res[i] = fixed[i]
            need[fixed[i]] -= 1
    rest = [i for i in plus if i not in fixed]
    pool = []
    for r in range(p):
        pool += [r] * need[r]
    R.shuffle(pool)
    for i, r in zip(rest, pool):
        res[i] = r
    return res


def five_structure(q5, placed=None):
    """residues modulo q5 (5 or 25). placed: None, or (set_minor) = the elements that should number (s-2)/2 in every class of s"""
    if R.random() < 0.8:
        sizes = R.choice(HEAVY)
    else:
        sizes = R.choice(OTHER5)
    els = list(range(22))
    R.shuffle(els)
    if placed is not None and len(sizes) == 5 and all(s % 2 == 0 for s in sizes):
        minor = [e for e in els if e in placed]
        major = [e for e in els if e not in placed]
        order = []
        for s in sizes:
            k = (s - 2) // 2
            order += [minor.pop() for _ in range(k)] + [major.pop() for _ in range(s - k)]
    else:
        order = els
    if q5 == 5:
        return classes(sizes, 5, order)
    mode = R.randrange(3)
    base = classes(sizes, 5, order)
    if mode == 0:      # the list at level 2: all congruent modulo 5
        c = R.randrange(5)
        return [c + 5 * b for b in base]
    if mode == 1:      # the list at level 1, lifts at random
        return [b + 5 * R.randrange(5) for b in base]
    # the list at level 1, each class one class modulo 25 but the largest, which is spread
    big = max(set(base), key=base.count)
    lift = {b: R.randrange(5) for b in set(base)}
    out = []
    k = 0
    for b in base:
        if b == big:
            out.append(b + 5 * (k % 5) if R.random() < 0.8 else b + 5 * R.randrange(5))
            k += 1
        else:
            out.append(b + 5 * lift[b])
    return out


def perturb(res):
    q = R.choice(list(res))
    i = R.randrange(22)
    res[q][i] = R.randrange(q)


def gen_p17():
    six = set(R.sample(range(22), 6))
    r17 = R.sample(range(17), 17)
    m17, m7 = [None] * 22, [None] * 22
    r7 = R.sample(range(7), 7)
    k = 1
    k7 = 1
    for i in range(22):
        if i in six:
            m17[i] = r17[0]
            m7[i] = r7[k7]
            k7 += 1
        else:
            m17[i] = r17[k]
            k += 1
            m7[i] = r7[0]
    res = {17: m17}
    u = R.random()
    if u < 0.15:      # 49: the structure of 7 at level 2
        c = R.randrange(7)
        res[49] = [c + 7 * x for x in m7]
    elif u < 0.3:     # 49: at level 1 with lifts at random
        res[49] = [x + 7 * R.randrange(7) for x in m7]
    else:
        res[7] = m7
    q5 = 25 if R.random() < 0.25 else 5
    res[q5] = five_structure(q5, placed=six if R.random() < 0.6 else None)
    u = R.random()
    if u < 0.12:
        res[11] = classes(R.choice([(2,) * 11, (12,) + (1,) * 10, (22,), (11, 11)]), 11, R.sample(range(22), 22))
    elif u < 0.24:
        res[13] = classes(R.choice([(10,) + (1,) * 12, (22,), (11, 11), (8, 3) + (1,) * 11]), 13, R.sample(range(22), 22))
    u = R.random()
    if u < 0.35:
        perturb(res)
    if u < 0.1:
        perturb(res)
    return crt(res)


def gen_p13():
    """a planned signing with one unlike sign z that is bad at 13^c * 7 (v = +), beside a structure of 5"""
    opt = R.randrange(6)
    els = R.sample(range(22), 22)
    if opt == 0:
        G, outs = [10] + [1] * 12, []
    elif opt == 1:
        G, outs = [8, 3] + [1] * 11, []
    elif opt == 2:
        G, outs = [3] + [1] * 12, [7]
    elif opt == 3:
        G, outs = [8] + [1] * 12, [2]
    elif opt == 4:
        G, outs = [1] * 13, [7, 2]
    else:
        G, outs = [1] * 13, [9]
    use169 = bool(outs)
    pos = 0
    Gcl = []
    for s in G:
        Gcl.append(els[pos:pos + s])
        pos += s
    Ocl = []
    for s in outs:
        Ocl.append(els[pos:pos + s])
        pos += s
    # the class Y of z
    if opt == 0:
        Y = Gcl[0]
    elif opt == 1:
        Y = Gcl[1]
    elif opt == 2:
        Y = Gcl[0]
    elif opt == 3:
        Y = Ocl[0]
    elif opt == 4:
        Y = Ocl[1]
    else:
        Y = Ocl[0]
    z = R.choice(Y)
    sign = {e: 1 for e in range(22)}
    sign[z] = -1
    singles = [c[0] for c in Gcl if len(c) == 1]
    b0 = singles[0]
    c0 = R.randrange(7)
    m7 = [None] * 22
    for e in singles:
        m7[e] = c0
    for T in Gcl:
        if len(T) >= 2:
            sg = [sign[e] for e in T] + [-1]
            kappa = (sum(sg)) // 7
            assert sum(sg) % 7 == 0
            r = balanced(sg, {len(T): c0}, kappa)
            if r is None:
                return None
            for e, x in zip(T, r[:-1]):
                m7[e] = x
    for Ucl in Ocl:
        sg = [sign[e] for e in Ucl]
        assert sum(sg) % 7 == 0
        r = balanced(sg, {}, sum(sg) // 7)
        if r is None:
            return None
        for e, x in zip(Ucl, r):
            m7[e] = x
    m13 = [None] * 22
    r13 = R.sample(range(13), 13)
    if not use169:
        for c, r in zip(Gcl, r13):
            for e in c:
                m13[e] = r
        res = {13: m13}
    else:
        g0, g1, g2 = R.sample(range(13), 3)
        for c, r in zip(Gcl, r13):
            for e in c:
                m13[e] = g0 + 13 * r
        same_group = R.random() < 0.5
        for k, c in enumerate(Ocl):
            gg = g1 if (k == 0 or same_group) else g2
            r = R.randrange(13) if k == 0 else (m13[Ocl[0][0]] // 13 + 1 + R.randrange(12)) % 13
            for e in c:
                m13[e] = gg + 13 * r
        res = {169: m13}
    res[7] = m7
    u = R.random()
    if u < 0.6:
        # (6,4,4,4,4) with z in the class of six
        rest = [e for e in range(22) if e != z]
        R.shuffle(rest)
        order = [z] + rest
        res[5] = classes((6, 4, 4, 4, 4), 5, order)
    else:
        res[5] = five_structure(5)
    u = R.random()
    if u < 0.3:
        perturb(res)
    return crt(res)


def gen_p11():
    """11 alone ((2^11) at 11, or two groups (1^11), (1^11) at 121), or a planned signing bad at 11 * 7, beside others"""
    u = R.random()
    els = R.sample(range(22), 22)
    res = {}
    if u < 0.3:
        res[11] = classes((2,) * 11, 11, els)
    elif u < 0.5:
        g0, g1 = R.sample(range(11), 2)
        m = [None] * 22
        ra, rb = R.sample(range(11), 11), R.sample(range(11), 11)
        for k in range(11):
            m[els[k]] = g0 + 11 * ra[k]
            m[els[11 + k]] = g1 + 11 * rb[k]
        res[121] = m
    else:
        # one full group with a single element, a planned signing bad at 11 * 7 (v = +)
        special = R.choice([8, 6])
        left = 22 - 10 - special
        sizes = [special] + [1] * 10
        while left > 0:
            k = R.randrange(1, 11)
            if sizes[k] in (1, 3):
                sizes[k] += 2
                left -= 2
        pos = 0
        m11, m7 = [None] * 22, [None] * 22
        r11 = R.sample(range(11), 11)
        c0 = R.randrange(7)
        for k, s in enumerate(sizes):
            T = els[pos:pos + s]
            pos += s
            for e in T:
                m11[e] = r11[k]
            if s == 1:
                m7[T[0]] = c0
                continue
            if k == 0:
                sg = [1] * s if special == 8 else [-1] * s
            else:
                sg = [1] * ((s + 1) // 2) + [-1] * ((s - 1) // 2)
            sg = sg + [-1]
            r = balanced(sg, {s: c0}, sum(sg) // 7)
            if r is None:
                return None
            for e, x in zip(T, r[:-1]):
                m7[e] = x
        res[11] = m11
        res[7] = m7
    if 7 not in res:
        if R.random() < 0.5:
            res[7] = classes(R.choice([(4, 4, 4, 4, 2, 2, 2), (16, 1, 1, 1, 1, 1, 1), (6, 4, 4, 2, 2, 2, 2), (22,), (10, 2, 2, 2, 2, 2, 2)]), 7, R.sample(range(22), 22))
    u = R.random()
    if u < 0.35:
        # 17 with 5 for twenty-two equal signs: (6,1^16) at 17, the sixteen congruent modulo 5, the six with one of them (3,1,1,1,1)
        six = R.sample(range(22), 6)
        r17 = R.sample(range(17), 17)
        m17, m5 = [None] * 22, [None] * 22
        r5 = R.sample(range(5), 5)
        k = 1
        for i in range(22):
            if i in six:
                m17[i] = r17[0]
            else:
                m17[i] = r17[k]
                k += 1
                m5[i] = r5[0]
        for k, e in enumerate(six):
            m5[e] = r5[[0, 0, 1, 2, 3, 4][k]]
        res[17] = m17
        res[5] = m5
    elif u < 0.9:
        res[5] = five_structure(5)
    if len(res) == 1:
        res[5] = five_structure(5)
    if R.random() < 0.3:
        perturb(res)
    return crt(res)


def gen_p19():
    """((4,1^18); 0) at 19 with (18,1,1,1,1) at 5, beside a structure of 7 (and sometimes 11 or 13 or 25)"""
    four = R.sample(range(22), 4)
    r19 = R.sample(range(19), 19)
    r5 = R.sample(range(5), 5)
    m19, m5 = [None] * 22, [None] * 22
    k, k5 = 1, 1
    for i in range(22):
        if i in four:
            m19[i] = r19[0]
            m5[i] = r5[k5]
            k5 += 1
        else:
            m19[i] = r19[k]
            k += 1
            m5[i] = r5[0]
    res = {19: m19}
    if R.random() < 0.2:
        res[25] = [x + 5 * R.randrange(5) for x in m5] if R.random() < 0.5 else [R.randrange(5) * 0 + 3 + 5 * x for x in m5]
    else:
        res[5] = m5
    u = R.random()
    if u < 0.5:
        # seven even sizes, the four spread so that seven equal sums 2 are possible: every class of s holds (s-2)/2 of the four
        sizes = R.choice([(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)])
        minor = list(four)
        major = [e for e in range(22) if e not in four]
        R.shuffle(minor)
        R.shuffle(major)
        order = []
        for s in sizes:
            kk = (s - 2) // 2
            order += [minor.pop() for _ in range(kk)] + [major.pop() for _ in range(s - kk)]
        res[7] = classes(sizes, 7, order)
    elif u < 0.8:
        res[7] = classes(R.choice([(4, 4, 4, 4, 2, 2, 2), (16, 1, 1, 1, 1, 1, 1), (6, 4, 4, 2, 2, 2, 2), (4, 3, 3, 3, 3, 3, 3), (8, 4, 2, 2, 2, 2, 2)]), 7, R.sample(range(22), 22))
    u = R.random()
    if u < 0.15:
        res[11] = classes(R.choice([(2,) * 11, (12,) + (1,) * 10, (22,)]), 11, R.sample(range(22), 22))
    elif u < 0.3:
        res[13] = classes(R.choice([(10,) + (1,) * 12, (22,), (8, 3) + (1,) * 11]), 13, R.sample(range(22), 22))
    if R.random() < 0.3:
        perturb(res)
    return crt(res)


def big_class_25(k):
    """residues modulo 5 (the second digit) for a class of k elements: structures at level 2"""
    opts = {10: [(2, 2, 2, 2, 2), (6, 1, 1, 1, 1), (4, 2, 2, 1, 1), (3, 3, 2, 1, 1), (5, 2, 1, 1, 1), (10,), (4, 3, 1, 1, 1), (3, 3, 1, 1, 1, 1)],
            12: [(4, 2, 2, 2, 2), (6, 3, 1, 1, 1), (8, 1, 1, 1, 1), (3, 3, 2, 2, 2), (2, 2, 2, 2, 2, 2), (7, 2, 1, 1, 1), (5, 3, 2, 1, 1), (12,)],
            14: [(6, 2, 2, 2, 2), (4, 4, 2, 2, 2), (10, 1, 1, 1, 1), (8, 3, 1, 1, 1), (6, 5, 1, 1, 1), (3, 3, 3, 3, 2), (14,), (6, 3, 3, 1, 1)],
            16: [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (12, 1, 1, 1, 1), (8, 2, 2, 2, 2), (16,), (6, 6, 2, 1, 1)],
            18: [(6, 6, 2, 2, 2), (4, 4, 4, 4, 2), (14, 1, 1, 1, 1), (8, 4, 2, 2, 2), (18,)],
            20: [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (16, 1, 1, 1, 1), (8, 6, 2, 2, 2), (20,)],
            22: [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (18, 1, 1, 1, 1), (10, 4, 4, 2, 2), (14, 2, 2, 2, 2), (12, 4, 2, 2, 2)]}
    sizes = R.choice(opts[k])
    if len(sizes) == 6:      # two groups cannot be made modulo 25 inside one class modulo 5: take five classes and one doubled
        sizes = sizes[:5]
        sizes = tuple(list(sizes[:4]) + [k - sum(sizes[:4])])
    rs = R.sample(range(5), len(sizes))
    out = []
    for s, r in zip(sizes, rs):
        out += [r] * s
    R.shuffle(out)
    return out


def gen_two5():
    """two live levels of 5 on 25 * m: a list at level 1 with a class of at least ten, that class structured at level 2;
    the cofactor structured by a few residues or by a plan"""
    lists1 = [(10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (14, 2, 2, 2, 2), (10, 10, 2), (12, 10), (10, 6, 6), (10, 4, 4, 4),
              (10, 5, 5, 1, 1), (12, 2, 2, 2, 2, 2), (10, 3, 3, 3, 3), (16, 2, 2, 1, 1), (10, 8, 2, 2), (12, 6, 2, 2), (14, 4, 2, 2), (10, 6, 4, 2),
              (18, 1, 1, 1, 1), (16, 2, 2, 2), (20, 2), (22,)]
    sizes = R.choice(lists1)
    if sum(sizes) != 22:
        return None
    if len(sizes) > 5:
        return None
    els = R.sample(range(22), 22)
    r5 = R.sample(range(5), len(sizes))
    m25 = [None] * 22
    pos = 0
    for s, r in zip(sizes, r5):
        cl = els[pos:pos + s]
        pos += s
        if s >= 10 and R.random() < 0.9:
            dig = big_class_25(s)
        elif R.random() < 0.7:
            dig = [R.randrange(5)] * s
        else:
            dig = [R.randrange(5) for _ in range(s)]
        for e, dd in zip(cl, dig):
            m25[e] = r + 5 * dd
    res = {25: m25}
    cof = R.choice([(7,), (7,), (11,), (13,), (7, 11), (7, 13), (7, 17), (17,), (19,), (7, 19), (11, 13)])
    for p in cof:
        u = R.random()
        if u < 0.35:
            k = R.choice([1, 2, 2, 3])
            vals = R.sample(range(p), k)
            res[p] = [R.choice(vals) for _ in range(22)]
        elif u < 0.7:
            # a structure with a large class and single elements
            big = 22 - (p - 1) if p <= 19 else 22
            if big < 1:
                res[p] = [R.randrange(p) for _ in range(22)]
            else:
                res[p] = classes((big,) + (1,) * (p - 1), p, R.sample(range(22), 22))
        elif u < 0.85:
            res[p] = [R.randrange(p) for _ in range(22)]
        else:
            # even sizes
            if p == 7:
                res[p] = classes(R.choice([(4, 4, 4, 4, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2), (7, 5, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2)]), 7, R.sample(range(22), 22))
            elif p == 11:
                res[p] = classes((2,) * 11, 11, R.sample(range(22), 22))
            else:
                res[p] = [R.randrange(p) for _ in range(22)]
    return crt(res)


GEN = {'p17': gen_p17, 'p13': gen_p13, 'p11': gen_p11, 'p19': gen_p19, 'two5': gen_two5}
t0 = time.time()
nm = 0
tot = Counter()
pairk = Counter()
forms = Counter()
examples = {}
fails = []
maxM = 0
maxExc = 0
ypairs = 0
while time.time() - t0 < secs:
    out = GEN[fam]()
    if out is None:
        continue
    A, n = out
    if len(U.divisors_gt1(n)) > 56:
        continue
    r = X.analyse(A, n, rng)
    nm += 1
    tot['multisets'] += 1
    tot["with N' not empty"] += r['N'] > 0
    tot['with Exc not empty'] += r['Exc'] > 0
    tot['heavy'] += r['heavy'] is not None
    if r['heavy'] in X.HEAVY6:
        tot['one of the six lists'] += 1
        tot['six lists, Exc not empty'] += r['Exc'] > 0
        if r['heavy'] != (6, 4, 4, 4, 4):
            tot['five lists with a class of two'] += 1
            tot['five lists, placed for kind 17 (so Exc must be 2)'] += bool(r.get('placed17'))
            tot['five lists, Exc = 2'] += r['Exc'] == 2
            tot['five lists, structures of 17 and 7 present but not placed (Exc must be empty)'] += (X.struct17(A, n) is not None and not r.get('placed17'))
    tot['signings bad at a power of 5 (outside sum 0)'] += r['P5']
    tot['with signings at two different powers of 5 in the modulus (25 | n)'] += n % 25 == 0
    tot['z20 = 8'] += r['z20'] == 8
    tot['rejected candidates'] += r['rejected']
    for k, v in r['zsizes'].items():
        tot['signings sum 20 bad at 13.7 with z in a subclass of %d' % k] += v
    ypairs += r['ypairs']
    maxM = max(maxM, r['maxM'])
    maxExc = max(maxExc, r['Exc'])
    for k, v in r['pairkinds'].items():
        pairk[k] += v
        if k not in examples:
            examples[k] = (n, r['examples'][k], A)
    for k, v in r['formcnt'].items():
        forms[k] += v
    if r['fails']:
        fails.append((A, n, r['fails'][:5]))
        print('FAIL', A, n, r['fails'][:5], flush=True)
    if r['maxM'] >= 3:
        print('THREE MINIMAL DIVISORS', A, n, dict(r['exc_kinds']), flush=True)
print('family', fam, 'seed', seed, ': %d s' % (time.time() - t0))
for k, v in tot.items():
    print('  ', k, ':', int(v))
print('   (Y), (Y2) pairs tested:', ypairs)
print('   largest number of minimal divisors:', maxM, '; largest |Exc|:', maxExc)
print('   signings by (primes of g, |sum|):', dict(forms))
for k, v in sorted(pairk.items(), key=str):
    print('   kind of signings with at least two minimal divisors', k, ':', v, '; e.g. on Z_%d' % examples[k][0], examples[k][1])
print('   multisets with a failed assertion:', len(fails))
