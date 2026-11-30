# Referee's tests of Lemma A11 and Lemma B17 against exact counts from the definition (rc.py), with the referee's
# own tables (rtab.py).  usage: rtest.py FAMILY SEED SECONDS
import sys, time, random
import numpy as np
from math import comb
from rc import MS, divisor_facs, val
import rtab

T5 = rtab.pure5_table(17)
T7, _, _ = rtab.make_level(7, rtab.P5MAX, 17)
T7.update(rtab.HAND7)
T11, _, _ = rtab.make_level(11, rtab.NMAX, 17)
T13, _, _ = rtab.make_level(13, rtab.NMAX, 17)
T17, _, _ = rtab.make_level(17, rtab.NMAX, 17)
TQ = {7: T7, 11: T11, 13: T13, 17: T17}
T5_11 = rtab.pure5_table(11)

H5 = (13, 1, 1, 1, 1)
H7 = (11,) + (1,) * 6
H11 = (7,) + (1,) * 10
H13 = (5,) + (1,) * 12
H17 = (1,) * 17
EMPTY = np.zeros(0, dtype=np.int64)


def heavy_level(ms, p, sizes):
    """the level i of p at which B lies in one class modulo p^(i-1) and has the classes `sizes` modulo p^i, or None"""
    for i in range(1, ms.levels(p) + 1):
        if ms.all_groups(p, i) == [sizes]:
            return i
    return None


def singles_at(ms, p, i):
    res = ms.arr % (p ** i)
    vals, cn = np.unique(res, return_counts=True)
    one = set(int(v) for v, c in zip(vals, cn) if c == 1)
    return np.array([int(r) in one for r in res])


def is_named(ms, idx, single_mask):
    """every signing of idx has one sign v on the single elements and the others add up to v"""
    if len(idx) == 0:
        return True
    S = ms.signs(idx)
    a = S[:, single_mask]
    v = a[:, 0]
    if np.any(a != v[:, None]):
        return False
    return bool(np.all(S[:, ~single_mask].sum(axis=1) == v))


def check17(B, n, stats, fails, tag=''):
    ms = MS(B, n)
    assert ms.m == 17
    fac = {p: a for p, a in ms.fac.items() if p != 3}
    live = {(p, i): ms.live(p, i) for p in fac for i in range(1, fac[p] + 1)}
    Nall = EMPTY
    Nq = {}
    bad_at = {}
    for d in divisor_facs(fac):
        s = ms.bad(d)
        key = tuple(sorted(d.items()))
        bad_at[key] = s
        Nall = np.union1d(Nall, s)
        if d and all(live[(p, a)] for p, a in d.items()):
            q = max(d)
            Nq[q] = np.union1d(Nq.get(q, EMPTY), s)

    def F(msg):
        fails.append((msg, tag, list(B), n))
        print('FAILURE', msg, tag, list(B), n, flush=True)

    U = EMPTY
    for q, s in Nq.items():
        U = np.union1d(U, s)
    if not np.array_equal(U, Nall):
        F('N is not the union of the N_q')
    for q in Nq:
        if q not in (5, 7, 11, 13, 17) and len(Nq[q]):
            F('N_q not empty for q = %d' % q)
    c = {q: 2 * len(Nq.get(q, EMPTY)) for q in (5, 7, 11, 13, 17)}
    cN = 2 * len(Nall)
    h5 = heavy_level(ms, 5, H5) if 5 in fac else None
    h7 = heavy_level(ms, 7, H7) if 7 in fac else None
    h11 = heavy_level(ms, 11, H11) if 11 in fac else None
    h13 = heavy_level(ms, 13, H13) if 13 in fac else None
    h17 = heavy_level(ms, 17, H17) if 17 in fac else None
    # (B5)
    pure = {i: bad_at[((5, i),)] for i in range(1, fac.get(5, 0) + 1)}
    nonempty = [i for i in pure if len(pure[i])]
    if len(nonempty) > 1:
        F('(B5): two levels with Pure_i not empty: %s' % nonempty)
    for i in pure:
        fg = ms.full_groups(5, i)
        if fg:
            key = (tuple(sorted((g[0] for g in fg), reverse=True)), 17 - sum(sum(g[0]) for g in fg))
            if 2 * len(pure[i]) > T5[key]:
                F('(B5): level %d has %d signings, the first tool gives %d for %s' % (i, 2 * len(pure[i]), T5[key], key))
        elif len(pure[i]):
            F('(B5): Pure_i not empty at a level that is not live')
    if c[5] > 3432:
        F('(B5): |N_5| = %d' % c[5])
    if h5:
        if c[5] != 3432 or not np.array_equal(Nq.get(5, EMPTY), pure[h5]) or not is_named(ms, pure[h5], singles_at(ms, 5, h5)):
            F('(B5): heavy at 5 but N_5 is not the named event (%d)' % c[5])
    elif c[5] > 2772:
        F('(B5): not heavy at 5 and |N_5| = %d' % c[5])
    # (B7)
    if c[7] > 932:
        F('(B7): |N_7| = %d' % c[7])
    if h7:
        b7 = bad_at[((7, h7),)]
        if 2 * len(b7) != 924 or not is_named(ms, b7, singles_at(ms, 7, h7)) or len(np.setdiff1d(b7, Nq.get(7, EMPTY))):
            F('(B7): heavy at 7 but "bad at 7^l" is not the named event inside N_7')
        if h5 and not np.array_equal(Nq.get(7, EMPTY), b7):
            F('(B7): heavy at 5 and at 7 but N_7 is not "bad at 7^l" (%d)' % c[7])
    elif c[7] > 762:
        F('(B7): not heavy at 7 and |N_7| = %d' % c[7])
    if h5 and c[7] > 924:
        F('(B7): heavy at 5 and |N_7| = %d' % c[7])
    # the second tool, every full group of the first live level
    for q in (7, 11, 13, 17):
        if q not in fac:
            continue
        first = [i for i in range(1, fac[q] + 1) if live[(q, i)]]
        if not first:
            if c[q]:
                F('N_%d not empty without a live level' % q)
            continue
        for sizes, R, mask in ms.full_groups(q, first[0]):
            bound = TQ[q][(sizes, R)]
            if c[q] > bound:
                F('second tool: |N_%d| = %d above %d for the structure %s' % (q, c[q], bound, (sizes, R)))
            st = stats.setdefault('struct', {})
            k = (q, sizes, R)
            if c[q] > st.get(k, -1):
                st[k] = c[q]
    # (B11), (B13)
    for q, h, top, second in ((11, h11, 70, 60), (13, h13, 20, 18)):
        if c[q] > top:
            F('(B%d): |N_%d| = %d' % (q, q, c[q]))
        if h:
            if c[q] != top or not is_named(ms, Nq.get(q, EMPTY), singles_at(ms, q, h)):
                F('(B%d): the structure but N_%d is not the named event (%d)' % (q, q, c[q]))
        elif c[q] > second:
            F('(B%d): without the structure |N_%d| = %d' % (q, q, c[q]))
    # (B17)
    if h17:
        if c[17] != 2 or not np.array_equal(Nq[17], np.array([0])):
            F('(B17): live level but N_17 is not the two signings with equal signs')
    elif c[17]:
        F('(B17): N_17 not empty without a live level')
    # the sum
    five = bool(h5 and h7 and h11 and h13 and h17)
    if cN > 4448 or (cN == 4448) != five:
        F('|N| = %d, five structures: %s' % (cN, five))
    if not h5 and cN > 3796:
        F('not heavy at 5 and |N| = %d' % cN)

    def mx(key, v, wit=None):
        if v > stats.get(key, (-1,))[0]:
            stats[key] = (v, wit)

    mx('N', cN)
    mx('N, not heavy at 5', cN if not h5 else -1, (list(B), n))
    mx('N_5, not heavy at 5', c[5] if not h5 else -1)
    mx('N_7', c[7], (list(B), n))
    mx('N_7, heavy at 7', c[7] if h7 else -1)
    mx('N_7, not heavy at 7', c[7] if not h7 else -1)
    mx('N_7, heavy at 5', c[7] if h5 else -1)
    mx('N_7, heavy at 5, not at 7', c[7] if (h5 and not h7) else -1, (list(B), n))
    mx('N_5 among those with N_7 above 924', c[5] if c[7] > 924 else -1)
    mx('N among those with N_7 above 924', cN if c[7] > 924 else -1)
    mx('N_11 without the structure', c[11] if not h11 else -1)
    mx('N_13 without the structure', c[13] if not h13 else -1)
    mx('N_11', c[11])
    mx('N_13', c[13])
    mx('N_17', c[17])
    mx('N_5', c[5])
    for name, flag in (('heavy at 5', h5), ('heavy at 7', h7), ('heavy at 5 and at 7', h5 and h7), ('five structures', five),
                       ('N_7 above 924', c[7] > 924), ('N_7 = 932', c[7] == 932), ('|N| = 4448', cN == 4448),
                       ('two pure levels of 5 live', sum(1 for i in pure if live[(5, i)]) > 1),
                       ('two levels of 7 live', 7 in fac and sum(1 for i in range(1, fac[7] + 1) if live[(7, i)]) > 1)):
        if flag:
            stats['count: ' + name] = stats.get('count: ' + name, 0) + 1
    return c, cN, (h5, h7, h11, h13, h17)


# ---------------------------------------------------------------- generators
def crt(parts, m):
    n = 1
    for q, _ in parts:
        n *= q
    out = []
    for j in range(m):
        b = 0
        for q, res in parts:
            c = n // q
            b += res[j] * c * pow(c, -1, q)
        out.append(b % n)
    return out, n


def rand_tree(rnd, idx, p, depth, res, base=1, coh=0.5):
    if depth == 0 or not idx:
        return
    r = rnd.random()
    if r < 0.3 * coh:
        k = 1
    elif r < 0.75:
        k = rnd.randint(2, p)
    else:
        k = p
    digs = rnd.sample(range(p), k)
    order = idx[:]
    rnd.shuffle(order)
    groups = {}
    if rnd.random() < 0.6 and len(order) >= k:
        for j, d in enumerate(digs):
            groups[d] = [order[j]]
        for e in order[k:]:
            d = digs[0] if rnd.random() < coh else rnd.choice(digs)
            groups[d].append(e)
    else:
        for e in order:
            groups.setdefault(rnd.choice(digs), []).append(e)
    for d, g in groups.items():
        for e in g:
            res[e] += d * base
        rand_tree(rnd, g, p, depth - 1, res, base * p, coh)


def lay_struct(rnd, idx, p, a, level, sizes, R=0, deeper=0.5, classes=None):
    """residues modulo p^a for the elements idx: sum(sizes) of them in one class modulo p^(level-1) with the classes
    `sizes` at level `level`, R others outside that class (level >= 2 needed); below the level a random tree.
    classes: optional list of lists of elements, one for each size."""
    res = {e: 0 for e in idx}
    order = idx[:]
    rnd.shuffle(order)
    if classes is None:
        classes = []
        pos = 0
        for s in sizes:
            classes.append(order[pos:pos + s])
            pos += s
        outside = order[pos:]
    else:
        inside = set(e for cl in classes for e in cl)
        outside = [e for e in idx if e not in inside]
    assert len(outside) == R
    low = p ** (level - 1)
    g0 = rnd.randrange(low)
    digs = rnd.sample(range(p), len(classes))
    for d, cl in zip(digs, classes):
        for e in cl:
            res[e] = g0 + d * low
        if a > level and rnd.random() < deeper:
            sub = {e: 0 for e in cl}
            rand_tree(rnd, cl, p, a - level, sub, 1, rnd.random())
            for e in cl:
                res[e] += sub[e] * low * p
    if outside:
        assert level >= 2
        sub = {e: 0 for e in outside}
        rand_tree(rnd, outside, p, a, sub, 1, rnd.random())
        for e in outside:
            r = sub[e]
            if r % low == g0:
                r = (r + 1 + rnd.randrange(low - 1)) % (p ** a) if low > 1 else r
                if r % low == g0:
                    r = (g0 + 1) % low + (r // low) * low
            res[e] = r % (p ** a)
    return res


def other_prime(rnd, q, mode=None):
    """(modulus, residues) for q in 11, 13, 17: the heavy structure, a near one, or a random tree"""
    idx = list(range(17))
    ext = {11: [H11], 13: [H13], 17: [H17]}[q]
    near = {11: [((5, 3) + (1,) * 9, 0), ((3, 3, 3) + (1,) * 8, 0), ((5,) + (1,) * 10, 2), ((1,) * 11, 6),
                 ((3, 3) + (1,) * 9, 2), ((3,) + (1,) * 10, 4), ((4, 4) + (1,) * 9, 0), ((6,) + (1,) * 10, 1),
                 ((7,) + (1,) * 9, 1), ((6, 2) + (1,) * 9, 0), ((8,) + (1,) * 9, 0)],
            13: [((3, 3) + (1,) * 11, 0), ((3,) + (1,) * 12, 2), ((1,) * 13, 4), ((4, 2) + (1,) * 11, 0),
                 ((4,) + (1,) * 12, 1), ((6,) + (1,) * 11, 0), ((5,) + (1,) * 11, 1)],
            17: [((2,) + (1,) * 15, 0), ((1,) * 16, 1)]}[q]
    r = rnd.random() if mode is None else mode
    if r < 0.5:
        a = rnd.choice([1, 1, 1, 2])
        level = rnd.randint(1, a)
        res = lay_struct(rnd, idx, q, a, level, ext[0])
    elif r < 0.8:
        sizes, R = rnd.choice(near)
        if len(sizes) < q:
            # a group that is not full: the R "others" go into the missing class
            a, level = 1, 1
            sizes = sizes + (R,)
            R = 0
        elif R:
            a, level = 2, 2
        else:
            a = rnd.choice([1, 1, 2])
            level = rnd.randint(1, a)
        res = lay_struct(rnd, idx, q, a, level, sizes, R)
    else:
        a = rnd.choice([1, 1, 2])
        res = {e: 0 for e in idx}
        rand_tree(rnd, idx, q, a, res, 1, rnd.random())
    return (q ** a, [res[e] for e in idx])


def others(rnd, parts, pr=(0.85, 0.85, 0.85), cap=None):
    for q, pq in zip((11, 13, 17), pr):
        if rnd.random() < pq:
            parts.append(other_prime(rnd, q))


L12 = [(4, 2, 2, 2, 2), (8, 1, 1, 1, 1), (2, 2, 2, 2, 2), (3, 1, 1, 1, 1), (6, 2, 2, 1, 1), (3, 3, 2, 2, 2),
       (4, 4, 2, 1, 1), (4, 3, 3, 1, 1), (5, 4, 1, 1, 1), (6, 3, 1, 1, 1), (7, 2, 1, 1, 1), (4, 4, 2, 2), (6, 2, 2, 2),
       (4, 4, 4), (6, 4, 2), (1, 1, 1, 1, 1), (2, 2, 2, 2, 1), (4, 2, 2, 2, 1), (5, 3, 2, 1, 1), (3, 3, 3, 2, 1),
       (4, 4, 2, 2), (6, 2, 2, 1, 1), (2, 2, 2, 2, 2), (4, 2, 2, 2, 2), (4, 2, 2, 2, 2)]


def lay5_A(rnd, A, K):
    """a layout of the twelve elements A modulo 5^K"""
    res = {e: 0 for e in A}
    mode = rnd.random()
    if mode < 0.3:
        rand_tree(rnd, A, 5, K, res, 1, rnd.random())
        return res
    if mode < 0.75:
        sizes = rnd.choice(L12)
    else:
        sizes = rnd.choice(list(rtab.partitions(12, rnd.randint(2, 5))))
    level = rnd.randint(1, K)
    tot = sum(sizes)
    if tot < 12:
        if level == 1:
            if len(sizes) < 5:
                sizes = sizes + (12 - tot,)
                return lay_struct(rnd, A, 5, K, level, sizes, 0)
            level = 2
            if K < 2:
                rand_tree(rnd, A, 5, K, res, 1, rnd.random())
                return res
        return lay_struct(rnd, A, 5, K, level, sizes, 12 - tot)
    return lay_struct(rnd, A, 5, K, level, sizes, 0)


def gen_h7(rnd):
    """heavy at 7; the twelve elements T_7 + b_0 laid out modulo the powers of 5; S_7 congruent to b_0 to some depth"""
    idx = list(range(17))
    perm = idx[:]
    rnd.shuffle(perm)
    T, S = perm[:11], perm[11:]
    a7 = rnd.choice([1, 1, 1, 2])
    l7 = rnd.randint(1, a7)
    r7 = lay_struct(rnd, idx, 7, a7, l7, H7, 0, classes=[T] + [[s] for s in S])
    K = rnd.choice([1, 2, 2, 2, 3])
    b0 = S[0]
    r5 = lay5_A(rnd, T + [b0], K)
    for s in S[1:]:
        j = K if rnd.random() < 0.8 else rnd.randint(0, K)
        r5[s] = (r5[b0] % (5 ** j) + (5 ** j) * rnd.randrange(5 ** (K - j))) % (5 ** K)
    parts = [(5 ** K, [r5[e] for e in idx]), (7 ** a7, [r7[e] for e in idx])]
    others(rnd, parts, (0.5, 0.5, 0.5))
    return crt(parts, 17)


N5 = [((12, 2, 1, 1, 1), 0), ((11, 3, 1, 1, 1), 0), ((9, 5, 1, 1, 1), 0), ((12, 1, 1, 1, 1), 1), ((11, 1, 1, 1, 1), 2),
      ((13, 1, 1, 1), 1), ((10, 4, 1, 1, 1), 0), ((7, 7, 1, 1, 1), 0), ((9, 3, 3, 1, 1), 0), ((13, 2, 1, 1), 0),
      ((5, 3, 3, 3, 3), 0), ((3, 3, 3, 3, 3), 2), ((1, 1, 1, 1, 1), 12), ((7, 5, 3, 1, 1), 0), ((9, 2, 2, 2, 2), 0),
      ((7, 4, 2, 2, 2), 0)]
N7 = [((10, 2) + (1,) * 5, 0), ((9, 3) + (1,) * 5, 0), ((10,) + (1,) * 6, 1), ((9,) + (1,) * 6, 2), ((7, 5) + (1,) * 5, 0),
      ((11,) + (1,) * 5, 1), ((7, 3, 3, 1, 1, 1, 1), 0), ((5, 5, 3, 1, 1, 1, 1), 0), ((1,) * 7, 10), ((12,) + (1,) * 5, 0),
      ((3,) + (1,) * 6, 8), ((7,) + (1,) * 6, 4), ((5, 3, 3, 3, 1, 1, 1), 0), ((3, 3, 3, 3, 3, 1, 1), 0),
      ((4,) + (1,) * 6, 7), ((3, 3) + (1,) * 5, 6)]


def lay_near(rnd, p, a_max, heavy, near, pnear):
    idx = list(range(17))
    if rnd.random() < pnear:
        sizes, R = rnd.choice(near)
        if len(sizes) < p:
            sizes = sizes + (R,) if R else sizes
            a = rnd.randint(1, a_max)
            level = rnd.randint(1, a)
            R = 0
        elif R:
            a = rnd.randint(2, max(2, a_max))
            level = rnd.randint(2, a)
        else:
            a = rnd.randint(1, a_max)
            level = rnd.randint(1, a)
        return a, lay_struct(rnd, idx, p, a, level, sizes, R, deeper=0.7)
    a = rnd.randint(1, a_max)
    level = rnd.randint(1, a)
    return a, lay_struct(rnd, idx, p, a, level, heavy, 0, deeper=0.7)


def gen_h5h7(rnd):
    """heavy at 5 and at 7 with every position of the single elements, and near misses of both"""
    idx = list(range(17))
    a5, r5 = lay_near(rnd, 5, 3, H5, N5, 0.35)
    a7, r7 = lay_near(rnd, 7, 2, H7, N7, 0.35)
    # sometimes tie the 5-layout to the 7-layout: the single elements of 7 in one class of 5
    parts = [(5 ** a5, [r5[e] for e in idx]), (7 ** a7, [r7[e] for e in idx])]
    others(rnd, parts)
    return crt(parts, 17)


G7 = [((2,) * 7, 3), ((3,) + (2,) * 6, 2), ((4,) + (2,) * 6, 1), ((3, 3) + (2,) * 5, 1), ((5,) + (2,) * 6, 0),
      ((4, 3) + (2,) * 5, 0), ((3, 3, 3) + (2,) * 4, 0)]


def gen_g7(rnd, shape=None):
    """a full group of 7 without a single element; residues modulo 5^K from a small pool, classes of 7 often uniform"""
    idx = list(range(17))
    sizes, R = rnd.choice(G7) if shape is None else shape
    perm = idx[:]
    rnd.shuffle(perm)
    classes = []
    pos = 0
    for s in sizes:
        classes.append(perm[pos:pos + s])
        pos += s
    outside = perm[pos:]
    if R:
        a7, l7 = 2, 2
    else:
        a7 = rnd.choice([1, 1, 2])
        l7 = rnd.randint(1, a7)
    r7 = lay_struct(rnd, idx, 7, a7, l7, sizes, R, classes=classes)
    if R >= 2 and rnd.random() < 0.8:      # the outside elements in one class modulo 49
        for e in outside[1:]:
            r7[e] = r7[outside[0]]
    K = rnd.choice([1, 1, 2])
    q = 5 ** K
    low = 5 ** (K - 1)
    base = rnd.randrange(low)
    dg = list(range(5))
    rnd.shuffle(dg)
    val5 = [base + d * low for d in dg]        # five residues forming a full group at level K
    r5 = {}
    style = rnd.random()
    for cl in classes:
        s = len(cl)
        t = rnd.random()
        if s == 2:
            pat = [val5[0], val5[0]] if (style < 0.5) == (t < 0.85) else [val5[3], val5[4]]
            if t > 0.95:
                pat = [rnd.choice(val5), rnd.choice(val5)]
        elif s == 3:
            pat = rnd.choice([[val5[0], val5[1], val5[2]], [val5[0]] * 3, [val5[0], val5[0], val5[1]],
                              [val5[1], val5[2], val5[0]], [rnd.choice(val5) for _ in range(3)]])
        elif s == 4:
            pat = rnd.choice([[val5[3], val5[4], val5[0], val5[0]], [val5[0]] * 4, [val5[1], val5[2], val5[3], val5[4]],
                              [val5[0], val5[0], val5[1], val5[1]], [val5[3], val5[4], val5[1], val5[1]],
                              [rnd.choice(val5) for _ in range(4)]])
        else:
            pat = rnd.choice([[val5[0], val5[1], val5[2], val5[3], val5[4]], [val5[0]] * 3 + [val5[1], val5[2]],
                              [val5[0]] * 5, [val5[0]] * 3 + [val5[3], val5[4]], [val5[0], val5[0], val5[1], val5[2], val5[3]],
                              [rnd.choice(val5) for _ in range(5)]])
        rnd.shuffle(pat)
        for e, v in zip(cl, pat):
            r5[e] = v
    for e in outside:
        r5[e] = val5[0] if rnd.random() < 0.8 else rnd.randrange(q)
    if rnd.random() < 0.3:
        e = rnd.choice(idx)
        r5[e] = rnd.randrange(q)
    parts = [(q, [r5[e] for e in idx]), (7 ** a7, [r7[e] for e in idx])]
    others(rnd, parts, (0.2, 0.2, 0.2))
    return crt(parts, 17)


FREE = [(5, 7, 11, 13, 17), (25, 7, 11, 13, 17), (5, 49, 11, 13), (25, 49), (125, 7), (5, 7, 121), (5, 7, 169), (5, 7, 11, 13, 289),
        (25, 49, 11), (5, 49, 13, 17), (121, 169), (289, 5, 7), (125, 49), (625, 7), (25, 7, 13), (5, 343), (25, 121, 7),
        (5, 7, 11, 169, 17), (25, 49, 17)]


def gen_free(rnd):
    """random trees at every prime, moduli prime to 3 (with 25, 125, 625, 49, 343, 121, 169, 289)"""
    idx = list(range(17))
    mods = rnd.choice(FREE)
    parts = []
    for q in mods:
        p = [x for x in (5, 7, 11, 13, 17) if q % x == 0][0]
        a = 0
        t = q
        while t > 1:
            t //= p
            a += 1
        res = {e: 0 for e in idx}
        rand_tree(rnd, idx, p, a, res, 1, rnd.random())
        parts.append((q, [res[e] for e in idx]))
    return crt(parts, 17)


def gen_two7(rnd):
    """two full groups at one level of 7 (modulus 49), with layouts of 5 from a small pool"""
    idx = list(range(17))
    perm = idx[:]
    rnd.shuffle(perm)
    s1 = rnd.choice([7, 7, 8, 9, 10])
    s2 = rnd.choice([x for x in (7, 8, 9, 10) if s1 + x <= 17])
    G1, G2, rest = perm[:s1], perm[s1:s1 + s2], perm[s1 + s2:]
    r7 = {}
    cls7 = rnd.sample(range(7), 3)
    for G, c in ((G1, cls7[0]), (G2, cls7[1])):
        digs = list(range(7))
        rnd.shuffle(digs)
        for j, e in enumerate(G):
            d = digs[j] if j < 7 else digs[0] if rnd.random() < 0.7 else rnd.choice(digs)
            r7[e] = c + 7 * d
    for e in rest:
        r7[e] = cls7[2] + 7 * (0 if rnd.random() < 0.8 else rnd.randrange(7))
    K = rnd.choice([1, 2])
    q = 5 ** K
    pool = [rnd.randrange(q) for _ in range(rnd.choice([1, 2, 2, 3, 5]))]
    if rnd.random() < 0.5:
        low = 5 ** (K - 1)
        b = rnd.randrange(low)
        pool = [b + d * low for d in range(5)]
    r5 = {e: rnd.choice(pool) if rnd.random() < 0.9 else rnd.randrange(q) for e in idx}
    if rnd.random() < 0.5:
        for G in (G1, G2):
            for e in G[:7]:
                r5[e] = pool[0]
    parts = [(q, [r5[e] for e in idx]), (49, [r7[e] for e in idx])]
    return crt(parts, 17)


def gen_sq(rnd):
    """moduli with 121, 169 or 289: the structures of 11, 13, 17 at level 1 or 2 of a tree of depth 2"""
    idx = list(range(17))
    a5, r5 = lay_near(rnd, 5, 1, H5, N5, 0.3)
    a7, r7 = lay_near(rnd, 7, 1, H7, N7, 0.3)
    parts = [(5 ** a5, [r5[e] for e in idx]), (7 ** a7, [r7[e] for e in idx])]
    deep = rnd.choice([11, 13, 17])
    table = {11: [(H11, 0), ((5, 3) + (1,) * 9, 0), ((3, 3, 3) + (1,) * 8, 0), ((5,) + (1,) * 10, 2), ((1,) * 11, 6),
                  ((3, 3) + (1,) * 9, 2), ((3,) + (1,) * 10, 4), ((4, 4) + (1,) * 9, 0), ((6,) + (1,) * 10, 1)],
             13: [(H13, 0), ((3, 3) + (1,) * 11, 0), ((3,) + (1,) * 12, 2), ((1,) * 13, 4), ((4,) + (1,) * 12, 1)],
             17: [(H17, 0)]}
    for q in (11, 13, 17):
        if q == deep:
            r = rnd.random()
            if r < 0.8:
                sizes, R = rnd.choice(table[q]) if rnd.random() < 0.6 else table[q][0]
                level = 2 if R else rnd.randint(1, 2)
                res = lay_struct(rnd, idx, q, 2, level, sizes, R, deeper=0.7)
            else:
                res = {e: 0 for e in idx}
                rand_tree(rnd, idx, q, 2, res, 1, rnd.random())
            parts.append((q * q, [res[e] for e in idx]))
        elif rnd.random() < 0.6:
            res = lay_struct(rnd, idx, q, 1, 1, table[q][0][0], 0)
            parts.append((q, [res[e] for e in idx]))
    return crt(parts, 17)


from two7gen import gen_two7b
GENS = {'h7': gen_h7, 'h5h7': gen_h5h7, 'g7': gen_g7, 'free': gen_free, 'two7': gen_two7,
        'two7b': lambda rnd: gen_two7b(rnd, crt), 'sq': gen_sq}


def run_family(name, seed, seconds):
    rnd = random.Random(seed)
    stats, fails = {}, []
    t0 = time.time()
    k = 0
    while time.time() - t0 < seconds:
        B, n = GENS[name](rnd)
        check17(B, n, stats, fails, name)
        k += 1
    report(name, seed, k, stats, fails)


def report(name, seed, k, stats, fails):
    print('%s seed %d: %d multisets of seventeen elements, failures: %d' % (name, seed, k, len(fails)))
    for key in sorted(x for x in stats if x != 'struct'):
        v = stats[key]
        if isinstance(v, tuple):
            print('   largest %s: %s%s' % (key, v[0], ('   at %s' % (v[1],)) if v[1] and key in (
                'N, not heavy at 5', 'N_7, heavy at 5, not at 7') else ''))
        else:
            print('   %s: %d' % (key, v))
    st = stats.get('struct', {})
    print('   structures met (prime, sizes, R): %d' % len(st))
    for q in (7, 11, 13, 17):
        rows = sorted(((TQ[q][(s, R)], v, s, R) for (qq, s, R), v in st.items() if qq == q), reverse=True)
        print('   level of %d: bound, largest met, structure:' % q, [(b, v, s, R) for b, v, s, R in rows if b or v][:60])


# ---------------------------------------------------------------- eleven elements at powers of 5 (Lemma A11)
def check11(B, n, stats, fails):
    ms = MS(B, n)
    assert ms.m == 11 and set(ms.fac) <= {5}
    a = ms.fac.get(5, 0)
    sets = {k: ms.bad({5: k} if k else {}) for k in range(a + 1)}
    P5 = EMPTY
    for k in sets:
        P5 = np.union1d(P5, sets[k])
    c = 2 * len(P5)
    non = [k for k in sets if len(sets[k])]
    h = heavy_level(ms, 5, (7, 1, 1, 1, 1))

    def F(msg):
        fails.append((msg, list(B), n))
        print('FAILURE', msg, list(B), n, flush=True)

    if len(non) > 1:
        F('A11: two levels with a signing: %s' % non)
    if c > 70 or (c == 70) != bool(h):
        F('A11: |P5| = %d, structure: %s' % (c, h))
    if h and (not np.array_equal(P5, sets[h]) or not is_named(ms, P5, singles_at(ms, 5, h))):
        F('A11: P5 is not the named event')
    if not h and c > 60:
        F('A11: |P5| = %d without the structure' % c)
    for k in range(1, a + 1):
        fg = ms.full_groups(5, k)
        if fg:
            key = (tuple(sorted((g[0] for g in fg), reverse=True)), 11 - sum(sum(g[0]) for g in fg))
            v = 2 * len(sets[k])
            if v > T5_11[key]:
                F('A11: level %d has %d, the first tool gives %d for %s' % (k, v, T5_11[key], key))
            st = stats.setdefault('struct', {})
            if v > st.get(key, -1):
                st[key] = v
        elif len(sets[k]):
            F('A11: a signing at a level that is not live')
    stats['max'] = max(stats.get('max', 0), c)
    if not h:
        stats['max without'] = max(stats.get('max without', 0), c)
    else:
        stats['with the structure'] = stats.get('with the structure', 0) + 1
    return c


def shapes(m, depth):
    """all tree shapes of m elements in the 5-tree of the given depth (classes unordered): nested tuples"""
    if depth == 0:
        return [m]
    out = []
    sub = {}

    def subs(r):
        if r not in sub:
            sub[r] = shapes(r, depth - 1)
        return sub[r]

    def rec(parts, i, cur):
        if i == len(parts):
            out.append(tuple(cur))
            return
        # equal parts in non-decreasing order of the index of their shape, to avoid repeats
        lst = subs(parts[i])
        start = 0
        if i > 0 and parts[i] == parts[i - 1]:
            start = cur[-1][1]
        for j in range(start, len(lst)):
            cur.append((lst[j], j))
            rec(parts, i + 1, cur)
            cur.pop()

    for k in range(1, 6):
        for parts in rtab.partitions(m, k):
            rec(parts, 0, [])
    return [tuple(x[0] for x in sh) for sh in out]


def build_shape(sh, depth, base=0, mult=1):
    if depth == 0:
        return [base] * sh
    res = []
    for d, sub in enumerate(sh):
        res += build_shape(sub, depth - 1, base + d * mult, mult * 5)
    return res


def run_a11(seed, seconds):
    rnd = random.Random(seed)
    stats, fails = {}, []
    t0 = time.time()
    counts = {}
    for depth in (1, 2):
        shs = shapes(11, depth)
        k = 0
        for sh in shs:
            B = build_shape(sh, depth)
            check11(B, 5 ** depth, stats, fails)
            k += 1
        counts[depth] = (k, len(shs))
    print('a11: every tree shape of eleven elements modulo 5: %d of %d; modulo 25: %d of %d; failures so far: %d' % (
        counts[1] + counts[2] + (len(fails),)), flush=True)
    # depth 3 and 4: random shapes; and random residues (not canonical) to test that only the shape matters
    k3 = 0
    while time.time() - t0 < seconds:
        a = rnd.choice([2, 3, 3, 4])
        idx = list(range(11))
        res = {e: 0 for e in idx}
        if rnd.random() < 0.5:
            rand_tree(rnd, idx, 5, a, res, 1, rnd.random())
        else:
            sizes = rnd.choice([(7, 1, 1, 1, 1), (5, 3, 1, 1, 1), (3, 3, 3, 1, 1), (5, 1, 1, 1, 1), (1, 1, 1, 1, 1),
                                (3, 3, 1, 1, 1), (3, 1, 1, 1, 1), (6, 2, 1, 1, 1), (2, 2, 2, 2, 2), (4, 2, 2, 2, 1)])
            R = 11 - sum(sizes)
            level = rnd.randint(2 if R else 1, a)
            res = lay_struct(rnd, idx, 5, a, level, sizes, R, deeper=0.8)
        check11([res[e] for e in idx], 5 ** a, stats, fails)
        k3 += 1
    print('a11 seed %d: further %d random multisets of eleven elements on Z_25, Z_125, Z_625; failures: %d' % (seed, k3, len(fails)))
    print('   largest |P5|: %d; largest without ((7,1,1,1,1);0): %d; with the structure: %d' % (
        stats['max'], stats['max without'], stats.get('with the structure', 0)))
    st = stats['struct']
    print('   by structure of a live level (bound of the first tool, largest met):',
          sorted(((T5_11[k], v, k) for k, v in st.items() if T5_11[k] or v), reverse=True))
    print('   structures of live levels met: %d, of which the first tool gives 0 for %d (largest met there: %d)' % (
        len(st), sum(1 for k in st if T5_11[k] == 0), max([v for k, v in st.items() if T5_11[k] == 0] + [0])))


def run_a11x(seed, seconds):
    """every tree shape of eleven elements modulo 125 (three levels), as far as the time allows, in a random order"""
    rnd = random.Random(seed)
    stats, fails = {}, []
    t0 = time.time()
    shs = shapes(11, 3)
    rnd.shuffle(shs)
    k = 0
    for sh in shs:
        if time.time() - t0 > seconds:
            break
        check11(build_shape(sh, 3), 125, stats, fails)
        k += 1
    print('a11x seed %d: tree shapes of eleven elements modulo 125: %d of %d done; failures: %d' % (seed, k, len(shs), len(fails)))
    print('   largest |P5|: %d; largest without ((7,1,1,1,1);0): %d; with the structure: %d' % (
        stats['max'], stats['max without'], stats.get('with the structure', 0)))
    st = stats['struct']
    print('   by structure of a live level (bound of the first tool, largest met):',
          sorted(((T5_11[k2], v, k2) for k2, v in st.items() if T5_11[k2] or v), reverse=True))


# ---------------------------------------------------------------- every layout of the twelve elements (heavy at 7)
def run_lay12(seed, seconds):
    """heavy at 7 on Z_(7*25): T_7 + b_0 runs over EVERY tree shape of twelve elements modulo 25, b_0 over every
    kind of leaf (class modulo 25) of the shape; S_7 congruent to b_0 modulo 25"""
    stats, fails = {}, []
    t0 = time.time()
    shs = shapes(12, 2)
    k = 0
    done = 0
    above = {}
    for sh in shs:
        if time.time() - t0 > seconds:
            break
        A5 = build_shape(sh, 2)
        seen = set()
        for pos in range(12):
            r = A5[pos]
            kind = (sum(1 for x in A5 if x == r), sum(1 for x in A5 if x % 5 == r % 5), tuple(sorted(sh[r % 5])) if True else 0)
            if kind in seen:
                continue
            seen.add(kind)
            T = [A5[j] for j in range(12) if j != pos]
            r5 = T + [r] * 6
            r7 = [0] * 11 + [1, 2, 3, 4, 5, 6]
            B, n = crt([(25, r5), (7, r7)], 17)
            c, cN, hs = check17(B, n, stats, fails, 'lay12')
            k += 1
            if c[7] > 924:
                above[sh] = c[7]
        done += 1
    print('lay12: %d of %d tree shapes of twelve elements modulo 25 done, %d multisets of seventeen elements on Z_175, failures: %d' % (
        done, len(shs), k, len(fails)))
    print('   shapes with |N_7| above 924:', sorted(((v, s) for s, v in above.items()), reverse=True)[:40], ' number:', len(above))
    report('lay12', seed, k, stats, fails)


# ---------------------------------------------------------------- search
def run_search(kind, seed, seconds):
    """hill climbing with restarts on the exact count: 'N' (|N| on Z_(25*7*11*13*17)), 'N7' (|N_7| on Z_(49*25)),
    'N7h5' (|N_7| with the heavy structure of 5 kept, on Z_(25*49)), 'Nnot5' (|N| among multisets not heavy at 5)"""
    rnd = random.Random(seed)
    stats, fails = {}, []
    t0 = time.time()
    if kind in ('N', 'Nnot5'):
        mods = [25, 7, 11, 13, 17]
    else:
        mods = [25, 49]
    best_all = []
    evals = 0
    idx = list(range(17))

    def value(parts):
        nonlocal evals
        B, n = crt(parts, 17)
        c, cN, hs = check17(B, n, stats, fails, 'search ' + kind)
        evals += 1
        if kind == 'N':
            return cN
        if kind == 'Nnot5':
            return cN if not hs[0] else -1
        if kind == 'N7':
            return c[7]
        return c[7] if hs[0] else -1

    while time.time() - t0 < seconds:
        # start
        parts = []
        for q in mods:
            p = [x for x in (5, 7, 11, 13, 17) if q % x == 0][0]
            a = 1 if q == p else 2
            r = rnd.random()
            if kind == 'N7h5' and p == 5:
                res = lay_struct(rnd, idx, 5, 2, rnd.randint(1, 2), H5, 0, deeper=0.7)
            elif r < 0.5:
                heavy = {5: H5, 7: H7, 11: H11, 13: H13, 17: H17}[p]
                if p == 5 and (kind == 'Nnot5' or rnd.random() < 0.5):
                    heavy = rnd.choice([(11, 3, 1, 1, 1), (9, 5, 1, 1, 1), (9, 2, 2, 2, 2), (7, 4, 2, 2, 2), (9, 3, 3, 1, 1)])
                res = lay_struct(rnd, idx, p, a, rnd.randint(1, a), heavy, 0, deeper=0.7)
            else:
                res = {e: 0 for e in idx}
                rand_tree(rnd, idx, p, a, res, 1, rnd.random())
            parts.append((q, [res[e] for e in idx]))
        cur = value(parts)
        stall = 0
        while stall < 60 and time.time() - t0 < seconds:
            j = rnd.randrange(len(parts))
            q, res = parts[j]
            new = res[:]
            mv = rnd.random()
            e = rnd.randrange(17)
            if mv < 0.4:
                new[e] = rnd.randrange(q)
            elif mv < 0.8:
                new[e] = res[rnd.randrange(17)]
            else:
                f = rnd.randrange(17)
                new[e], new[f] = new[f], new[e]
            if new == res:
                continue
            trial = parts[:j] + [(q, new)] + parts[j + 1:]
            v = value(trial)
            if v >= cur:
                if v > cur:
                    stall = 0
                else:
                    stall += 1
                parts, cur = trial, v
            else:
                stall += 1
        best_all.append(cur)
    print('search %s seed %d: %d starts, %d exact counts, failures: %d; best of each start, largest first: %s' % (
        kind, seed, len(best_all), evals, len(fails), sorted(best_all, reverse=True)[:25]))
    report('search ' + kind, seed, evals, stats, fails)


if __name__ == '__main__':
    name, seed, seconds = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    if name == 'a11':
        run_a11(seed, seconds)
    elif name == 'a11x':
        run_a11x(seed, seconds)
    elif name == 'lay12':
        run_lay12(seed, seconds)
    elif name.startswith('search-'):
        run_search(name.split('-', 1)[1], seed, seconds)
    else:
        run_family(name, seed, seconds)
