# t_class.py: Lemma R and its equality case (Lemma R=) against exact ranks.
#  usage: t_class.py exh15 | t_class.py struct g seed seconds
import sys, time, random, itertools
import numpy as np
from tl import *

def check(O, S, g, rng, stats, kind):
    O = sorted(set(O))
    rk, basis = rank_and_relations(O, g)
    A = A_of(O, basis, S, g)
    low = 1 + sum(p - 2 for p in A)
    stats['sets'] += 1; stats['kind'][kind] = stats['kind'].get(kind, 0) + 1
    if rk < low:
        stats['fail'] += 1; print('LEMMA R FAILS', g, O, rk, A)
    full = (A == set(S))
    eq = full and rk == 1 + sum(p - 2 for p in S)
    tree, info = is_tree_minus(O, basis, S, g, rng) if basis else (False, None)
    if full: stats['full'] += 1
    if eq:
        stats['eq'] += 1; stats['eqkind'][kind] = stats['eqkind'].get(kind, 0) + 1
        if not tree:
            stats['fail'] += 1; print('EQUALITY SET THAT IS NOT A TREE', g, O, rk, info)
    if tree and not eq:
        stats['fail'] += 1; print('TREE WITHOUT EQUALITY', g, O, rk, A)
    if full and not eq:
        ex = rk - (1 + sum(p - 2 for p in S))
        stats['excess'][ex] = stats['excess'].get(ex, 0) + 1
    return eq

def newstats():
    return dict(sets=0, full=0, eq=0, fail=0, kind={}, eqkind={}, excess={})

if sys.argv[1] == 'exh':
    g = int(sys.argv[2]); sizes = [int(x) for x in sys.argv[3].split(',')]
    S = sorted(set(factor(g))); rng = random.Random(5); st = newstats(); neq = {}
    for k in sizes:
        c = 0
        for O in itertools.combinations(range(g), k):
            if check(list(O), S, g, rng, st, 'size %d' % k): c += 1
        neq[k] = c
    print('Z_%d, every subset of the sizes %s: %d sets; A(O) = all primes in %d; equality in Lemma R (with A(O) = all primes) in %d, by size %s; failures %d' % (g, sizes, st['sets'], st['full'], st['eq'], neq, st['fail']))
    print('  rank excess over the least rank among the sets with A(O) = all primes that are not equality sets: %s' % dict(sorted(st['excess'].items())))
    print('  expected number of trees minus multiple points: crosses with centre: %d, without: %d' % (g, g))
    sys.exit()

g = int(sys.argv[2]); seed = int(sys.argv[3]); secs = float(sys.argv[4])
S = sorted(set(factor(g))); n = len(S); rng = random.Random(seed); st = newstats()
gg, w = crt_weights(S)
res = lambda z: to_res(z, S, g, w)
t0 = time.time()
def linept(p, z):
    i = S.index(p)
    return [tuple(t if j == i else z[j] for j in range(n)) for t in range(p)]
while time.time() - t0 < secs:
    kind = rng.choice(['tree', 'tree', 'tree-N', 'tree-N', 'tree+pt', 'tree-simple', 'apart', 'twodir', 'extra-line', 'combo', 'combo', 'combo3', 'block'])
    lines = random_tree(S, rng, rng.choice(['rand', 'rand', 'cross', 'crowd', 'path']))
    T = set().union(*[set(L) for L in lines.values()])
    multi = [z for z in T if sum(1 for p in lines if z in lines[p]) >= 2]
    if kind == 'tree': O = T
    elif kind == 'tree-N':
        k = rng.randrange(1, len(multi) + 1); O = T - set(rng.sample(multi, k))
    elif kind == 'tree+pt':
        z = tuple(rng.randrange(p) for p in S); O = T | {z}
        if rng.random() < .5: O -= set(rng.sample(multi, 1))
    elif kind == 'tree-simple':
        simple = [z for z in T if z not in multi]; O = T - {rng.choice(simple)}
    elif kind == 'apart':
        O = set()
        for p in S: O |= set(linept(p, tuple(rng.randrange(q) for q in S)))
    elif kind == 'twodir':
        p = rng.choice(S); q = rng.choice([x for x in S if x != p])
        O = set(T) - set(lines[p]); z = rng.choice(sorted(O)); O |= set(linept(q, z))
    elif kind == 'extra-line':
        O = set(T); z = rng.choice(sorted(O)); p = rng.choice(S)
        z2 = list(z); j = rng.randrange(n); z2[j] = (z2[j] + 1) % S[j]
        O |= set(linept(p, tuple(z2) if rng.random() < .5 else z))
    elif kind in ('combo', 'combo3'):
        # support of a random combination of lines through points of the earlier ones (directions may repeat)
        k = n + rng.randrange(0, 3) if kind == 'combo' else n
        a = {}
        pts = [tuple(rng.randrange(p) for p in S)]
        for _ in range(k):
            p = rng.choice(S); z = rng.choice(pts); c = rng.choice([1, -1, 1, -1, 2, -2])
            for y in linept(p, z): a[y] = a.get(y, 0) + c
            pts = list(a.keys())
        O = set(y for y, v in a.items() if v != 0)
    else:  # block: (rows x columns two-block structure in two primes) at one point of the others, plus lines
        p, q = rng.sample(S, 2); i, j = S.index(p), S.index(q)
        base = [rng.randrange(x) for x in S]
        r1 = set(rng.sample(range(p), rng.randrange(1, 3))); c1 = set(rng.sample(range(q), rng.randrange(1, 3)))
        O = set()
        for x in range(p):
            for y in range(q):
                if (x in r1) != (y in c1):
                    z = list(base); z[i] = x; z[j] = y; O.add(tuple(z))
        for pp in S:
            if pp not in (p, q): O |= set(linept(pp, rng.choice(sorted(O))))
    if not O or len(O) > 60: continue
    check([res(z) for z in O], S, g, rng, st, kind)
print('Z_%d (primes %s), seed %d: %d sets by kind %s' % (g, S, seed, st['sets'], dict(sorted(st['kind'].items()))))
print('  A(O) = all primes in %d; equality in Lemma R in %d, by kind %s; failures %d' % (st['full'], st['eq'], dict(sorted(st['eqkind'].items())), st['fail']))
print('  rank excess among the other sets with A(O) = all primes: %s' % dict(sorted(st['excess'].items())))
