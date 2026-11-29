"""Tests of Theorem 2 and of the reduction of Theorem 4 (c), from the definition (all 512 signings, every divisor).
usage: test_type.py seed seconds
For a random multiset B of nine elements on Z_n, n = 3^a 5^b 7^c:
 (U1) a second multiset B' is built from nothing but the pairs (partition modulo p^(i-1), partition modulo p^i) of B
      at its live levels, p = 3, 5, 7: between two live levels the refinement is made again by other non-live levels
      (random splits into at most p - 1 parts, random digits, now and then a level that splits nothing), and the
      subclasses of every group get new random digits.  Asserted: B' has the same live pairs, and the SAME SET of bad
      signings (signing by signing) as B.
 (U2) if B is critical: the multiset on Z_105 made from its three partitions (first split of 3, live level of 5, live
      level of 7) has the same set of bad signings."""
import sys, time, random
from lib import *

seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); m = 9; t0 = time.time()

def rand_tree(p, depth, top=None):
    res = [0] * m; classes = [list(range(m))]; lead = rng.randrange(depth) if top else -1
    for t in range(depth):
        new = []
        for cl in classes:
            u = rng.random(); dig = {}
            if top and t < lead:
                d0 = rng.randrange(p)
                for e in cl: dig[e] = d0
            elif top and t == lead:
                perm = cl[:]; rng.shuffle(perm); ds = list(range(p)); rng.shuffle(ds); j = 0
                for q, size in enumerate(top):
                    for e in perm[j:j + size]: dig[e] = ds[q]
                    j += size
            elif len(cl) == 1 or u < 0.25:
                d0 = rng.randrange(p)
                for e in cl: dig[e] = d0
            elif u < 0.7 and len(cl) >= p:
                perm = cl[:]; rng.shuffle(perm); ds = list(range(p)); rng.shuffle(ds)
                for j, e in enumerate(perm[:p]): dig[e] = ds[j]
                v = rng.random()
                for e in perm[p:]: dig[e] = ds[0] if v < 0.5 else ds[rng.randrange(2)] if v < 0.8 else rng.randrange(p)
            else:
                k = rng.randint(2, min(p, len(cl))); pool = rng.sample(range(p), k)
                for e in cl: dig[e] = rng.choice(pool)
            sub = {}
            for e in cl:
                res[e] += dig[e] * p ** t; sub.setdefault(dig[e], []).append(e)
            new.extend(sub.values())
        classes = new
    return res

def blocks_of(labels):
    bl = {}
    for e in range(m): bl.setdefault(labels[e], []).append(e)
    return list(bl.values())

def rebuild(p, pairs):
    digs = [[] for _ in range(m)]; cur = (0,) * m
    for rho, sigma in pairs:
        if rng.random() < 0.3:                                   # a level that splits nothing
            for bl in blocks_of(cur):
                d0 = rng.randrange(p)
                for e in bl: digs[e].append(d0)
        while cur != rho:                                         # non-live levels: cur is coarser than rho
            bls = blocks_of(cur); todo = [bl for bl in bls if len(set(rho[e] for e in bl)) >= 2]; assert todo
            chosen = [bl for bl in todo if rng.random() < 0.6] or [rng.choice(todo)]
            level = {}
            for bl in bls:
                if bl in chosen:
                    rb = sorted(set(rho[e] for e in bl)); k = rng.randint(2, min(p - 1, len(rb)))
                    while True:
                        asg = {r: rng.randrange(k) for r in rb}
                        if len(set(asg.values())) == k: break
                    ds = rng.sample(range(p), k)
                    for e in bl: level[e] = ds[asg[rho[e]]]
                else:
                    d0 = rng.randrange(p)
                    for e in bl: level[e] = d0
            for e in range(m): digs[e].append(level[e])
            cur = canon([(cur[e], level[e]) for e in range(m)])
        level = {}                                                # the live level
        for bl in blocks_of(rho):
            sb = sorted(set(sigma[e] for e in bl)); ds = rng.sample(range(p), len(sb)); mp = dict(zip(sb, ds))
            for e in bl: level[e] = mp[sigma[e]]
        for e in range(m): digs[e].append(level[e])
        cur = sigma
    depth = len(digs[0])
    return [sum(d * p ** t for t, d in enumerate(digs[e])) for e in range(m)], depth

TOPS3 = [(7, 1, 1), (7, 1, 1), (7, 1, 1), (3, 3, 3), (5, 3, 1), (6, 3), (7, 2)]
TOPS5 = [(5, 1, 1, 1, 1), (5, 1, 1, 1, 1), (5, 1, 1, 1, 1), (3, 3, 1, 1, 1), (4, 2, 1, 1, 1), (3, 2, 2, 1, 1), (2, 2, 2, 2, 1)]
TOPS7 = [(3, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1), (2, 2, 1, 1, 1, 1, 1)]
nall = 0; nbad = 0; ncrit = 0; ndiff_mod = 0; maxdiv = 0; hist = {}
while time.time() - t0 < limit:
    directed = rng.random() < 0.5
    a = {3: rng.randint(1, 3), 5: rng.randint(1, 2), 7: rng.randint(1, 2)}
    res = {3: rand_tree(3, a[3], rng.choice(TOPS3) if directed and rng.random() < 0.8 else None),
           5: rand_tree(5, a[5], rng.choice(TOPS5) if directed and rng.random() < 0.8 else None),
           7: rand_tree(7, a[7], rng.choice(TOPS7) if directed and rng.random() < 0.6 else None)}
    mods = [p ** a[p] for p in (3, 5, 7)]; n = mods[0] * mods[1] * mods[2]
    B = [crt([res[p][e] for p in (3, 5, 7)], mods)[0] for e in range(m)]
    Bad = union(bad_all(B, n).values(), m); cnt = int(Bad.sum())
    pairs = {p: live_pairs(B, p, a[p]) for p in (3, 5, 7)}
    res2 = {}; a2 = {}
    for p in (3, 5, 7): res2[p], a2[p] = rebuild(p, pairs[p])
    mods2 = [p ** a2[p] for p in (3, 5, 7)]; n2 = mods2[0] * mods2[1] * mods2[2]
    B2 = [crt([res2[p][e] for p in (3, 5, 7)], mods2)[0] for e in range(m)]
    for p in (3, 5, 7): assert live_pairs(B2, p, a2[p]) == pairs[p], (B, n, B2, n2)
    bd2 = bad_all(B2, n2); Bad2 = union(bd2.values(), m); maxdiv = max(maxdiv, len(bd2))
    assert (Bad2 == Bad).all(), (B, n, B2, n2)
    nall += 1; nbad += cnt > 0; ndiff_mod += n2 != n; hist[cnt] = hist.get(cnt, 0) + 1
    lv5, lv7 = live_levels(B, 5, a[5]), live_levels(B, 7, a[7]); i0, s3 = first_split(B, 3, a[3])
    if s3 == (7, 1, 1) and lv5 and lv7 and full_structure(B, 5, lv5[0]) == ((5, 1, 1, 1, 1), 0) and full_structure(B, 7, lv7[0]) == ((3, 1, 1, 1, 1, 1, 1), 0):
        r3 = canon([b % 3 ** i0 for b in B]); r5 = canon([b % 5 ** lv5[0] for b in B]); r7 = canon([b % 7 ** lv7[0] for b in B])
        B3 = [crt((r3[e], r5[e], r7[e]), (3, 5, 7))[0] for e in range(m)]
        Bad3 = union(bad_all(B3, 105).values(), m); assert (Bad3 == Bad).all(), (B, n, B3); assert cnt == 96; ncrit += 1
print('seed', seed, 'pairs (B, B\') compared:', nall, '; with at least one bad signing:', nbad, '; with different moduli:', ndiff_mod, '; most divisors of a modulus of B\':', maxdiv)
print('critical B compared with their multiset on Z_105:', ncrit)
print('numbers of bad signings met (number: multisets):', sorted(hist.items()))
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
