# Referee's tests of the statements outside the setting M against exact counts (cnt19.py), structures read from the multiset.
# usage: test19.py SEED SECONDS KINDS   (KINDS: letters among r a b c d e)
import sys, time, random, json
import numpy as np
from math import comb
from collections import Counter
import cnt19 as C
import mytab as T

SEED, SECONDS, KINDS = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(SEED)
PR = [3, 5, 7, 11, 13, 17, 19]


# ------------------------------------------------------------------ structure, read from the multiset
def classes(A, idxs, mod):
    cl = {}
    for i in idxs:
        cl.setdefault(A[i] % mod, []).append(i)
    return cl


def level_info(A, p, i):
    """full groups at level i of p (each: list of subclasses, a subclass = list of indices), and the other elements"""
    full, others = [], []
    for grp in classes(A, range(len(A)), p ** (i - 1)).values():
        sub = list(classes(A, grp, p ** i).values())
        if len(sub) == p:
            full.append(sub)
        else:
            others.extend(grp)
    return full, others


def live_levels(A, p, a):
    return [i for i in range(1, a + 1) if level_info(A, p, i)[0]]


def split3(A, a3):
    for j in range(1, a3 + 1):
        cl = classes(A, range(len(A)), 3 ** j)
        if len(cl) > 1:
            cs = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in cs), cs
    return None, (len(A),), [list(range(len(A)))]


def heavy(A, p, a, big):
    for i in range(1, a + 1):
        if len(classes(A, range(len(A)), p ** (i - 1))) == 1:
            cl = classes(A, range(len(A)), p ** i)
            sz = sorted((len(c) for c in cl.values()), reverse=True)
            if sz == [big] + [1] * (p - 1):
                return i
    return None


def sizes_of(group):
    return tuple(sorted((len(s) for s in group), reverse=True))


def pure5_bound(A, i, nonzero):
    full, others = level_info(A, 5, i)
    return T.pure5_value([sizes_of(g) for g in full], len(others), nonzero)


def tool_bound(A, q, i, eighteen=False):
    """the second tool's number for level i of q: the least over the full groups taken as G"""
    full, others = level_info(A, q, i)
    best = None
    for g in full:
        sz = sizes_of(g)
        R = len(A) - sum(sz)
        v = T.tool_bound(q, len(A), sz, R, eighteen=eighteen)
        best = v if best is None else min(best, v)
    return best


# ------------------------------------------------------------------ generator
def random_shape(k, p, style):
    t = p if (k >= p and rng.random() < 0.7) else rng.randint(2, min(p, k))
    if style == "big":
        small = [rng.choice([1, 1, 1, 2, 3]) for _ in range(t - 1)]
    elif style == "pairs":
        small = [rng.choice([2, 2, 2, 3, 4]) for _ in range(t - 1)]
    elif style == "even":
        small = [rng.choice([2, 2, 4, 4, 6]) for _ in range(t - 1)]
    else:
        small = [rng.randint(1, max(1, k // t + 1)) for _ in range(t - 1)]
    while sum(small) > k - 1:
        j = max(range(len(small)), key=lambda x: small[x])
        if small[j] == 1:
            small.pop()
            if not small:
                return (k,)
        else:
            small[j] -= 1
    return tuple([k - sum(small)] + small)


def gen_prime(p, a, order, forced, style, others_skip=False):
    """residues modulo p^a for the elements in `order`; forced: list of shapes ('skip' or a tuple) for the successive
    levels, each applied to the first (largest) part of the one before; afterwards random shapes"""
    res = {e: 0 for e in order}

    def rec(cls, level, forced):
        if level > a:
            return
        if len(cls) < 2:
            dg = rng.randrange(p)
            res[cls[0]] += dg * p ** (level - 1)
            rec(cls, level + 1, None)
            return
        shape = None
        if forced:
            shape, forced = forced[0], forced[1:]
        elif rng.random() < 0.3:
            shape = "skip"
        if shape == "skip":
            dg = rng.randrange(p)
            for e in cls:
                res[e] += dg * p ** (level - 1)
            rec(cls, level + 1, forced)
            return
        if shape is None:
            shape = random_shape(len(cls), p, style)
            cls = cls[:]
            if rng.random() < 0.5:
                rng.shuffle(cls)
        assert sum(shape) == len(cls) and len(shape) <= p, (shape, len(cls), p)
        digits = rng.sample(range(p), len(shape))
        pos = 0
        for k, (sz, dg) in enumerate(zip(shape, digits)):
            part = cls[pos:pos + sz]
            pos += sz
            for e in part:
                res[e] += dg * p ** (level - 1)
            rec(part, level + 1, forced if k == 0 else (["skip"] * a if others_skip else None))
    rec(list(order), 1, list(forced) if forced else None)
    return res


def crt(resmods):
    x, M = 0, 1
    for r, m in resmods:
        t = ((r - x) * pow(M, -1, m)) % m
        x, M = x + M * t, M * m
    return x


def pick_exponents(maxdiv=200, need=()):
    while True:
        ex = {3: rng.choice([1, 1, 2, 2, 3]), 5: rng.choice([1, 1, 2, 2, 3, 4]), 7: rng.choice([1, 1, 2, 2, 3]),
              11: rng.choice([0, 1, 1, 2]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 0, 1]), 19: rng.choice([0, 0, 1])}
        for p, a in need:
            ex[p] = max(ex[p], a)
        nd = 1
        for a in ex.values():
            nd *= a + 1
        if nd <= maxdiv:
            return ex


def order_with_singles_last(m, used, nsingle, mode):
    els = list(range(m))
    rng.shuffle(els)
    if mode == "disjoint":
        els.sort(key=lambda e: e not in used)        # used first, unused last (they become the small parts)
        used.update(els[m - nsingle:])
    elif mode == "nested":
        els.sort()
    return els


SPLITS39 = [s for s in T.splits(19) if s != (17, 1, 1)]
SHAPES5_NOT = [(13, 3, 1, 1, 1), (11, 5, 1, 1, 1), (9, 7, 1, 1, 1), (11, 3, 3, 1, 1), (5, 4, 4, 4, 2), (4, 4, 4, 4, 3),
               (7, 4, 4, 2, 2), (6, 5, 4, 2, 2), (11, 2, 2, 2, 2), (10, 3, 2, 2, 2), (9, 4, 2, 2, 2), (7, 6, 2, 2, 2),
               (5, 5, 3, 3, 3), (7, 3, 3, 3, 3), (14, 2, 1, 1, 1), (14, 1, 1, 1, 1, ), (13, 2, 2, 1, 1)]
SHAPES7 = [(13, 1, 1, 1, 1, 1, 1), (11, 3, 1, 1, 1, 1, 1), (9, 5, 1, 1, 1, 1, 1), (12, 2, 1, 1, 1, 1, 1),
           (5, 4, 2, 2, 2, 2, 2), (7, 2, 2, 2, 2, 2, 2), (4, 4, 3, 2, 2, 2, 2), (6, 3, 2, 2, 2, 2, 2),
           (5, 5, 5, 1, 1, 1, 1), (7, 7, 1, 1, 1, 1, 1), (3, 3, 3, 3, 3, 2, 2), (5, 3, 3, 2, 2, 2, 2)]
SHAPES7_NOT = SHAPES7[1:]


def fit(shape, m):
    """shape of the right total: forced shapes above are for nineteen"""
    assert sum(shape) == m, shape
    return shape


keep3 = [False]
keep5 = [False]
keep7 = [False]


def build(kind):
    m = 19
    keep3[0] = False
    keep5[0] = False
    keep7[0] = False
    need = []
    forced = {p: None for p in PR}
    style = {p: rng.choice(["big", "big", "pairs", "even", "rand"]) for p in PR}
    if kind == "a":      # (17,1,1), not heavy at 5
        forced[3] = ["skip"] * rng.randint(0, 1) + [(17, 1, 1)]
        sh = rng.choice(SHAPES5_NOT)
        if sum(sh) < 19:
            sh = None
        f5 = ["skip"] * rng.randint(0, 1) + ([sh] if sh else [])
        if sh and sh[0] >= 10 and rng.random() < 0.6:        # a second level of 5 inside the large class
            k = sh[0]
            inner = rng.choice([s for s in [(k - 8, 2, 2, 2, 2), (k - 4, 1, 1, 1, 1), (k - 12, 3, 3, 3, 3) if k > 12 else None,
                                            (k - 10, 4, 2, 2, 2) if k > 10 else None] if s and min(s) >= 1])
            f5.append(inner)
        forced[5] = f5
        forced[7] = ["skip"] * rng.randint(0, 1) + [rng.choice(SHAPES7)] if rng.random() < 0.8 else None
        style[5] = rng.choice(["even", "pairs", "big"])
    elif kind == "b":    # (17,1,1), heavy at 5, not at 7
        forced[3] = ["skip"] * rng.randint(0, 1) + [(17, 1, 1)]
        forced[5] = ["skip"] * rng.randint(0, 2) + [(15, 1, 1, 1, 1)]
        forced[7] = ["skip"] * rng.randint(0, 1) + [rng.choice(SHAPES7_NOT)] if rng.random() < 0.85 else None
    elif kind == "c":    # two live levels of 7
        forced[7] = ["skip"] * rng.randint(0, 1) + [(7, 2, 2, 2, 2, 2, 2)] + ["skip"] * rng.randint(0, 1) + [(1,) * 7]
        need.append((7, len(forced[7])))
        keep7[0] = rng.random() < 0.85       # the pairs stay together at the deeper levels of 7
        if rng.random() < 0.6:
            forced[3] = [(17, 1, 1)]
        if rng.random() < 0.5:
            forced[5] = [rng.choice([(15, 1, 1, 1, 1), (13, 3, 1, 1, 1)])]
    elif kind == "d":    # eighteen elements of D in even classes at 5 on several levels, no single element at 7
        forced[3] = [(17, 1, 1)]
        sh = rng.choice([(11, 2, 2, 2, 2), (7, 6, 2, 2, 2), (9, 4, 2, 2, 2), (7, 4, 4, 2, 2), (5, 4, 4, 4, 2)])
        f5 = [sh]
        if sh[0] >= 9:
            k = sh[0]
            f5.append((k - 8, 2, 2, 2, 2))
        elif sh[0] == 7:
            f5.append(rng.choice([(3, 1, 1, 1, 1), (2, 2, 1, 1, 1)]))
        forced[5] = f5
        forced[7] = [rng.choice([(5, 4, 2, 2, 2, 2, 2), (7, 2, 2, 2, 2, 2, 2), (4, 4, 3, 2, 2, 2, 2), (13, 1, 1, 1, 1, 1, 1)])]
        need += [(5, len(f5))]
    elif kind == "e":    # the 39 other first splits
        s = SPLITS39[build.count % len(SPLITS39)]
        build.count += 1
        if len(s) > 1:
            forced[3] = ["skip"] * rng.randint(0, 1) + [s]
        else:
            forced[3] = ["skip", "skip", "skip"]
        if rng.random() < 0.7:
            forced[5] = [rng.choice([(15, 1, 1, 1, 1), (15, 1, 1, 1, 1), (13, 3, 1, 1, 1)])]
        if rng.random() < 0.7:
            forced[7] = [rng.choice(SHAPES7[:3])]
        style[3] = rng.choice(["big", "rand", "pairs"])
        if len(s) > 1 and s[0] >= 4 and rng.random() < 0.6:
            k = s[0]
            forced[3] = [s, rng.choice([(k - 2, 1, 1), (k - 2, 1, 1), (k - 2, 2), (k - 4, 2, 2) if k > 6 else (k - 2, 1, 1)])]
            keep3[0] = True
    fixed_ex = None
    if kind == "h":      # two full groups of 7 at one level: two classes at one level, each split into seven at the next
        k = rng.choice([12, 11, 10, 9, 8, 7])
        inner = rng.choice([s for s in [(k - 6, 1, 1, 1, 1, 1, 1), (k - 8, 3, 1, 1, 1, 1, 1) if k >= 11 else None,
                                        (k - 7, 2, 1, 1, 1, 1, 1) if k >= 9 else None] if s and s[0] >= s[1]])
        forced[7] = [(19 - k, k) if 19 - k >= k else (k, 19 - k), inner] if 19 - k < k else [(19 - k, k)]
        if rng.random() < 0.6:
            forced[3] = [(17, 1, 1)]
        if rng.random() < 0.5:
            forced[5] = [rng.choice([(15, 1, 1, 1, 1), (13, 3, 1, 1, 1)])]
        style[7] = "big"
    if kind == "g":      # two levels of 5 with signings outside sum 0 for the eighteen: (10,2,2,2,2), the ten as (2,2,2,2,2)
        forced[3] = [(17, 1, 1)]
        forced[5] = ["skip"] * rng.randint(0, 1) + [(11, 2, 2, 2, 2), (3, 2, 2, 2, 2)] + ([(1, 1, 1)] if rng.random() < 0.3 else [])
        keep5[0] = True
        forced[7] = [rng.choice(SHAPES7)] if rng.random() < 0.5 else None
    if kind == "f":
        forced[3] = [(17, 1, 1)]
        forced[5] = [rng.choice([(13, 3, 1, 1, 1), (13, 3, 1, 1, 1), (11, 5, 1, 1, 1), (14, 2, 1, 1, 1), (12, 4, 1, 1, 1)])]
        forced[7] = [rng.choice([(13, 1, 1, 1, 1, 1, 1), (13, 1, 1, 1, 1, 1, 1), (12, 2, 1, 1, 1, 1, 1)])]
        forced[11] = [(9,) + (1,) * 10]
        forced[13] = [(7,) + (1,) * 12]
        forced[17] = [(3,) + (1,) * 16]
        fixed_ex = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: rng.choice([0, 1])}
    for p in PR:
        if forced[p]:
            need.append((p, len(forced[p])))
    ex = fixed_ex if fixed_ex else pick_exponents(need=need)
    if kind == "e" and forced[3] == ["skip", "skip", "skip"]:
        forced[3] = ["skip"] * ex[3]
    if kind in "abde" and rng.random() < 0.6:
        for p, sh in ((11, (9,) + (1,) * 10), (13, (7,) + (1,) * 12), (17, (3,) + (1,) * 16)):
            if ex[p] and rng.random() < 0.7:
                forced[p] = [sh]
    used = set()
    mode = rng.choice(["disjoint", "disjoint", "random", "nested"]) if kind not in "fg" else (rng.choice(["disjoint", "random"]) if kind == "f" else "disjoint")
    n = 1
    resmods = [[] for _ in range(m)]
    for p in PR:
        a = ex[p]
        if a == 0:
            continue
        nsingle = 0
        if forced[p]:
            tops = [s for s in forced[p] if s != "skip"]
            if tops:
                nsingle = sum(tops[0][1:])
        order = order_with_singles_last(m, used, nsingle, mode if forced[p] else "random")
        res = gen_prime(p, a, order, forced[p], style[p], others_skip=(p == 3 and keep3[0]) or (p == 5 and keep5[0]) or (p == 7 and keep7[0]))
        for e in range(m):
            resmods[e].append((res[e], p ** a))
        n *= p ** a
    B = [crt(rm) for rm in resmods]
    return B, n, ex


build.count = 0


# ------------------------------------------------------------------ the checks
stat = Counter()
largest = Counter()
splits_seen = Counter()
fail = []


def note(name, val):
    if val > largest[name]:
        largest[name] = val


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def n_q_sets(A, n, sets, size, fac):
    """N_q(A) for q >= 5: bad at some e > 1 prime to 3, all levels live for A, largest prime q"""
    live = {p: set(live_levels(A, p, a)) for p, a in fac.items()}
    out = {}
    for d in sets:
        if d == 1 or d % 3 == 0:
            continue
        f = C.factor(d)
        if all(k in live[p] for p, k in f.items()):
            out.setdefault(max(f), []).append(d)
    return {q: C.union(sets, ds, size) for q, ds in out.items()}, live


def check(B, n, ex, kind):
    m = 19
    size = 2 ** 18
    fac = C.factor(n)
    sets = C.bad_sets(B, n)
    bad = C.union(sets, sets.keys(), size)
    cnt = 2 * int(bad.sum())
    note("count", cnt)
    assert cnt <= 65526, ("REFUTATION: more than 65526", cnt, B, n)
    N = C.union(sets, [d for d in sets if d % 3], size)
    nN = 2 * int(N.sum())
    note("N(B)", nN)
    assert nN <= 16668, ("N(B)", nN, B, n)
    Nq, live = n_q_sets(B, n, sets, size, fac)
    allq = np.zeros(size, dtype=bool)
    for q, s in Nq.items():
        allq |= s
        note("N_%d(B)" % q, 2 * int(s.sum()))
    assert (allq == N).all(), ("N is not the union of the N_q", B, n)
    cq = {q: 2 * int(Nq[q].sum()) if q in Nq else 0 for q in (5, 7, 11, 13, 17, 19)}
    # (B5)
    a5 = fac.get(5, 0)
    pure_levels = [i for i in range(1, a5 + 1) if 5 ** i in sets]
    assert len(pure_levels) <= 1, ("(B5): two levels of 5", pure_levels, B, n)
    h5 = heavy(B, 5, a5, 15)
    assert cq[5] <= 12870
    for i in pure_levels:
        assert 2 * len(sets[5 ** i]) <= pure5_bound(B, i, False), ("first tool", B, n, i)
    if h5:
        assert cq[5] == 12870 and pure_levels == [h5], ("(B5) heavy", B, n)
        stat["heavy at 5"] += 1
    else:
        assert cq[5] <= 10296, ("(B5) not heavy", cq[5], B, n)
        note("N_5(B), not heavy at 5", cq[5])
    # (B7) and Lemma L7
    a7 = fac.get(7, 0)
    h7 = heavy(B, 7, a7, 13)
    l7 = sorted(live.get(7, ()))
    assert cq[7] <= 3466
    if l7:
        full, others = level_info(B, 7, l7[0])
        tb = tool_bound(B, 7, l7[0])
        assert cq[7] <= tb, ("(B7): the tool's number for the structure", cq[7], tb, B, n)
        if any(min(len(s) for s in g) >= 2 for g in full):
            stat["B: full group of 7 without a single element at the first live level"] += 1
            note("N_7(B) with a full group of 7 without a single element", cq[7])
        if len(full) >= 2:
            stat["B: two full groups of 7 at the first live level"] += 1
            note("N_7(B) with two full groups of 7 at one level", cq[7])
        deep = []
        for l2 in l7[1:]:
            L = C.union(sets, [7 ** l2 * 5 ** k for k in range(a5 + 1)], size)
            if L.any():
                deep.append((l2, 2 * int(L.sum())))
        if len(l7) >= 2:
            stat["B: two or more live levels of 7"] += 1
        if deep:
            stat["B: a second live level of 7 with signings"] += 1
            st = (sizes_of(full[0]), len(others)) if len(full) == 1 else None
            assert st == ((7, 2, 2, 2, 2, 2, 2), 0), ("Lemma L7: structure", st, B, n)
            assert len(deep) == 1 and deep[0][1] <= 128, ("Lemma L7", deep, B, n)
            note("L_(7,l') at a second level", deep[0][1])
    if not h7:
        assert cq[7] <= 2796, ("(B7) not heavy at 7", cq[7], B, n)
        note("N_7(B), not heavy at 7", cq[7])
    else:
        stat["heavy at 7"] += 1
    for q, cap in ((11, 254), (13, 70), (17, 6), (19, 2)):
        assert cq[q] <= cap, ("(B%d)" % q, cq[q], B, n)
        lq = sorted(live.get(q, ()))
        assert len(lq) <= 1
        if lq:
            assert cq[q] <= tool_bound(B, q, lq[0]), ("(B%d): the tool's number" % q, B, n)
    # the 3-split
    j0, split, cls = split3(B, fac.get(3, 0))
    splits_seen[split] += 1
    if split != (17, 1, 1):
        if j0 is None:
            II = np.zeros(size, dtype=bool)
            III = np.zeros(size, dtype=bool)
        else:
            II = C.union(sets, [d for d in sets if v3(d) == j0], size)
            III = C.union(sets, [d for d in sets if v3(d) > j0], size)
            low = C.union(sets, [d for d in sets if 0 < v3(d) < j0], size)
            assert not (low & ~N).any(), ("Lemma T: below the split level", B, n)
        assert (bad == (N | II | III)).all()
        rw = T.row(split, 16668)
        nII, nIII = 2 * int(II.sum()), 2 * int(III.sum())
        if len(split) == 2:
            assert not (II & ~N).any(), ("row: II inside N for two classes", split, B, n)
        else:
            assert nII <= rw[1], ("row: II", split, nII, rw, B, n)
        assert nIII <= rw[2], ("row: III", split, nIII, rw, B, n)
        assert cnt <= sum(rw), ("row: total", split, cnt, rw, B, n)
        note("count, 3-split not (17,1,1)", cnt)
        key = "row %s (N, II, III, total) of %s" % (split, (rw[0], rw[1], rw[2], sum(rw)))
        old = rowbest.get(key, (0, 0, 0, 0))
        rowbest[key] = (max(old[0], nN), max(old[1], nII), max(old[2], nIII), max(old[3], cnt))
        return cnt
    # (17,1,1): Lemma D19, Lemma C18 for D, Theorem 1's cases
    stat["3-split (17,1,1)"] += 1
    Cc, u1, u2 = cls[0], cls[1][0], cls[2][0]
    perm = Cc + [u1, u2]
    B2 = [B[i] for i in perm]
    sets2 = C.bad_sets(B2, n)
    bad2 = C.union(sets2, sets2.keys(), size)
    assert 2 * int(bad2.sum()) == cnt
    X = C.union(sets2, [3 ** j0], size)
    assert 2 * int(X.sum()) == 48620, ("X", B, n)
    N2 = C.union(sets2, [d for d in sets2 if d % 3], size)
    Yall = C.union(sets2, [d for d in sets2 if v3(d) == j0 and d != 3 ** j0], size)
    Y = Yall & ~X
    assert not C.union(sets2, [d for d in sets2 if v3(d) > j0], size).any(), ("D19: above the split level", B, n)
    low = C.union(sets2, [d for d in sets2 if 0 < v3(d) < j0], size)
    assert not (low & ~N2).any()
    assert (bad2 == (X | N2 | Y)).all()
    D = B2[:18]
    n3 = n // 3 ** fac[3]
    # D on Z_n at the divisors prime to 3 (all of them, 1 included)
    setsD = C.bad_sets(D, n, [d for d in C.divisors(n) if d % 3])
    sizeD = 2 ** 17
    F0 = C.union(setsD, [1], sizeD)
    assert 2 * int(F0.sum()) == comb(18, 9)
    ND = C.union(setsD, setsD.keys(), sizeD)
    NpD = ND & ~F0
    nNp = 2 * int(NpD.sum())
    note("N'(D)", nNp)
    yi = np.flatnonzero(Y)
    b16, b17 = (yi >> 16) & 1, (yi >> 17) & 1
    assert (b16 == b17).all(), ("D19: the two single elements have one sign", B, n)
    eta = (yi & 0xFFFF) | ((1 - b16) << 16)
    assert len(set(eta.tolist())) == len(yi)
    assert NpD[eta].all(), ("D19: eta maps Y into N'(D)", B, n)
    note("Y(B) outside X and N", 2 * int((Y & ~N2).sum()))
    assert cnt <= 48620 + nN + nNp
    # Lemma C18 for D
    NqD, liveD = n_q_sets(D, n, setsD, sizeD, fac)
    allq = np.zeros(sizeD, dtype=bool)
    for q, s in NqD.items():
        allq |= s
    assert not (NpD & ~allq).any(), ("C18: N'(D) inside the union of the N_q(D)", B, n)
    lev5 = 0
    tot5 = 0
    for i in sorted(liveD.get(5, ())):
        if 5 ** i in setsD:
            z = np.zeros(sizeD, dtype=bool)
            z[setsD[5 ** i]] = True
            c = 2 * int((z & ~F0).sum())
            if c:
                lev5 += 1
                tb = pure5_bound(D, i, True)
                assert c <= tb <= 512, ("C18: a level of 5", c, tb, B, n)
                note("D: one level of 5 outside sum 0", c)
    c5 = 2 * int((NqD[5] & ~F0).sum()) if 5 in NqD else 0
    assert c5 <= 2048
    note("D: N_5(D) outside sum 0", c5)
    note("D: levels of 5 with signings outside sum 0", lev5)
    if lev5 >= 2:
        stat["D: two or more levels of 5 with signings outside sum 0"] += 1
    c7 = 2 * int((NqD[7] & ~F0).sum()) if 7 in NqD else 0
    l7D = sorted(liveD.get(7, ()))
    if l7D:
        fullD, othD = level_info(D, 7, l7D[0])
        tb = tool_bound(D, 7, l7D[0], eighteen=True)
        assert c7 <= tb, ("C18: level of 7, the tool's number", c7, tb, B, n)
        if any(min(len(s) for s in g) >= 2 for g in fullD):
            stat["D: full group of 7 without a single element"] += 1
            note("D: N_7(D) outside sum 0 with a full group without a single element", c7)
            if all(len(s) % 2 == 0 for g in fullD for s in g):
                stat["D: such a group with all sizes even"] += 1
                note("D: N_7(D) outside sum 0, full group without a single element, all sizes even", c7)
                note("D: N_7(D) all signings, same case", 2 * int(NqD[7].sum()) if 7 in NqD else 0)
        for l2 in l7D[1:]:
            assert not C.union(setsD, [7 ** l2 * 5 ** k for k in range(a5 + 1)], sizeD).any(), ("Remark 6.1 for D", B, n)
    assert c7 <= 330, ("C18: 330", c7, B, n)
    note("D: N_7(D) outside sum 0", c7)
    for q, cap in ((11, 26), (13, 8), (17, 0)):
        c = 2 * int(NqD[q].sum()) if q in NqD else 0
        assert c <= cap, ("C18 at %d" % q, c, B, n)
        note("D: N_%d(D)" % q, c)
        lq = sorted(liveD.get(q, ()))
        if lq and q != 17:
            assert c <= tool_bound(D, q, lq[0]), ("C18: tool at %d" % q, B, n)
    assert nNp <= 2412
    if h5:
        assert 5 not in NqD or not NqD[5].any(), ("(E5)", B, n)
        assert nNp <= 364, ("(E5): 364", nNp, B, n)
        note("N'(D), B heavy at 5", nNp)
        if not h7:
            stat["(17,1,1), heavy at 5, not at 7"] += 1
            assert cnt <= 64982, ("REFUTATION of the case 64982", cnt, B, n)
            note("count, (17,1,1), heavy at 5 and not at 7", cnt)
        else:
            stat["(17,1,1), heavy at 5 and at 7 (setting M)"] += 1
    else:
        stat["(17,1,1), not heavy at 5"] += 1
        assert cnt <= 65126, ("REFUTATION of the case 65126", cnt, B, n)
        if cnt > largest["count, (17,1,1), not heavy at 5"]:
            best_not5[0] = (cnt, B, n, nN, nNp, cq)
        note("count, (17,1,1), not heavy at 5", cnt)
        note("48620 + N(B) + N'(D), not heavy at 5", 48620 + nN + nNp)
    return cnt


rowbest = {}
best_not5 = [None]
t0 = time.time()
nb = Counter()
while time.time() - t0 < SECONDS:
    kind = rng.choice(KINDS)
    try:
        B, n, ex = build(kind)
    except (AssertionError, ValueError) as e:
        stat["builder: shape did not fit"] += 1
        continue
    nb[kind] += 1
    check(B, n, ex, kind)
print("seed", SEED, "seconds", round(time.time() - t0), "kinds", KINDS, "multisets by kind:", dict(nb))
print("no assertion failed")
print("by 3-split:", sorted(splits_seen.items(), key=lambda t: -t[1]))
print("how often:", dict(stat))
print("the largest met:", dict(largest))
print("best (17,1,1) not heavy at 5 (count, B, n, N(B), N'(D), N_q):", best_not5[0])
for k in sorted(rowbest):
    print("  ", k, ": the largest met", rowbest[k])
print("counter: filtered", C.Stats.filtered, "verified exactly", C.Stats.verified, "false positives of the filter",
      C.Stats.false_pos)
