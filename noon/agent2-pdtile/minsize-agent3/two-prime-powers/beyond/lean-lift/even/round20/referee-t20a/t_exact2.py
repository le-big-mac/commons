# Referee's exact tests of Lemma C20, Lemma L7', Lemma N20 on built and random multisets of twenty elements on moduli
# prime to 3 (there N'(B) = all bad signings outside F_0).  Counts by refcnt.bad_at (from the definition).
# usage: t_exact.py FAMILY SEED SECONDS
import sys, time, random
import numpy as np
from collections import Counter
from refcnt import bad_at, divisors, sums

fam, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
S = sums(20)
OUT0 = S != 0
HEAVY = {(4, 4, 4, 4, 4): (2050, 2178, 0), (6, 4, 4, 4, 2): (1920, 2048, 0), (6, 6, 4, 2, 2): (1800, 1928, 0),
         (8, 4, 4, 2, 2): (1792, 1920, 0), (8, 6, 2, 2, 2): (1680, 1808, 0), (10, 4, 2, 2, 2): (1680, 1904, 96),
         (12, 2, 2, 2, 2): (1584, 1842, 130)}


def factor(n):
    f, p = {}, 2
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    return f


def live_levels(B, p, amax):
    out = []
    for a in range(1, amax + 1):
        groups = {}
        for b in B:
            groups.setdefault(b % p ** (a - 1), set()).add(b % p ** a)
        if any(len(v) == p for v in groups.values()):
            out.append(a)
    return out


def one_group(B, p, amax):
    """(level, sorted sizes) if B is one full group at a level of p, else None"""
    for a in range(1, amax + 1):
        if len({b % p ** (a - 1) for b in B}) == 1:
            c = Counter(b % p ** a for b in B)
            if len(c) == p:
                return a, tuple(sorted(c.values(), reverse=True))
    return None


def crt(res, mods):
    x, n = 0, 1
    for r, m in zip(res, mods):
        while x % m != r:
            x += n
        n *= m
    return x


stats = Counter()
maxi = {}
fails = []


def note(key, val, B, n):
    if key not in maxi or val > maxi[key][0]:
        maxi[key] = (val, n, sorted(B))


def check(cond, what, B, n):
    stats["assert " + what.split(":")[0]] += 1
    if not cond:
        fails.append((what, n, sorted(B)))
        print("FAILURE:", what, n, sorted(B), flush=True)


def test(B, n, tag):
    f = factor(n)
    assert 3 not in f
    divs = [d for d in divisors(n) if d > 1]
    full = {d: bad_at(B, d) for d in divs}
    bad = {d: full[d] & OUT0 for d in divs}
    live = {p: live_levels(B, p, f[p]) for p in f}

    def is_live(d):
        return all(a in live[p] for p, a in factor(d).items())

    def union(ds):
        u = np.zeros(1 << 20, dtype=bool)
        for d in ds:
            u |= bad[d]
        return u

    lp = {d: max(factor(d)) for d in divs}
    NP = union(divs)
    nprime = int(NP.sum())
    N = {q: union([d for d in divs if is_live(d) and lp[d] == q]) for q in (5, 7, 11, 13, 17, 19)}
    cnt = {q: int(N[q].sum()) for q in N}
    allq = np.zeros(1 << 20, dtype=bool)
    for q in N:
        allq |= N[q]
    check((allq == NP).all(), "F2: N' is the union of the N_q", B, n)
    check(cnt[5] <= 2050 and cnt[7] <= 932 and cnt[11] <= 92 and cnt[13] <= 26 and cnt[17] <= 2 and cnt[19] == 0,
          "C20: prime by prime %s" % cnt, B, n)
    for q in cnt:
        note("N_%d outside F_0" % q, cnt[q], B, n)
    if 7 in f and live[7]:
        l = live[7][0]
        groups = {}
        for x in B:
            groups.setdefault(x % 7 ** (l - 1), Counter())[x % 7 ** l] += 1
        fulls = [g for g in groups.values() if len(g) == 7]
        if all(min(g.values()) >= 2 for g in fulls):
            check(cnt[7] <= 306, "C20 (7): no full group with a single element: at most 306, met %d" % cnt[7], B, n)
            note("N_7 outside F_0, no single element", cnt[7], B, n)
    # Lemma L7': no signing at all at d with 7^a || d, a live and above the first live level of 7
    if 7 in f and len(live[7]) >= 2:
        stats["two live levels of 7"] += 1
        for d in divs:
            a = factor(d).get(7, 0)
            if a in live[7] and a > live[7][0]:
                check(not full[d].any(), "L7': a signing bad at %d" % d, B, n)
    # (a): divisors prime to 5
    A = union([d for d in divs if d % 5])
    na = int(A.sum())
    kind = {q: union([d for d in divs if d % 5 and is_live(d) and lp[d] == q]) for q in (7, 11, 13, 17, 19)}
    kc = {q: int(kind[q].sum()) for q in kind}
    pure7 = union([d for d in divs if set(factor(d)) == {7}])
    np7 = int(pure7.sum())
    seven = one_group(B, 7, f.get(7, 0))
    check(na <= 128, "N20 (a): at most 128, met %d" % na, B, n)
    check(kc[7] <= 128 and kc[11] <= 20 and kc[13] <= 6 and kc[17] == 0 and kc[19] == 0, "N20 (a): kinds %s" % kc, B, n)
    check((np7 == 128) == (seven is not None and seven[1] == (4, 4, 4, 2, 2, 2, 2)), "N20 (a): 128 at powers of 7 exactly", B, n)
    check(np7 in (128, 120, 112) or np7 <= 70, "N20 (a): next values 120, 112: met %d" % np7, B, n)
    if kc[11] or kc[13]:
        check(np7 == 0, "N20 (a): a kind 11 or 13 excludes the powers of 7", B, n)
    if kc[11] and kc[13]:
        stats["CLAUSE FAILS: kinds 11 and 13 together"] += 1
        note("kinds 11 and 13 together: total (a)", na, B, n)
    note("(a)", na, B, n); note("kind 11", kc[11], B, n); note("kind 13", kc[13], B, n); note("pure 7", np7, B, n)
    # (b), (c)
    five = one_group(B, 5, f.get(5, 0))
    heavy = five is not None and five[1] in HEAVY
    check(nprime <= 2178, "N20: at most 2178, met %d" % nprime, B, n)
    check((nprime == 2178) == (heavy and five[1] == (4, 4, 4, 4, 4) and seven is not None and seven[1] == (4, 4, 4, 2, 2, 2, 2)),
          "N20: 2178 exactly if", B, n)
    check((cnt[5] > 1024) == heavy, "C20 (5): more than 1024 exactly for a heavy group", B, n)
    if heavy:
        stats["heavy"] += 1
        i, sizes = five
        pure, top, extra = HEAVY[sizes]
        check(int(bad[5 ** i].sum()) == pure, "C20 (5): the number of the heavy level is exact", B, n)
        ex = int((NP & ~bad[5 ** i] & ~A).sum())
        check(ex <= extra, "N20 (b): outside Pure_i and (a) at most %d, met %d" % (extra, ex), B, n)
        check(nprime <= top, "N20 (b): at most %d, met %d" % (top, nprime), B, n)
        note("N' heavy %s (bound %d)" % (sizes, top), nprime, B, n)
        note("extra heavy %s (bound %d)" % (sizes, extra), ex, B, n)
        # the cover of (b) as sets: N' minus Pure_i minus (a) lies in T(B, i) and T''
        T = OUT0.copy()
        codes = np.arange(1 << 20)
        classes = {}
        for j, x in enumerate(B):
            classes.setdefault(x % 5 ** i, []).append(j)
        for pos in classes.values():
            Bc = [B[j] for j in pos]
            Nc = np.zeros(1 << len(pos), dtype=bool)
            for d in divisors(n):
                Nc |= bad_at(Bc, d)
            r = np.zeros(1 << 20, dtype=np.int64)
            for t, j in enumerate(pos):
                r |= ((codes >> j) & 1) << t
            T &= Nc[r]
        T2 = np.zeros(1 << 20, dtype=bool)
        if sizes == (12, 2, 2, 2, 2):
            big = max(classes.values(), key=len)
            mk = sum(1 << j for j in big)
            T2[mk] = True; T2[((1 << 20) - 1) ^ mk] = True
        rest = NP & ~bad[5 ** i] & ~A
        check(not (rest & ~T & ~T2).any(), "N20 (b): the cover by Pure_i, (a), T(B,i), T'' as sets", B, n)
        nt = int(T.sum())
        check(nt <= {(10, 4, 2, 2, 2): 96, (12, 2, 2, 2, 2): 128}.get(sizes, 0), "N20 (b): |T(B,i)| met %d" % nt, B, n)
        note("T(B,i) heavy %s" % (sizes,), nt, B, n)
        if sizes == (12, 2, 2, 2, 2):
            note("T'' signings in N'", int((NP & T2).sum()), B, n)
            check(nprime <= 1840, "REFEREE's: (12,2,2,2,2) at most 1840, met %d" % nprime, B, n)
            if (NP & T2).any():
                check(na <= 112, "REFEREE's: T'' in N' leaves at most 112 in (a), met %d" % na, B, n)
    else:
        check(nprime <= 2076, "N20 (c): at most 2076, met %d" % nprime, B, n)
        check(nprime <= 2012, "REFEREE's (c'): at most 2012, met %d" % nprime, B, n)
        note("N' not heavy", nprime, B, n)
        note("N_5 not heavy", cnt[5], B, n)
    if not (five is not None and five[1] == (4, 4, 4, 4, 4)):
        check(nprime <= 2048, "REFEREE's: at most 2048 unless one full group (4,4,4,4,4), met %d" % nprime, B, n)
        note("N' not (4,4,4,4,4)", nprime, B, n)
    stats["multisets " + tag] += 1


# ---------- families ----------
def pat5(kind):
    """twenty residues modulo 125 (the 5-part)"""
    def lay(sizes):
        return [t for t, s in enumerate(sizes) for _ in range(s)]
    if kind == "heavy1":
        return lay(rng.choice(list(HEAVY)))
    if kind == "heavy1deep":
        sizes = rng.choice([(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (8, 6, 2, 2, 2), (8, 4, 4, 2, 2)])
        deep = {12: rng.choice([(4, 2, 2, 2, 2), (4, 2, 2, 2, 2), (2, 2, 2, 2, 2), (6, 2, 2, 1, 1)]), 10: rng.choice([(2, 2, 2, 2, 2), (2, 2, 2, 2, 2), (4, 2, 2, 1, 1), (6, 1, 1, 1, 1)]),
                8: rng.choice([(4, 1, 1, 1, 1), (2, 2, 2, 1, 1)])}[sizes[0]]
        res = lay(sizes)
        return [5 * t if j >= sizes[0] else 5 * lay(deep)[j] if len(lay(deep)) > j else 0 for j, t in enumerate(res)][:0] or \
               [(0 + 5 * lay(deep)[j]) if j < sizes[0] and j < len(lay(deep)) else res[j] for j in range(20)]
    if kind == "heavy2":
        return [1 + 5 * t for t in lay(rng.choice(list(HEAVY)))]
    if kind == "mid":  # a full group and R others at level 2
        sizes, R = rng.choice([((4, 4, 4, 4, 2), 2), ((4, 4, 4, 4, 2), 2), ((6, 4, 4, 2, 2), 2), ((6, 6, 2, 2, 2), 2), ((8, 4, 2, 2, 2), 2),
                               ((10, 2, 2, 2, 2), 2), ((4, 4, 4, 2, 2), 4), ((2, 2, 2, 2, 2), 10), ((11, 1, 1, 1, 1), 5),
                               ((9, 3, 1, 1, 1), 5), ((3, 3, 3, 3, 3), 5), ((4, 4, 4, 4, 3), 1), ((5, 5, 3, 3, 3), 1)])
        res = [5 * t for t in lay(sizes)]
        if R == 5:
            res += [1 + 5 * t for t in range(5)]
        else:
            res += [1] * R
        if sizes[0] >= 10 or R == 10:  # a deeper level in the class of ten
            idx = list(range(10)) if sizes[0] >= 10 else list(range(10, 20))
            for j, t in zip(idx, lay((2, 2, 2, 2, 2))):
                res[j] += 25 * t
        return res
    if kind == "rand":
        pal = rng.sample(range(25), rng.choice([3, 5, 6, 8]))
        return [rng.choice(pal) for _ in range(20)]
    raise ValueError(kind)


def pat7(kind):
    """twenty residues modulo 49"""
    def lay(sizes):
        return [t for t, s in enumerate(sizes) for _ in range(s)]
    if kind == "even":
        return lay(rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)]))
    if kind == "tool":
        return lay(rng.choice([(11, 4, 1, 1, 1, 1, 1), (14, 1, 1, 1, 1, 1, 1), (9, 6, 1, 1, 1, 1, 1), (9, 4, 3, 1, 1, 1, 1), (12, 3, 1, 1, 1, 1, 1),
                               (5, 5, 2, 2, 2, 2, 2), (10, 5, 1, 1, 1, 1, 1), (8, 7, 1, 1, 1, 1, 1)]))
    if kind == "two":  # two levels of 7, or two groups
        k = rng.choice(["8", "73", "72", "groups", "groups2"])
        if k == "8":
            return [7 * t for t in lay((2, 1, 1, 1, 1, 1, 1))] + [t for t in range(1, 7) for _ in range(2)]
        if k == "73":
            return [7 * t for t in range(7)] + [1, 1, 1] + [t for t in range(2, 7) for _ in range(2)]
        if k == "72":
            return [7 * t for t in range(7)] + [t for t in range(1, 7) for _ in range(2)] + [rng.choice([0, 1, 8, 15])]
        if k == "groups":
            return [7 * t for t in lay(rng.choice([(7, 1, 1, 1, 1, 1, 1), (5, 3, 1, 1, 1, 1, 1), (3, 3, 3, 1, 1, 1, 1)]))] + [1 + 7 * t for t in range(7)]
        return [7 * t for t in lay((2, 2, 2, 2, 2, 2, 2))] + [1 + 7 * t for t in range(6)]
    if kind == "rand":
        pal = rng.sample(range(49), rng.choice([2, 4, 7, 9]))
        return [rng.choice(pal) for _ in range(20)]
    raise ValueError(kind)


def gen_57():
    k5 = rng.choice(["heavy1", "heavy1deep", "heavy1deep", "heavy2", "mid", "mid", "rand"])
    k7 = rng.choice(["even", "even", "tool", "two", "rand"])
    a, b = pat5(k5), pat7(k7)
    rng.shuffle(b)
    m5 = 125 if max(a) >= 25 else 25 if max(a) >= 5 else 5
    m7 = 49 if max(b) >= 7 else 7
    return [crt((x % m5, y % m7), (m5, m7)) for x, y in zip(a, b)], m5 * m7, k5 + "/" + k7


def gen_tool7():
    # a full group of 7 with single elements congruent modulo 5 (or 25) and classes built against the single element
    sizes = rng.choice([(11, 4), (14,), (9, 6), (9, 4, 3), (12, 3), (10, 5), (8, 7), (7, 5, 4), (6, 5, 5), (13, 2), (10, 4, 2)])
    B = []
    m5 = rng.choice([5, 5, 25])
    for t, r in enumerate(sizes):
        if r == 4 and rng.random() < .8:
            res = [1, 2, 3, 4]
        elif rng.random() < .5:
            res = [0] * (r - 4) + [1, 2, 3, 4] if r > 4 else [rng.randrange(5) for _ in range(r)]
        else:
            pal = rng.choice([[0], [0, 1], [0, 1, 2, 3, 4], [0, 0, 0, 1, 2, 3, 4]])
            res = [rng.choice(pal) for _ in range(r)]
        if m5 == 25:
            res = [5 * x for x in res]
        B += [crt((x, t + 1), (m5, 7)) for x in res]
    for t in range(len(sizes) + 1, 8):
        B.append(crt((0, t % 7), (m5, 7)))
    while len(B) < 20:
        B.append(rng.choice(B))
    return B[:20], m5 * 7, "tool7"


def gen_q():
    # a full group at 11, 13, 17 or 19 with single elements congruent modulo 7 and 5; the classes built against them
    q = rng.choice([11, 11, 13, 13, 17, 19])
    cands = {11: [(10,), (6, 5), (8, 3), (6, 3, 3), (6, 3), (6,), (8,), (3,), (), (7, 4), (5, 4, 3), (4, 3, 3, 3)],
             13: [(8,), (6, 3), (6,), (), (5, 4), (4, 3, 3), (4,)], 17: [(4,), (3,), (2, 2), ()], 19: [(2,), ()]}[q]
    sizes = rng.choice(cands)
    other = rng.choice([[7], [7], [5], [5, 7]])
    mods = other + [q]

    def res_for(r, p):
        k = rng.random()
        if k < .45:   # zeros and one each of the other classes: with the single element a full group of p
            z = r - (p - 1)
            return ([0] * z + list(range(1, p))) if z >= 0 else [rng.randrange(p) for _ in range(r)]
        if k < .6 and r >= 2 * (p - 1):
            return [0] * (r - 2 * (p - 1)) + list(range(1, p)) * 2
        if k < .8:
            return [0] * r
        return [rng.choice([0, 0, 1, 2]) for _ in range(r)]

    B = []
    for t, r in enumerate(sizes):
        cols = [res_for(r, p) for p in other]
        for c in cols:
            rng.shuffle(c)
        B += [crt(tuple(c[j] for c in cols) + (t + 1,), mods) for j in range(r)]
    for t in range(len(sizes) + 1, q + 1):
        B.append(crt(tuple(0 for _ in other) + (t % q,), mods))
    R = 20 - len(B)
    if R < 0:
        return None
    if R:
        cols = [res_for(R, p) for p in other]
        B += [crt(tuple(c[j] for c in cols) + (rng.choice([0, 1]) + q * 0,), mods) for j in range(R)]
    n = 1
    for m in mods:
        n *= m
    return B, n, "q%d" % q


def gen_both():
    # the referee's multiset on Z_1001 with both kinds, and neighbours of it
    base = [0, 0, 133, 140, 143, 280, 286, 420, 427, 429, 567, 572, 707, 714, 715, 847, 854, 858, 924, 994]
    B = list(base)
    for _ in range(rng.choice([0, 0, 1, 2])):
        B[rng.randrange(20)] = rng.choice(base + [77, 91, 143, 7, 11, 13])
    return B, 1001, "both"


def gen_ns7():
    # one full group of 7 without a single element; residues of 5 by pattern
    sizes, R = rng.choice([((5, 5, 2, 2, 2, 2, 2), 0), ((5, 5, 2, 2, 2, 2, 2), 0), ((8, 2, 2, 2, 2, 2, 2), 0), ((7, 3, 2, 2, 2, 2, 2), 0),
                           ((5, 3, 2, 2, 2, 2, 2), 2), ((3, 3, 2, 2, 2, 2, 2), 4), ((4, 4, 3, 3, 2, 2, 2), 0), ((7, 2, 2, 2, 2, 2, 2), 1),
                           ((5, 2, 2, 2, 2, 2, 2), 3), ((6, 3, 3, 2, 2, 2, 2), 0), ((2, 2, 2, 2, 2, 2, 2), 6), ((5, 4, 3, 2, 2, 2, 2), 0)])
    m5 = rng.choice([5, 5, 25])
    B = []
    for t, r in enumerate(sizes):
        k = rng.random()
        if r == 5 and k < .6:
            res = rng.choice([[0, 1, 2, 3, 4], [0, 0, 0, 1, 2], [0, 0, 1, 2, 3], [1, 2, 3, 4, 0]])
        elif r == 2 and k < .7:
            res = [0, 0]
        elif r == 3 and k < .6:
            res = rng.choice([[1, 2, 3], [0, 0, 0], [2, 3, 4]])
        elif r == 8 and k < .6:
            res = rng.choice([[0, 0, 1, 1, 2, 2, 3, 3], [1, 1, 2, 2, 3, 3, 4, 4], [0] * 8])
        elif r == 7 and k < .6:
            res = rng.choice([[0, 0, 0, 1, 2, 3, 4], [1, 1, 2, 2, 3, 3, 4], [0] * 7])
        else:
            res = [rng.choice([0, 0, 1, 2, 3, 4]) for _ in range(r)]
        B += [crt((x * (m5 // 5) if rng.random() < .5 else x, t), (m5, 7)) for x in res]
    for _ in range(R):
        B.append(crt((rng.randrange(5), 0), (m5, 7)) + 7 * m5 * 0)
    n = m5 * 7
    if R:  # the others in another class modulo 7: use Z_(m5*49), the group in the class 0 modulo 7
        n = m5 * 49
        B = [crt((x % m5, 7 * (x % 7)), (m5, 49)) for x in B[:20 - R]] + [crt((rng.choice([0, 0, 1]), 1), (m5, 49)) for _ in range(R)]
    return B, n, "ns7"


def gen_tpp():
    # (12,2,2,2,2) at 5 with the class of twelve as six pairs of classes modulo 7 and the eight others in the seventh
    # class (the set T''), the class of twelve with or without a structure at the next level of 5; and neighbours
    deep = rng.choice([[0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 12, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 0]])
    rng.shuffle(deep)
    B = [crt((5 * deep[j], 1 + j // 2), (25, 7)) for j in range(12)]
    B += [crt((t, 0), (25, 7)) for t in (1, 1, 2, 2, 3, 3, 4, 4)]
    for _ in range(rng.choice([0, 0, 0, 1])):
        j = rng.randrange(20)
        B[j] = crt((B[j] % 25, rng.randrange(7)), (25, 7))
    return B, 175, "tpp"


def gen_top():
    # the structures that should give the largest values: a heavy list at 5, (4,4,4,2,2,2,2) at 7, the large class deep
    sizes = rng.choice([(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (4, 4, 4, 4, 4), (6, 4, 4, 4, 2)])
    seven = rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)])
    r5 = [t for t, s in enumerate(sizes) for _ in range(s)]
    deep = {10: [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 12: [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]}.get(sizes[0], [])
    r5 = [x + 5 * (deep[j] if j < len(deep) else 0) for j, x in enumerate(r5)]
    r7 = [t for t, s in enumerate(seven) for _ in range(s)]
    rng.shuffle(r7)
    return [crt((x, y), (25, 7)) for x, y in zip(r5, r7)], 175, "top"


gens = {"tpp": gen_tpp, "top": gen_top, "ns7": gen_ns7, "57": gen_57, "tool7": gen_tool7, "q": gen_q, "both": gen_both}
order = fam.split("+")
t0 = time.time()
k = 0
while time.time() - t0 < secs:
    g = gens[order[k % len(order)]]()
    k += 1
    if g is None:
        continue
    B, n, tag = g
    assert len(B) == 20
    test(B, n, tag)
print("family %s seed %d: %d multisets in %.0f seconds; failures: %d" % (fam, seed, sum(v for kk, v in stats.items() if kk.startswith("multisets")), time.time() - t0, len(fails)))
for kk in sorted(stats):
    print("  ", kk, stats[kk])
for kk in sorted(maxi):
    print("   largest", kk, ":", maxi[kk][0], "on Z_%d" % maxi[kk][1], maxi[kk][2])
for x in fails[:40]:
    print("FAILED:", x)
