# Copy A of the referee: exact counts on multisets of twenty-one elements built against O21's Tool 2'' with (N7),
# Lemma L21 and Lemma B21.  Moduli prime to 3 (these statements are about divisors prime to 3 only).
# usage: fa_test.py SEED SECONDS [KINDS comma separated]
import sys, time, random
from collections import defaultdict, Counter
from fa_lib import (Signings, divisors, factor, union, full_groups, level_groups, Level, OM5, OMALL, N5, NALL, parts,
                    allparts, tool1_bound)

seed = int(sys.argv[1])
secs = float(sys.argv[2])
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
rng = random.Random(seed)
T7 = Level(7, OM5, N5, True)
TQ = {q: Level(q, OMALL, NALL, False) for q in (11, 13, 17, 19)}
TOPQ = {11: 932, 13: 254, 17: 20, 19: 6}


# ---------- generators (digits of a residue modulo p^a: b = sum d_k p^(k-1))
def subtree(size, depth, style, p=7):
    if depth == 0:
        return [()] * size
    if style == 'same' or size == 1:
        d = tuple(rng.randrange(p) for _ in range(depth))
        return [d] * size
    if isinstance(style, tuple):  # ('shape', sizes): these class sizes at the next level
        shape = style[1]
        digs = rng.sample(range(p), len(shape))
        out = []
        for dg, s in zip(digs, shape):
            st = 'full' if s >= p and rng.random() < 0.85 else ('same' if rng.random() < 0.8 else 'rand')
            out += [(dg,) + t for t in subtree(s, depth - 1, st, p)]
        return out
    if style == 'full' and size >= p:
        shapes = list(parts(size, p))
        shape = rng.choice(shapes)
        return subtree(size, depth, ('shape', shape), p)
    # 'rand'
    k = rng.randint(1, min(p, size))
    digs = rng.sample(range(p), k)
    cnt = Counter(rng.choice(digs) for _ in range(size))
    out = []
    for dg, s in cnt.items():
        st = rng.choice(['same', 'same', 'rand'] + (['full', 'full'] if s >= p else []))
        out += [(dg,) + t for t in subtree(s, depth - 1, st, p)]
    return out


def cls_style(s, psame=0.85):
    if s >= 7:
        r = rng.random()
        if r < 0.7:
            return 'full'
        if r < 0.85 and s >= 8:
            return ('shape', (7, s - 7))
        return 'rand'
    return 'same' if rng.random() < psame else 'rand'


def build7(a, l, G, outside, stylesG=None):
    out = []
    if l == 1:
        assert not outside and a >= 1
        digs = rng.sample(range(7), 7)
        for t, (dg, s) in enumerate(zip(digs, G)):
            st = stylesG[t] if stylesG else cls_style(s)
            out += [(dg,) + x for x in subtree(s, a - 1, st)]
    else:
        assert a >= 2 and len(outside) <= 5
        tops = rng.sample(range(7), 1 + len(outside))
        digs = rng.sample(range(7), 7)
        for t, (dg, s) in enumerate(zip(digs, G)):
            st = stylesG[t] if stylesG else cls_style(s)
            out += [(tops[0], dg) + x for x in subtree(s, a - 2, st)]
        for gi, grp in enumerate(outside):
            digs = rng.sample(range(7), len(grp))
            for dg, s in zip(digs, grp):
                out += [(tops[1 + gi], dg) + x for x in subtree(s, a - 2, cls_style(s))]
    assert len(out) == 21, (a, l, G, outside)
    return out


def rand_outside(R):
    """a random arrangement of R elements in groups at level 2 beside the full group (at most five groups)"""
    if R == 0:
        return []
    r = rng.random()
    if r < 0.3:
        return [(R,)]
    if r < 0.45 and R >= 7:
        g = rng.randint(7, R)
        shape = rng.choice(list(parts(g, 7)))
        rest = R - g
        return [tuple(shape)] + ([(rest,)] if rest else [])
    if r < 0.6 and R % 2 == 0 and R // 2 <= 6:
        return [tuple([2] * (R // 2))]
    p = rng.choice(list(allparts(R)))
    groups = []
    p = list(p)
    rng.shuffle(p)
    ng = rng.randint(1, 3)
    buckets = [[] for _ in range(ng)]
    for u in p:
        buckets[rng.randrange(ng)].append(u)
    groups = [tuple(b) for b in buckets if b]
    if any(len(g) > 7 for g in groups) or len(groups) > 5:
        return [(R,)]
    return groups


NS_L1 = [(3,) * 7, (4, 3, 3, 3, 3, 3, 2), (5, 4, 4, 2, 2, 2, 2), (6, 5, 2, 2, 2, 2, 2), (4, 4, 4, 3, 2, 2, 2),
         (6, 4, 3, 2, 2, 2, 2), (7, 4, 2, 2, 2, 2, 2), (9, 2, 2, 2, 2, 2, 2), (5, 5, 3, 2, 2, 2, 2),
         (8, 3, 2, 2, 2, 2, 2), (4, 4, 3, 3, 3, 2, 2)]
NS_ALL21 = [G for G in parts(21, 7) if min(G) >= 2]
NS_L2 = [((3, 3, 3, 3, 3, 3, 2), [(1,)]), ((2,) * 7, [(1,) * 7]), ((2,) * 7, [(7,)]), ((5, 4, 2, 2, 2, 2, 2), [(2,)]),
         ((4, 2, 2, 2, 2, 2, 2), [(5,)]), ((5, 2, 2, 2, 2, 2, 2), [(4,)]), ((7, 2, 2, 2, 2, 2, 2), [(2,)]),
         ((4, 4, 2, 2, 2, 2, 2), [(2, 1)]), ((3, 2, 2, 2, 2, 2, 2), [(6,)]), ((3, 2, 2, 2, 2, 2, 2), [(4, 2)]),
         ((4, 2, 2, 2, 2, 2, 2), [(2,), (2, 1)]), ((2,) * 7, [(4, 2, 1)]), ((2,) * 7, [(2, 2, 2, 1)]),
         ((4, 4, 3, 2, 2, 2, 2), [(2,)]), ((6, 3, 2, 2, 2, 2, 2), [(2,)])]
SG_L1 = [(15, 1, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1), (11, 5, 1, 1, 1, 1, 1), (9, 7, 1, 1, 1, 1, 1),
         (11, 3, 3, 1, 1, 1, 1), (9, 5, 3, 1, 1, 1, 1), (7, 7, 3, 1, 1, 1, 1), (7, 5, 5, 1, 1, 1, 1)]
SG_L2 = [((13, 1, 1, 1, 1, 1, 1), [(2,)]), ((1,) * 7, [(14,)]), ((1,) * 7, [(1,) * 7, (7,)]),
         ((1,) * 7, [(1,) * 7, (1,) * 7]), ((1,) * 7, [(2,) * 7]), ((1,) * 7, [(8, 1, 1, 1, 1, 1, 1)]),
         ((11, 1, 1, 1, 1, 1, 1), [(4,)]), ((9, 1, 1, 1, 1, 1, 1), [(6,)]), ((3, 1, 1, 1, 1, 1, 1), [(3, 1, 1, 1, 1, 1, 1), (3,)]),
         ((1,) * 7, [(8,), (6,)]), ((1,) * 7, [(10,), (4,)]), ((7, 1, 1, 1, 1, 1, 1), [(8,)]), ((5, 1, 1, 1, 1, 1, 1), [(10,)])]


def gen7(kind):
    """returns (a7, digits of the 21 elements, level l of the structure built)"""
    if kind == 'L21a':
        a = rng.choice([2, 3, 3, 4])
        st9 = rng.choice([('shape', (3, 1, 1, 1, 1, 1, 1)), ('shape', (3, 1, 1, 1, 1, 1, 1)), ('shape', (7, 2)),
                          ('shape', (2, 2, 1, 1, 1, 1, 1)), ('shape', (8, 1)), 'full', 'rand'])
        if isinstance(st9, tuple) and sum(st9[1]) != 9:
            st9 = ('shape', (3, 1, 1, 1, 1, 1, 1))
        return a, build7(a, 1, (9, 2, 2, 2, 2, 2, 2), [], [st9] + [cls_style(2, 0.93) for _ in range(6)]), 1
    if kind == 'L21b':
        a = rng.choice([2, 3, 3])
        st4 = rng.choice(['same', 'same', ('shape', (2, 2)), 'rand'])
        return a, build7(a, 1, (7, 4, 2, 2, 2, 2, 2), [], ['full', st4] + [cls_style(2, 0.93) for _ in range(5)]), 1
    if kind == 'L21c':
        a = rng.choice([3, 3, 4])
        outside = [(2,)] if rng.random() < 0.85 else [(1, 1)]
        return a, build7(a, 2, (7, 2, 2, 2, 2, 2, 2), outside, ['full'] + [cls_style(2, 0.93) for _ in range(6)]), 2
    if kind == 'L21d':
        a = rng.choice([3, 3, 4])
        outside = [(7,)] if rng.random() < 0.85 else [(1,) * 7]
        return a, build7(a, 2, (2,) * 7, outside, [cls_style(2, 0.93) for _ in range(7)]), 2
    if kind == 'L21x':
        a = rng.choice([2, 3, 3, 4])
        r = rng.random()
        if r < 0.3:
            G = (8, 3, 2, 2, 2, 2, 2)
        elif r < 0.6:
            G = (7, 3, 3, 2, 2, 2, 2)
        else:
            G = rng.choice([g for g in parts(21, 7) if g[0] >= 7])
        return a, build7(a, 1, G, [], ['full'] + [cls_style(s, 0.9) for s in G[1:]]), 1
    if kind == 'ns7':
        a = rng.choice([1, 1, 2, 2])
        G = rng.choice(NS_L1) if rng.random() < 0.6 else rng.choice(NS_ALL21)
        return a, build7(a, 1, G, []), 1
    if kind == 'ns7out':
        a = rng.choice([2, 2, 3])
        if rng.random() < 0.6:
            G, outside = rng.choice(NS_L2)
        else:
            g = rng.randint(14, 20)
            G = rng.choice([x for x in parts(g, 7) if min(x) >= 2])
            outside = rand_outside(21 - g)
        return a, build7(a, 2, G, outside), 2
    if kind == 'single':
        a = rng.choice([1, 2, 2, 3])
        r = rng.random()
        if r < 0.45 or a == 1:
            G = rng.choice(SG_L1) if rng.random() < 0.7 else rng.choice([x for x in parts(21, 7) if min(x) == 1])
            return a, build7(a, 1, G, []), 1
        if r < 0.75:
            G, outside = rng.choice(SG_L2)
        else:
            g = rng.randint(7, 20)
            G = rng.choice([x for x in parts(g, 7) if min(x) == 1])
            outside = rand_outside(21 - g)
        return a, build7(a, 2, G, outside), 2
    a = rng.choice([1, 2, 3])
    return a, subtree(21, a, 'rand'), 0


def gen5(b, digs7, l):
    """digits modulo 5^b for the 21 elements, given their digits of 7 and the level l of the built structure"""
    m = 21
    if b == 0:
        return [()] * m
    style = rng.choices(['const', 'heavy', 'heavyaligned', 'byclass', 'skew', 'rich', 'blocks'], [8, 7, 9, 12, 18, 28, 28])[0]
    key = [d[:max(l, 1)] for d in digs7]
    classes = defaultdict(list)
    for j, k in enumerate(key):
        classes[k].append(j)
    style = rng.choice(['heavy', 'heavyaligned', 'heavyaligned'])
    r0 = rng.randrange(5)
    others = [x for x in range(5) if x != r0]
    first = [r0] * m
    if style == 'heavy':
        for j, x in zip(rng.sample(range(m), 4), others):
            first[j] = x
    elif style == 'heavyaligned':
        big = max(classes.values(), key=len)
        if len(big) >= 4:
            for j, x in zip(rng.sample(big, 4), others):
                first[j] = x
    elif style == 'byclass':
        for k, js in classes.items():
            x = rng.randrange(5)
            for j in js:
                first[j] = x
    elif style == 'skew':
        w = [rng.choice([1, 1, 2, 5, 10]) for _ in range(5)]
        first = rng.choices(range(5), w, k=m)
    elif style == 'blocks':
        # every class modulo 7^l is filled with blocks of residues modulo 5: a fixed set A of two residues, its
        # complement, a pair of equal residues, all five residues: many equal slices at a root of order 5
        A = rng.sample(range(5), 2)
        Ac = [x for x in range(5) if x not in A]
        for k, js in classes.items():
            js = js[:]
            rng.shuffle(js)
            s_ = len(js)
            pos = 0
            while pos < s_:
                left = s_ - pos
                opts = []
                if left >= 2:
                    opts += ['A', 'eq']
                if left >= 3:
                    opts += ['Ac', 'Ac']
                if left >= 5:
                    opts += ['all']
                if left == 1:
                    opts = ['one']
                o = rng.choice(opts)
                if o == 'A':
                    blk = A
                elif o == 'Ac':
                    blk = Ac
                elif o == 'eq':
                    x = rng.randrange(5)
                    blk = [x, x]
                elif o == 'all':
                    blk = list(range(5))
                else:
                    blk = [rng.choice(A + Ac)]
                for x in blk:
                    first[js[pos]] = x
                    pos += 1
    elif style == 'rich':
        has_single = any(len(js) == 1 for js in classes.values())
        for k, js in classes.items():
            s = len(js)
            js = js[:]
            rng.shuffle(js)
            if s == 1:
                continue
            extra = 1 if has_single else 2  # the elements beside T: one single element, or a subclass of two at r0
            tot = s + extra
            if s == 2:
                x = r0 if rng.random() < 0.6 else rng.randrange(5)
                for j in js:
                    first[j] = x
            elif tot % 2 == 0 and tot >= 10:
                for t, x in enumerate(others):
                    first[js[2 * t]] = x
                    first[js[2 * t + 1]] = x
            elif tot % 2 == 1 and s >= 4:
                for t, x in enumerate(others):
                    first[js[t]] = x
            else:
                # pairs of equal residues
                for t in range(0, s - 1, 2):
                    x = rng.randrange(5)
                    first[js[t]] = x
                    first[js[t + 1]] = x
        if rng.random() < 0.25:
            first[rng.randrange(m)] = rng.randrange(5)
    out = []
    if b == 1:
        return [(x,) for x in first]
    # deeper digits of 5: mostly constant, sometimes two values, sometimes a full split of one class
    r = rng.random()
    if r < 0.6:
        tail = tuple(rng.randrange(5) for _ in range(b - 1))
        return [(x,) + tail for x in first]
    if r < 0.8:
        tails = [tuple(rng.randrange(5) for _ in range(b - 1)) for _ in range(2)]
        return [(x,) + rng.choice(tails) for x in first]
    byfirst = defaultdict(list)
    for j, x in enumerate(first):
        byfirst[x].append(j)
    res = [None] * m
    for x, js in byfirst.items():
        sub = subtree(len(js), b - 1, rng.choice(['same', 'rand', 'full']), 5)
        for j, t in zip(js, sub):
            res[j] = (x,) + t
    return res


def genq(q, a, kind):
    m = 21
    if kind == 'single':
        big = {11: 11, 13: 9, 17: 5, 19: 3}[q]
        shape = (big,) + (1,) * (q - 1)
        st = 'full' if (a >= 2 and big >= q and rng.random() < 0.8) else 'same'
        digs = rng.sample(range(q), q)
        out = []
        for dg, s in zip(digs, shape):
            out += [(dg,) + t for t in subtree(s, a - 1, st if s == big else 'same', q)]
        rng.shuffle(out)
        return out
    if kind == 'full':
        shape = rng.choice(list(parts(m, q)))
        return subtree(m, a, ('shape', shape), q)
    return subtree(m, a, 'rand', q)


def crt_setup(mods):
    n = 1
    for M in mods:
        n *= M
    es = []
    for M in mods:
        c = n // M
        es.append(c * pow(c, -1, M) % n)
    return n, es


def val(digs, p):
    return sum(d * p ** k for k, d in enumerate(digs))


KINDS = ['L21a', 'L21b', 'L21c', 'L21d', 'L21x', 'ns7', 'ns7out', 'single', 'rand', 'q11']
WEIGHTS = [10, 10, 9, 9, 8, 14, 14, 16, 5, 5]
if only:
    WEIGHTS = [w if k in only else 0 for k, w in zip(KINDS, WEIGHTS)]


def make():
    kind = rng.choices(KINDS, WEIGHTS)[0]
    if kind == 'q11':
        # two live levels of 11, or the single structures at 11, 13 (17, 19) beside 5 and 7
        r = rng.random()
        if r < 0.5:
            comps = [(11, 2, genq(11, 2, rng.choice(['single', 'single', 'full', 'rand'])))]
            if rng.random() < 0.7:
                comps.append((5, 1, gen5(1, [()] * 21, 0)))
            if rng.random() < 0.5:
                comps.append((7, 1, subtree(21, 1, rng.choice(['rand', 'full']))))
        else:
            comps = [(5, 1, None), (7, 1, None)]
            a7, d7, l = gen7(rng.choice(['single', 'ns7']))
            d7 = [d[:1] for d in d7]
            comps = [(7, 1, d7), (5, 1, gen5(1, d7, 1))]
            for q in rng.sample([11, 13, 17, 19], rng.randint(1, 2)):
                comps.append((q, 1, genq(q, 1, rng.choice(['single', 'single', 'full', 'rand']))))
    else:
        a7, d7, l = gen7(kind)
        b5 = rng.choices([0, 1, 2], [15, 65, 20])[0]
        if a7 >= 4:
            b5 = min(b5, 1)
        comps = [(7, a7, d7)]
        if b5:
            comps.append((5, b5, gen5(b5, d7, l)))
        if rng.random() < 0.08 and a7 <= 2:
            q = rng.choice([11, 13])
            comps.append((q, 1, genq(q, 1, rng.choice(['single', 'full', 'rand']))))
    mods = [p ** a for p, a, _ in comps]
    n, es = crt_setup(mods)
    B = []
    for j in range(21):
        B.append(sum(val(d[j], p) * e for (p, a, d), e in zip(comps, es)) % n)
    return kind, n, B


# ---------- the analysis and the assertions
stats = Counter()
bykind = Counter()
mx = {}


def note(name, value, info):
    if name not in mx or value > mx[name][0]:
        mx[name] = (value, info)


def l21_structure(B, l, fgs):
    if len(fgs) != 1:
        return None
    sizes, mem = fgs[0]
    R = 21 - len(mem)
    outside = [B[j] % 7 ** l for j in range(21) if j not in mem]
    if sizes == (9, 2, 2, 2, 2, 2, 2) and R == 0:
        return 'a'
    if sizes == (7, 4, 2, 2, 2, 2, 2) and R == 0:
        return 'b'
    if sizes == (7, 2, 2, 2, 2, 2, 2) and R == 2 and len(set(outside)) == 1:
        return 'c'
    if sizes == (2,) * 7 and R == 7 and len(set(outside)) == 1:
        return 'd'
    return None


def analyse(kind, n, B):
    assert len(B) == 21 and n % 2 == 1 and n % 3 != 0
    S = Signings(B, n)
    B = S.B
    ds = [d for d in divisors(n) if d > 1]
    bad = {d: S.bad_at(d) for d in ds}
    fac = dict(factor(n))
    live = {p: [i for i in range(1, a + 1) if full_groups(B, p, i)] for p, a in fac.items()}
    facd = {d: factor(d) for d in ds}

    def all_live(e):
        return all(i in live[p] for p, i in facd[e])

    c2 = lambda arr: 2 * int(arr.size)
    NB = union(list(bad.values()))
    Nq = {}
    for q in fac:
        Nq[q] = union([bad[e] for e in ds if max(p for p, _ in facd[e]) == q and all_live(e)])
    assert union(list(Nq.values())).size == NB.size, ("N(B) is not the union of the N_q", n, B)
    assert set(q for q in Nq if Nq[q].size) <= {5, 7, 11, 13, 17, 19}
    assert c2(NB) <= 62838, (c2(NB), n, B)
    note('N', c2(NB), (kind, n))
    # (B5)
    if 5 in fac:
        pure = {i: bad[5 ** i] for i in range(1, fac[5] + 1)}
        ne = [i for i in pure if pure[i].size]
        assert len(ne) <= 1, ("two levels of 5 with signings", n, B)
        heavy5 = False
        for i in pure:
            fg = full_groups(B, 5, i)
            if not fg:
                assert pure[i].size == 0, ("pure signing at a level of 5 that is not live", n, B)
                continue
            R = 21 - sum(len(mem) for _, mem in fg)
            bd = tool1_bound([s for s, _ in fg], R)
            assert c2(pure[i]) <= bd, ("Tool 1", c2(pure[i]), bd, n, B)
            if any(s == (17, 1, 1, 1, 1) for s, _ in fg):
                heavy5 = True
        assert c2(Nq[5]) == c2(union(list(pure.values())))
        if heavy5:
            assert c2(Nq[5]) == 48620, (c2(Nq[5]), n, B)
            stats['heavy at 5'] += 1
        else:
            assert c2(Nq[5]) <= 38610, (c2(Nq[5]), n, B)
            note('N5 not heavy', c2(Nq[5]), (kind, n))
        if len(live[5]) >= 2:
            stats['two live levels of 5'] += 1
    # (B7), Tool 2'', Lemma L21
    if 7 in fac and live[7]:
        b5 = fac.get(5, 0)
        L = {}
        for l in live[7]:
            L[l] = union([bad[7 ** l * 5 ** k] for k in range(0, b5 + 1)])
            fgs = full_groups(B, 7, l)
            if len(fgs) >= 2:
                stats['levels of 7 with two or three full groups'] += 1
            for sizes, mem in fgs:
                R = 21 - len(mem)
                bd = T7.bound(sizes, R)
                assert c2(L[l]) <= bd, ("Tool 2'' at 7", c2(L[l]), bd, sizes, R, l, n, B)
                if 1 not in sizes:
                    stats['a full group of 7 without a single element (any live level)'] += 1
                    if bd:
                        note('ratio no single', c2(L[l]) / bd, (c2(L[l]), bd, sizes, R, n))
                    if c2(L[l]) == bd and bd:
                        stats['no single: bound met: %s R=%d: %d' % (sizes, R, bd)] += 1
                    extra = c2(L[l]) - c2(bad[7 ** l])
                    if extra:
                        stats['no single: signings at 7^l*5^k not bad at 7^l'] += 1
                        note('no single: extra at 5^k', extra, (sizes, R, n))
                else:
                    if bd:
                        note('ratio single', c2(L[l]) / bd, (c2(L[l]), bd, sizes, R, n))
                    extra = c2(L[l]) - c2(bad[7 ** l])
                    if extra:
                        stats['single: signings at 7^l*5^k not bad at 7^l'] += 1
                        note('single: extra at 5^k', extra, (sizes, R, n))
        l = live[7][0]
        fgs = full_groups(B, 7, l)
        which = l21_structure(B, l, fgs)
        upper = [lp for lp in live[7][1:] if L[lp].size]
        if len(live[7]) >= 2:
            stats['two or more live levels of 7'] += 1
        if len(live[7]) >= 3:
            stats['three or more live levels of 7'] += 1
        if which and len(live[7]) >= 2:
            stats['one of the four structures with a live upper level: %s' % which] += 1
        if upper:
            assert which is not None, ("signings at an upper level of 7 under another structure", fgs, n, B)
            assert len(upper) == 1, ("two upper levels of 7 with signings", n, B)
            lim = {'a': 384, 'b': 384, 'c': 256, 'd': 256}[which]
            v = c2(L[upper[0]])
            assert v <= lim, ("Lemma L21", which, v, lim, n, B)
            stats['upper level of 7 with signings, structure %s' % which] += 1
            note('upper level, structure %s' % which, v, (n,))
        elif len(live[7]) >= 2:
            sz = fgs[0][0]
            if sz in ((8, 3, 2, 2, 2, 2, 2), (7, 3, 3, 2, 2, 2, 2)):
                stats['live upper level under (8,3,2^5) or (7,3,3,2^4), no signing'] += 1
        if 5 in fac and heavy5 and len(fgs) == 1 and 1 in fgs[0][0] and len(fgs[0][1]) == 21:
            stats['LEAD: heavy at 5, one full group of 7 with a single element and all of B'] += 1
            assert c2(Nq[7]) == c2(bad[7 ** l]), ('the lead fails', fgs[0][0], n, B)
            if fgs[0][0] not in ((15, 1, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1)):
                note('LEAD: N7 for another shape', c2(Nq[7]), (fgs[0][0], n))
            if fgs[0][0] == (11, 5, 1, 1, 1, 1, 1):
                stats['LEAD: of them (11,5,1^5)'] += 1
        if 5 in fac and heavy5 and not any(s == (15, 1, 1, 1, 1, 1, 1) or s == (13, 3, 1, 1, 1, 1, 1) for s, _ in fgs):
            stats['LEAD: heavy at 5, not heavy at 7, not (13,3,1^5)'] += 1
            assert c2(Nq[7]) <= 9240, ('the lead fails: above 9240', c2(Nq[7]), fgs, n, B)
            note('LEAD: N7, heavy at 5, another structure of 7', c2(Nq[7]), (fgs[0][0], 21 - len(fgs[0][1]), n))
        heavy7 = any(s == (15, 1, 1, 1, 1, 1, 1) for s, _ in fgs)
        s133 = any(s == (13, 3, 1, 1, 1, 1, 1) for s, _ in fgs)
        v7 = c2(Nq[7])
        assert v7 <= c2(union(list(L.values())))
        assert v7 <= 13006, (v7, n, B)
        if heavy7:
            stats['heavy at 7'] += 1
            note('N7 heavy at 7', v7, (kind, n))
        else:
            assert v7 <= 10398, (v7, n, B)
            if s133:
                stats['first live level of 7 is ((13,3,1^5); 0)'] += 1
                note('N7 at ((13,3,1^5); 0)', v7, (kind, n, heavy5 if 5 in fac else None))
            else:
                assert v7 <= 9320, (v7, fgs[0][0], n, B)
                note('N7 not heavy, not (13,3,1^5)', v7, (kind, n, fgs[0][0], 21 - len(fgs[0][1])))
    elif 7 in fac:
        assert Nq[7].size == 0
    # (B11) to (B19)
    for q in (11, 13, 17, 19):
        if q not in fac:
            continue
        cof = n // q ** fac[q]
        for a in live[q]:
            La = union([bad[q ** a * e] for e in divisors(cof)])
            fgs = full_groups(B, q, a)
            assert len(fgs) == 1 and 1 in fgs[0][0], (q, fgs)
            sizes, mem = fgs[0]
            bd = TQ[q].bound(sizes, 21 - len(mem))
            assert c2(La) <= bd, ("Tool 2'' at", q, c2(La), bd, sizes, n, B)
            stats['live levels of %d met' % q] += 1
            note('ratio at %d' % q, c2(La) / bd if bd else 0, (c2(La), bd, sizes, 21 - len(mem), n))
        assert c2(Nq[q]) <= TOPQ[q], (q, c2(Nq[q]), n, B)
        note('N_%d' % q, c2(Nq[q]), (n,))
        if q == 11 and len(live[11]) >= 2:
            stats['two live levels of 11'] += 1
            a2 = live[11][1]
            second = union([bad[e] for e in ds if dict(facd[e]).get(11) == a2])
            assert second.size == 0, ("signing at the second live level of 11", n, B)
    bykind[kind] += 1


if seed == 0:
    # the counter on the brief's multiset reduced to the modulus without 3: the author's text has 62692
    PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
           3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
    t0 = time.time()
    n = 4849845 // 3
    S = Signings(PIC, n)
    least = Counter()
    tot = set()
    for d in divisors(n):
        if d == 1:
            continue
        arr = S.bad_at(d)
        new = set(int(k) for k in arr) - tot
        if new:
            least[d] = 2 * len(new)
        tot |= new
    print("the brief's multiset modulo %d: %d bad signings; by least divisor %s; seconds %.1f" % (n, 2 * len(tot), dict(least), time.time() - t0))
    analyse('pic', n, [b % n for b in PIC])
    print("the assertions hold on it; N by prime:", {k: v for k, v in mx.items()})
    sys.exit(0)

t0 = time.time()
count = 0
while time.time() - t0 < secs:
    kind, n, B = make()
    analyse(kind, n, B)
    count += 1
print("seed %d, %.0f s: multisets of twenty-one elements counted exactly (all signings, every divisor of the modulus, moduli prime to 3): %d" % (seed, time.time() - t0, count))
print("  by kind:", sorted(bykind.items()))
for k in sorted(stats):
    print("  %s: %d" % (k, stats[k]))
print("  the largest met:")
for k in sorted(mx):
    print("    %s: %s" % (k, mx[k]))
print("  ASSERTED in every multiset: N(B) = the union of the N_q(B), q in {5,...,19}; |N(B)| <= 62838; (B5): at most one level of 5 "
      "with a signing, none at a level that is not live, each level <= Tool 1 by its structure, |N_5| = 48620 if heavy at 5 and <= 38610 if not; "
      "Tool 2'' at 7: for EVERY live level l and EVERY full group G at it, |{bad at some 7^l*5^k}| <= phi(G)*W(R) (with (N7) for a group without a single element); "
      "Lemma L21: a live level above the first with signings only under the four structures (outside elements in one class), only one such level, "
      "at most 384, 384, 256, 256; (B7): |N_7| <= 13006, <= 10398 if not heavy at 7, <= 9320 if moreover the first live level is not ((13,3,1^5); 0); "
      "(B11) to (B19): one full group with a single element, each live level <= Tool 2'' by its structure, |N_q| <= 932, 254, 20, 6, no signing at a second live level of 11")
