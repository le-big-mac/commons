"""R1266: what Lemma S1266 (b) takes from T18 (Lemma C18 (5), Lemma N18 (c), (d)), against exact counts: a multiset of
eighteen elements that is NOT large has at most 456 signings in N'; a large one has at most the number of its list, and
at most x (32; 64 for (10,2,2,2,2)) of them outside 'five equal sums'.  usage: t_n18.py n COUNT SEED   (n prime to 3)
Multisets: residues digit by digit for each prime power of n, from the whole range or from a small pool; some with a
forced structure at 5 (five classes with given sizes, a class missed, two classes of five or more that are full groups
one level up)."""
import sys, random
import numpy as np
import lib1266 as L
n, cnt, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
assert n % 3 != 0
rng = random.Random(seed)
LARGE = {(4, 4, 4, 4, 2): (544, 32), (6, 4, 4, 2, 2): (512, 32), (6, 6, 2, 2, 2): (482, 32), (8, 4, 2, 2, 2): (480, 32), (10, 2, 2, 2, 2): (484, 64)}
S18 = L.exactn.Signings(18); AR = np.arange(1 << 18, dtype=np.int32)
def sgm(idxs):
    s = np.zeros(1 << 18, dtype=np.int8)
    for i in idxs: s += (1 - 2 * ((AR >> i) & 1)).astype(np.int8)
    return s
TOT = sgm(range(18)); DS = L.divisors(n)
def group5(A):
    i = 1
    while n % 5 ** i == 0:
        cls = {}
        for x in A: cls[x % 5 ** i] = cls.get(x % 5 ** i, 0) + 1
        if len(cls) > 1: return (i, cls) if len(cls) == 5 else None
        i += 1
    return None
f = L.exactn.factor(n)
best_not = 0; best_at = None; nl = 0; nn = 0; maxx = 0; hist = {}
for it in range(cnt):
    r = [0] * 18; M = 1
    for q, ex in f.items():
        for lev in range(1, ex + 1):
            pool = list(range(q)) if rng.random() < 0.6 else rng.sample(range(q), rng.choice([1, 2, 3, 4]))
            dig = [rng.choice(pool) for _ in range(18)]
            if rng.random() < 0.5:
                for t in range(0, 18, 2): dig[t + 1] = dig[t]          # pairs
            for t in range(18): r[t] += dig[t] * M * q ** (lev - 1)
        M *= q ** ex
    st = rng.random()
    if n % 5 == 0 and st < 0.6:
        # a forced first digit of 5: sizes from a list of five numbers with sum 18 (a 0 = a class missed)
        sizes = rng.choice([(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (6, 6, 6, 0, 0), (6, 6, 4, 2, 0), (10, 8, 0, 0, 0), (5, 5, 4, 4, 0),
                            (5, 5, 5, 3, 0), (6, 4, 4, 4, 0), (8, 6, 4, 0, 0), (5, 5, 2, 2, 4), (5, 5, 5, 2, 1), (3, 3, 4, 4, 4), (6, 6, 5, 1, 0), (10, 5, 3, 0, 0), (5, 5, 6, 2, 0), (9, 9, 0, 0, 0), (7, 5, 2, 2, 2)])
        perm = list(range(5)); rng.shuffle(perm); cl = [q for q, sz in zip(perm, sizes) for _ in range(sz)]
        if rng.random() < 0.5: rng.shuffle(cl)
        for t in range(18): r[t] = r[t] - (r[t] % 5) + cl[t]
    if n % 25 == 0 and 0.6 <= st < 0.9:
        # two levels of 5 forced: the classes modulo 5 with given sizes, and inside each class the second digits with given sizes
        first = rng.choice([(16, 2), (10, 8), (12, 6), (9, 9), (14, 4), (13, 5), (18,), (10, 6, 2), (8, 8, 2), (10, 4, 4), (11, 5, 2), (6, 6, 6)])
        def parts(m):
            if m <= 2: return [m]
            opts = [p for p in [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (2, 2, 2, 2, 2), (4, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (1, 1, 1, 1, 1), (5, 1, 1, 1, 1), (9, 1, 1, 1, 1), (3, 3, 1, 1, 1),
                                (2, 2, 2, 1, 1), (4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (10, 2, 2, 2, 2), (4, 1, 1, 1, 1), (2, 2, 2, 2, 1), (6, 1, 1, 1, 1), (3, 1, 1, 1, 1), (4, 4, 2, 1, 1)] if sum(p) == m]
            if opts and rng.random() < 0.85: return list(rng.choice(opts))
            if m >= 10 and rng.random() < 0.5:      # two full groups cannot sit in one class modulo 25; one subclass, or two
                return [m]
            a = rng.randrange(1, m); return [a, m - a]
        cls1 = list(range(5)); rng.shuffle(cls1); t = 0
        for q1, sz in zip(cls1, first):
            pp = parts(sz); cls2 = list(range(5)); rng.shuffle(cls2)
            for q2, s2 in zip(cls2, pp):
                for _ in range(s2):
                    r[t] = r[t] - (r[t] % 25) + q1 + 5 * q2; t += 1
        assert t == 18
    A = [x % n for x in r]
    a = np.zeros(1 << 18, dtype=bool)
    for d in DS:
        if d == 1: continue
        idx = S18.bad_at(A, d)
        if len(idx): a[idx] = True
    a &= (TOT != 0); npr = int(a.sum())
    g = group5(A); key = tuple(sorted(g[1].values(), reverse=True)) if g else None
    if key in LARGE:
        nl += 1; assert npr <= LARGE[key][0], (A, npr)
        i = g[0]; pure = np.ones(1 << 18, dtype=bool); d0 = None
        for rr in sorted(g[1]):
            cs = sgm([j for j in range(18) if A[j] % 5 ** i == rr])
            if d0 is None: d0 = cs; pure &= (cs != 0)
            else: pure &= (cs == d0)
        out = int((a & ~pure).sum()); assert out <= LARGE[key][1], (A, out); maxx = max(maxx, out)
    else:
        nn += 1; assert npr <= 456, (A, npr)
        if npr > best_not: best_not = npr; best_at = sorted(A)
        hist[npr] = hist.get(npr, 0) + 1
print("T18's numbers for eighteen elements, Z_%d, seed %d: %d multisets: %d large (each at most the number of its list, and at most x outside 'five equal sums': ASSERTED; most outside: %d), %d not large (each |N'| <= 456: ASSERTED)" % (n, seed, cnt, nl, maxx, nn))
print("   largest |N'| of a multiset that is not large: %d, at %s" % (best_not, best_at))
print("   the largest values met among those not large (value: how often): " + ", ".join("%d: %d" % kv for kv in sorted(hist.items(), reverse=True)[:8]))
