"""Tests of result.md on random multisets of nine elements, every count from the definition (all 512 signings,
EVERY divisor of the modulus).  usage: test_main.py seed seconds
Asserted for each multiset B on Z_n, n = 3^a 5^b 7^c (times 11 or 13 now and then):
 (T1) live levels: at most 4 for 3, 2 for 5, 1 for 7, none for 11, 13;
 (T2) Bad = X3 u L5 u L7, where X3 = bad at some 3^i, L5 = bad at some 3^i 5^j with j the FIRST live level of 5,
      L7 = bad at some 3^i 5^j' 7^k with k the live level of 7; the event of a second live level of 5 is empty;
 (T3) |X3| <= 512 * (term of Proposition 3 for the first split), |L5| <= 512 * lambda, |L7| <= 512 * lambda;
 (T4) the theorem: B critical => exactly 96 bad signings; otherwise at most 94."""
import sys, time, random
from lib import *

seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); m = 9; t0 = time.time()
DMAX = [int(x) for x in sys.argv[3:6]] if len(sys.argv) > 3 else [3, 2, 2]      # largest depths of the trees of 3, 5, 7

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

TOPS3 = [(7, 1, 1), (7, 1, 1), (7, 1, 1), (3, 3, 3), (5, 3, 1), (6, 3), (7, 2)]
TOPS5 = [(5, 1, 1, 1, 1), (5, 1, 1, 1, 1), (5, 1, 1, 1, 1), (3, 3, 1, 1, 1), (4, 2, 1, 1, 1), (3, 2, 2, 1, 1), (2, 2, 2, 2, 1)]
TOPS7 = [(3, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1), (2, 2, 1, 1, 1, 1, 1)]
tab = {}; nall = 0; ncrit = 0; n94 = 0; nlive57 = 0; maxnon = 0; kinds = {'random': 0, 'directed': 0}; nextra = 0
while time.time() - t0 < limit:
    directed = rng.random() < 0.5; kinds['directed' if directed else 'random'] += 1
    a3, a5, a7 = rng.randint(1, DMAX[0]), rng.randint(1, DMAX[1]), rng.randint(1, DMAX[2])
    r3 = rand_tree(3, a3, rng.choice(TOPS3) if directed and rng.random() < 0.8 else None)
    r5 = rand_tree(5, a5, rng.choice(TOPS5) if directed and rng.random() < 0.8 else None)
    r7 = rand_tree(7, a7, rng.choice(TOPS7) if directed and rng.random() < 0.6 else None)
    mods = [3 ** a3, 5 ** a5, 7 ** a7]; res = [r3, r5, r7]; extra = None
    if rng.random() < 0.08:
        extra = rng.choice((11, 13)); mods.append(extra); res.append(rand_tree(extra, 1)); nextra += 1
    n = 1
    for q in mods: n *= q
    B = [crt([r[e] for r in res], mods)[0] for e in range(m)]
    bd = bad_all(B, n); Bad = union(bd.values(), m); cnt = int(Bad.sum()); nall += 1
    lv3, lv5, lv7 = live_levels(B, 3, a3), live_levels(B, 5, a5), live_levels(B, 7, a7)
    assert len(lv3) <= 4 and len(lv5) <= 2 and len(lv7) <= 1
    if extra: assert live_levels(B, extra, 1) == []
    X3 = union([bd[3 ** i] for i in range(0, a3 + 1)], m)
    L5 = {j: union([bd[3 ** i * 5 ** j] for i in range(a3 + 1)], m) for j in lv5}
    L7 = {k: union([bd[3 ** i * 5 ** j * 7 ** k] for i in range(a3 + 1) for j in range(a5 + 1)], m) for k in lv7}
    if len(lv5) == 2: assert not L5[lv5[1]].any(), B
    U = X3.copy()
    if lv5: U |= L5[lv5[0]]
    if lv7: U |= L7[lv7[0]]
    assert (U == Bad).all(), (B, n)
    s3 = first_split(B, 3, a3)[1]
    st5 = full_structure(B, 5, lv5[0]) if lv5 else None; st7 = full_structure(B, 7, lv7[0]) if lv7 else None
    assert int(X3.sum()) <= 512 * T3(s3), (B, n)
    b5 = lam(*st5) if lv5 else 0; b7 = lam(*st7) if lv7 else 0
    if lv5: assert int(L5[lv5[0]].sum()) <= 512 * b5, (B, n)
    if lv7: assert int(L7[lv7[0]].sum()) <= 512 * b7, (B, n)
    crit = s3 == (7, 1, 1) and st5 == ((5, 1, 1, 1, 1), 0) and st7 == ((3, 1, 1, 1, 1, 1, 1), 0)
    if crit: assert cnt == 96, (B, n, cnt); ncrit += 1
    else:
        assert cnt <= 94, (B, n, cnt); maxnon = max(maxnon, cnt); n94 += cnt == 94
    if lv5 and lv7: nlive57 += 1
    key = (s3, st5, st7); old = tab.get(key, (0, 0)); tab[key] = (max(old[0], cnt), old[1] + 1)
print('seed', seed, 'largest depths of the trees of 3, 5, 7:', DMAX)
print('seed', seed, 'multisets of nine elements:', nall, '(random trees: %d, with directed first levels: %d; with a prime 11 or 13: %d)' % (kinds['random'], kinds['directed'], nextra))
print('with live levels of both 5 and 7:', nlive57, '; critical:', ncrit, '(each exactly 96 bad signings)')
print('not critical: largest number of bad signings met:', maxnon, '; multisets with exactly 94:', n94)
print('structures met (first split of 3; first live level of 5; live level of 7):', len(tab))
print('the 25 with the largest count met:  [count met, bound in 1/512 = sum of the three bounds, multisets]')
rows = sorted(tab.items(), key=lambda kv: -kv[1][0])
for key, (mx, k) in rows[:25]:
    bound = 512 * (T3(key[0]) + (lam(*key[1]) if key[1] else 0) + (lam(*key[2]) if key[2] else 0))
    print('   ', key, mx, bound, k)
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
