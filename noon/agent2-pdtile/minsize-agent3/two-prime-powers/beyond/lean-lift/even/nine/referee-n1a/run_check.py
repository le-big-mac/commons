# Referee: the statements of the text asserted on families of multisets (exact counts over all signings).
# usage: run_check.py family seconds seed [extra]
import sys, time, random, itertools
from ref_eng import *

fam = sys.argv[1]
budget = float(sys.argv[2])
seed = int(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()
ctxs = {}


def ctx(n, m):
    if (n, m) not in ctxs:
        ctxs[(n, m)] = (Ctx(n, m), crt_units(n))
    return ctxs[(n, m)]


def perturb(B, n, rng):
    B = list(B)
    r = rng.random()
    if r < 0.5:
        B[rng.randrange(len(B))] = rng.randrange(n)
    elif r < 0.8:
        p = rng.choice(list(factor(n)))
        t = rng.randrange(len(B))
        B[t] = (B[t] + rng.randrange(1, p) * (n // p)) % n
    else:
        t, s = rng.sample(range(len(B)), 2)
        B[t] = B[s]
    return B


st = new_stats()
bymod = {}


def run(B, n):
    c, _ = ctx(n, len(B))
    check(c, B, st)
    bymod[n] = bymod.get(n, 0) + 1


def shuffled(m):
    idx = list(range(m))
    rng.shuffle(idx)
    return idx


if fam == 'ex':  # all multisets of m elements containing 0 on Z_n, part lo..hi of the list
    n, m = int(sys.argv[4]), int(sys.argv[5])
    lo, hi = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (0, None)
    done = True
    for k, comb in enumerate(itertools.combinations_with_replacement(range(n), m - 1)):
        if k < lo:
            continue
        if hi is not None and k >= hi:
            break
        run([0] + list(comb), n)
        if (k & 1023) == 0 and time.time() - t0 > budget:
            done = False
            print('STOPPED BY THE CLOCK after index', k)
            break
    print('exhaustive on Z_%d, m = %d, from index %d: complete = %s' % (n, m, lo, done))
elif fam in ('rand9', 'rand11'):
    m = 9 if fam == 'rand9' else 11
    mods = [15, 21, 45, 63, 75, 105, 135, 147, 225, 315, 525, 735, 945, 1575, 2205, 3675] if m == 9 else \
        [15, 45, 75, 105, 165, 225, 315, 385, 495, 525, 735, 825, 1155, 1575, 3465]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, m)
        comps = {p: rand_tree(list(range(m)), p, a, rng, stay=rng.choice([0.1, 0.3, 0.5]), heavy=rng.choice([0.3, 0.6, 0.9]))
                 for p, a in factor(n).items()}
        B = combine(n, comps, u)
        run(B, n)
        if rng.random() < 0.3:
            run(perturb(B, n, rng), n)
elif fam in ('unif9', 'unif11'):
    m = 9 if fam == 'unif9' else 11
    mods = [15, 21, 33, 35, 45, 63, 75, 105] if m == 9 else [15, 33, 45, 55, 75, 77, 105, 165]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        run([rng.randrange(n) for _ in range(m)], n)
elif fam == 'pat9':  # Theorem 2: the three patterns at random levels, laid across each other at random; near misses
    mods = [105, 315, 525, 735, 945, 1575, 2205, 3675, 4725]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, 9)
        f = factor(n)
        comps = {}
        i3, i5, i7 = shuffled(9), shuffled(9), shuffled(9)
        comps[3] = pattern_tree([i3[:7], i3[7:8], i3[8:9]], 3, f[3], rng.randint(1, f[3]), rng)
        comps[5] = pattern_tree([i5[:5]] + [[t] for t in i5[5:]], 5, f[5], rng.randint(1, f[5]), rng)
        comps[7] = pattern_tree([i7[:3]] + [[t] for t in i7[3:]], 7, f[7], rng.randint(1, f[7]), rng)
        B = combine(n, comps, u)
        run(B, n)
        B2 = perturb(B, n, rng)
        run(B2, n)
        if rng.random() < 0.3:
            run(perturb(B2, n, rng), n)
elif fam == 'lem6':  # heavy structure of 5 with the six elements T u {b0} laid (2,2,2) or (1,1,1)+(1,1,1) on the 3-tree
    mods = [15, 45, 135, 75, 225, 105, 315, 945, 525, 1575]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, 9)
        f = factor(n)
        idx = shuffled(9)
        T, sing = idx[:5], idx[5:]
        b0 = sing[0]
        comps = {}
        comps[5] = pattern_tree([T] + [[t] for t in sing], 5, f[5], rng.randint(1, f[5]), rng)
        A = T + [b0]
        rng.shuffle(A)
        kind = rng.random()
        a = f[3]
        if kind < 0.4 or a == 1:
            # one group (2,2,2) for A at a level j; the three other single elements with b0
            parts = [A[0:2], A[2:4], A[4:6]]
            for part in parts:
                if b0 in part:
                    part.extend(sing[1:])
            comps[3] = pattern_tree(parts, 3, a, rng.randint(1, a), rng)
        elif kind < 0.8:
            # two groups (1,1,1) at level 2 or deeper: first split in two classes, then each splits (1,1,1)
            g1, g2 = A[:3], A[3:]
            res = {}
            d1 = rng.sample(range(3), 2)
            for grp, dg in zip((g1, g2), d1):
                d2 = rng.sample(range(3), 3)
                for t, e in zip(grp, d2):
                    res[t] = dg + 3 * e + (9 * rng.randrange(3 ** (a - 2)) if a > 2 else 0)
            for t in sing[1:]:
                res[t] = res[b0] % 9 + (9 * rng.randrange(3 ** (a - 2)) if a > 2 else 0)
            comps[3] = res
        else:
            comps[3] = rand_tree(list(range(9)), 3, a, rng)
        if 7 in f:
            comps[7] = rand_tree(list(range(9)), 7, f[7], rng, stay=0.1, heavy=0.8)
        B = combine(n, comps, u)
        run(B, n)
        if rng.random() < 0.4:
            run(perturb(B, n, rng), n)
elif fam == 'lem7':  # eleven elements: (9,1,1) at 3, (5,1^6) at 7, (6,2,1,1,1) at 5 laid as in the proof; near misses
    mods = [105, 315, 525, 735, 1575, 1155, 945, 3465]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, 11)
        f = factor(n)
        idx = shuffled(11)
        sing, T = idx[:6], idx[6:]
        u1, u2, t1, t2, t3 = T
        var = rng.random()
        comps = {}
        comps[7] = pattern_tree([T] + [[t] for t in sing], 7, f[7], rng.randint(1, f[7]), rng)
        if var < 0.55 or 0.75 <= var:
            three = [[t for t in idx if t not in (u1, u2)], [u1], [u2]]
        elif var < 0.65:   # near miss: one of the two lone elements is a single element of the 7-structure
            three = [[t for t in idx if t not in (u1, sing[1])], [u1], [sing[1]]]
        else:              # near miss: (8,2,1) or (7,2,2)
            three = [[t for t in idx if t not in (u1, u2, t1)], [u1, t1], [u2]]
        comps[3] = pattern_tree(three, 3, f[3], rng.randint(1, f[3]), rng)
        if var < 0.45:
            five = [sing, [u1, u2], [t1], [t2], [t3]]
        elif var < 0.55:   # near miss at 5
            five = [sing + [t1], [u1, u2], [t2], [t3]]
        elif var < 0.75:
            five = [sing, [u1, u2], [t1], [t2], [t3]]
        elif var < 0.9:    # the heavy structure of 5 beside the heavy structure of 7 (the dangerous case of Theorem 3)
            j5 = shuffled(11)
            five = [j5[:7]] + [[t] for t in j5[7:]]
        else:
            five = None
        if five is None:
            comps[5] = rand_tree(list(range(11)), 5, f[5], rng, stay=0.1, heavy=0.7)
        else:
            comps[5] = pattern_tree(five, 5, f[5], rng.randint(1, f[5]), rng)
        if 11 in f:
            comps[11] = rand_tree(list(range(11)), 11, 1, rng, stay=0.0, heavy=0.2) if rng.random() < 0.5 else \
                dict(zip(range(11), rng.sample(range(11), 11)))
        B = combine(n, comps, u)
        run(B, n)
        if rng.random() < 0.3:
            run(perturb(B, n, rng), n)
elif fam == 'pat11':  # Theorem 4: the four patterns at random levels; near misses
    mods = [1155, 1155, 3465, 5775, 8085]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, 11)
        f = factor(n)
        i3, i5, i7 = shuffled(11), shuffled(11), shuffled(11)
        comps = {}
        comps[3] = pattern_tree([i3[:9], i3[9:10], i3[10:]], 3, f[3], rng.randint(1, f[3]), rng)
        comps[5] = pattern_tree([i5[:7]] + [[t] for t in i5[7:]], 5, f[5], rng.randint(1, f[5]), rng)
        comps[7] = pattern_tree([i7[:5]] + [[t] for t in i7[5:]], 7, f[7], rng.randint(1, f[7]), rng)
        comps[11] = dict(zip(range(11), rng.sample(range(11), 11)))
        B = combine(n, comps, u)
        run(B, n)
        B2 = perturb(B, n, rng)
        run(B2, n)
elif fam == 'str11':  # Lemma 3 (b): structures of 5 for eleven elements built on purpose
    mods = [15, 45, 135, 75, 225, 105, 315, 525, 675]
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        c, u = ctx(n, 11)
        f = factor(n)
        idx = shuffled(11)
        var = rng.random()
        comps = {}
        a = f[3]
        if var < 0.45:
            # ((3,2,2,2,2); 0)
            T0 = idx[:3]
            pairs = [idx[3:5], idx[5:7], idx[7:9], idx[9:11]]
            comps[5] = pattern_tree([T0] + pairs, 5, f[5], rng.randint(1, f[5]), rng)
            w = rng.random()
            if w < 0.35:
                # the pairs and one element of T0 in one class, the two others of T0 in the two other classes
                three = [[t for t in idx if t not in T0[1:]], [T0[1]], [T0[2]]]
                comps[3] = pattern_tree(three, 3, a, rng.randint(1, a), rng)
            elif w < 0.6:
                # each pair split the same way over two classes, T0 over three
                three = [[p[0] for p in pairs] + [T0[0]], [p[1] for p in pairs] + [T0[1]], [T0[2]]]
                comps[3] = pattern_tree(three, 3, a, rng.randint(1, a), rng)
            elif w < 0.8:
                three = [[p[0] for p in pairs] + [T0[0]], [p[1] for p in pairs], [T0[1], T0[2]]]
                comps[3] = pattern_tree(three, 3, a, rng.randint(1, a), rng)
            else:
                comps[3] = rand_tree(list(range(11)), 3, a, rng)
        elif var < 0.7 and f[5] >= 2:
            # two full groups at level 2 of 5
            k1 = rng.choice([5, 6])
            g1, g2 = idx[:k1], idx[k1:]
            res = {}
            d1 = rng.sample(range(5), 2)
            for grp, dg in zip((g1, g2), d1):
                digs = list(range(5)) + [rng.randrange(5) for _ in range(len(grp) - 5)]
                rng.shuffle(digs)
                for t, e in zip(grp, digs):
                    res[t] = dg + 5 * e + (25 * rng.randrange(5 ** (f[5] - 2)) if f[5] > 2 else 0)
            comps[5] = res
            comps[3] = rand_tree(list(range(11)), 3, a, rng)
        else:
            # a structure with a single element drawn at random, R = 0 or R >= 2
            R = rng.choice([0, 0, 0, 2, 3, 4, 6])
            sizes = rng.choice(list(partitions(11 - R, 5))) if 11 - R >= 5 else (1, 1, 1, 1, 1)
            if R == 0 or f[5] == 1:
                parts = []
                pos = 0
                sz = list(sizes)
                if R > 0:
                    sz[0] += R
                for s in sz:
                    parts.append(idx[pos:pos + s])
                    pos += s
                comps[5] = pattern_tree(parts, 5, f[5], rng.randint(1, f[5]), rng)
            else:
                res = {}
                d1 = rng.sample(range(5), 2)
                pos = 0
                digs = rng.sample(range(5), 5)
                for s, e in zip(sizes, digs):
                    for t in idx[pos:pos + s]:
                        res[t] = d1[0] + 5 * e
                    pos += s
                e = rng.randrange(5)
                for t in idx[pos:]:
                    res[t] = d1[1] + 5 * (e if rng.random() < 0.8 else rng.randrange(5))
                comps[5] = res
            comps[3] = rand_tree(list(range(11)), 3, a, rng, stay=0.2, heavy=0.5)
        if 7 in f:
            comps[7] = rand_tree(list(range(11)), 7, f[7], rng)
        B = combine(n, comps, u)
        run(B, n)
        if rng.random() < 0.3:
            run(perturb(B, n, rng), n)
else:
    raise SystemExit('unknown family')

report(st, '%s seed %d' % (fam, seed))
print('by modulus:', sorted(bymod.items()))
print('false positives of the filter (all removed by the exact reduction):', sum(c.falsepos for c, _ in ctxs.values()))
print('seconds: %.0f' % (time.time() - t0))
