"""Test of Theorem 7 of result.md (the heavy pair), every count from the definition (all 512 signings, every divisor).
usage: test_heavy.py seed seconds
Random multisets of nine elements on Z_n, n = 3^a 5^b 7^c (a <= 4, b <= 3, c <= 2), built so that the first split of
the 3-tree is (7,1,1) (at a random level, after levels that split nothing) and the first live level of 5 has the
structure (5,1,1,1,1), R = 0; below these levels the trees are random; the tree of 7 is of one of six kinds.
Asserted: X (bad at some 3^i) has exactly 70 signings and is the set of Theorem 7 (a);
          L5 (bad at some 3^i 5^j) has exactly 20 signings and equals 'bad at 5^j';
          L7 as in Theorem 7 (c), (d), (e); X, L5, L7 pairwise disjoint; Bad = X u L5 u L7."""
import sys, time, random
from lib import *

seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); m = 9; t0 = time.time()

def rand_tree(p, depth, top=None, lead=None):
    res = [0] * m; classes = [list(range(m))]
    if top and lead is None: lead = rng.randrange(depth)
    if not top: lead = -1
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

def seven_two_levels(nout, same):
    """modulo 49: a full group of seven single elements (class 0 modulo 7) or of sizes (2,1,..,1), and nout elements outside"""
    perm = list(range(m)); rng.shuffle(perm); r = [0] * m; ds = list(range(7)); rng.shuffle(ds)
    inside = perm[nout:]
    for j, e in enumerate(inside): r[e] = 7 * ds[j % 7]
    if nout == 1: r[perm[0]] = rng.randrange(1, 7) + 7 * rng.randrange(7)
    else:
        g1 = rng.randrange(1, 7); d1 = rng.randrange(7); r[perm[0]] = g1 + 7 * d1
        if same == 'subclass': r[perm[1]] = g1 + 7 * d1
        elif same == 'group': r[perm[1]] = g1 + 7 * ((d1 + rng.randrange(1, 7)) % 7)
        else: r[perm[1]] = (g1 % 6) + 1 + 7 * rng.randrange(7)
    return r

kinds = ['(3,1^6) R=0', '(2,2,1^5) R=0', '(1^7) R=2 same subclass', '(1^7) R=2 same group', '(1^7) R=2 two groups', '(2,1^6) R=1', 'random']
tab = {}; nall = 0
while time.time() - t0 < limit:
    a3, a5 = rng.randint(1, 4), rng.randint(1, 3)
    r3 = rand_tree(3, a3, (7, 1, 1)); r5 = rand_tree(5, a5, (5, 1, 1, 1, 1)); kind = rng.choice(kinds)
    if kind == '(3,1^6) R=0': a7 = rng.randint(1, 2); r7 = rand_tree(7, a7, (3, 1, 1, 1, 1, 1, 1))
    elif kind == '(2,2,1^5) R=0': a7 = rng.randint(1, 2); r7 = rand_tree(7, a7, (2, 2, 1, 1, 1, 1, 1))
    elif kind == 'random': a7 = rng.randint(1, 2); r7 = rand_tree(7, a7)
    elif kind == '(2,1^6) R=1': a7 = 2; r7 = seven_two_levels(1, None)
    else: a7 = 2; r7 = seven_two_levels(2, kind.split()[-1] if kind.split()[-1] != 'groups' else 'two')
    mods = [3 ** a3, 5 ** a5, 7 ** a7]; n = mods[0] * mods[1] * mods[2]
    B = [crt((r3[e], r5[e], r7[e]), mods)[0] for e in range(m)]
    i0, s3 = first_split(B, 3, a3); lv5 = live_levels(B, 5, a5); lv7 = live_levels(B, 7, a7)
    assert s3 == (7, 1, 1) and full_structure(B, 5, lv5[0]) == ((5, 1, 1, 1, 1), 0)
    bd = bad_all(B, n); Bad = union(bd.values(), m); j = lv5[0]
    X = union([bd[3 ** i] for i in range(1, a3 + 1)], m); L5 = union([bd[3 ** i * 5 ** j] for i in range(a3 + 1)], m)
    assert int(X.sum()) == 70 and (X == bd[3 ** i0]).all(), (B, n)
    assert int(L5.sum()) == 20 and (L5 == bd[5 ** j]).all(), (B, n)
    S = signs(m).sum(axis=1)
    assert set(abs(int(x)) for x in S[X]) == {3} and set(abs(int(x)) for x in S[L5]) == {5}
    if lv7:
        k = lv7[0]; L7 = union([bd[3 ** i * 5 ** jj * 7 ** k] for i in range(a3 + 1) for jj in range(a5 + 1)], m)
        st7 = full_structure(B, 7, k)
    else: L7 = np.zeros(1 << m, dtype=bool); st7 = None
    c7 = int(L7.sum())
    if kind == '(3,1^6) R=0': assert st7 == ((3, 1, 1, 1, 1, 1, 1), 0) and c7 == 6 and (L7 == bd[7 ** k]).all()
    elif kind == '(2,2,1^5) R=0': assert st7 == ((2, 2, 1, 1, 1, 1, 1), 0) and c7 <= 2
    elif kind == '(1^7) R=2 same subclass': assert st7 == ((1, 1, 1, 1, 1, 1, 1), 2) and c7 == 4 and (L7 == bd[49]).all()
    elif kind in ('(1^7) R=2 same group', '(1^7) R=2 two groups'): assert st7 == ((1, 1, 1, 1, 1, 1, 1), 2) and c7 == 0
    elif kind == '(2,1^6) R=1': assert st7 == ((2, 1, 1, 1, 1, 1, 1), 1) and c7 == 0
    if c7: assert set(abs(int(x)) for x in S[L7]) <= {7, 1}, (B, n)
    assert not (X & L5).any() and not (X & L7).any() and not (L5 & L7).any(), (B, n)
    assert (Bad == (X | L5 | L7)).all() and int(Bad.sum()) == 90 + c7
    key = (kind, str(st7), c7); tab[key] = tab.get(key, 0) + 1; nall += 1
print('seed', seed, 'multisets with the heavy pair:', nall)
print('[kind of the tree of 7 as built; structure of the live level of 7 found; number of signings in L7]: multisets')
for key, v in sorted(tab.items()): print('   ', key, v)
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
