"""R1444: Statement Z14 on multisets X of fourteen elements by themselves (all 2^14 signings, exact): Z_0(X) = the signings
outside F_0(X) that are bad at some d = 3^v e | n, v >= 1, 3 not | e, and at no divisor of this e (p22.ZC with j = 0).
ASSERTED: the table of the caps (T14's Theorem A14: third column for two classes, sum of the second and third for three
classes; 420 + 8 + 152 for (10,2,2)) has its largest entry 580 at (10,2,2) and 570 next; and for every multiset
|Z_0(X)| <= the cap of its 3-split.
usage: t_z14.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import lib22, p22
CAP = {(14,): 0, (13, 1): 0, (12, 2): 308, (12, 1, 1): 330, (11, 3): 468, (11, 2, 1): 0, (10, 4): 240, (10, 3, 1): 276, (10, 2, 2): 420 + 8 + 152,
       (9, 5): 570, (9, 4, 1): 254, (9, 3, 2): 176 + 252, (8, 6): 316, (8, 5, 1): 260, (8, 4, 2): 460 + 96, (8, 3, 3): 276 + 172, (7, 7): 462,
       (7, 6, 1): 280, (7, 5, 2): 104 + 256, (7, 4, 3): 312 + 216, (6, 6, 2): 450 + 120, (6, 5, 3): 260 + 232, (6, 4, 4): 494 + 72, (5, 5, 4): 338 + 192}
assert len(CAP) == 24 and max(CAP.values()) == 580 == CAP[(10, 2, 2)] and sorted(CAP.values())[-2] == 570
print('the 24 caps: largest 580 at (10,2,2), next 570 at %s (asserted)' % [k for k, v in CAP.items() if v == 570])
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
NAMED = [(945, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]), (945, [300, 300, 312, 312, 549, 549, 861, 861, 897, 897, 898, 898, 908, 908])]
def near():
    n, X = rng.choice(NAMED); X = list(X)
    for _ in range(rng.randint(1, 3)):
        i = rng.randrange(14); r = rng.random()
        if r < 0.3: x = rng.randrange(n)
        elif r < 0.7: p = rng.choice([3, 3, 5, 7]); x = (X[i] + (n // p) * rng.randrange(1, p)) % n
        else: x = X[rng.randrange(14)]
        for jx in [jj for jj in range(14) if X[jj] == X[i]][:rng.choice([1, 2, 2, 2])]: X[jx] = x
    return n, X
def gen():
    n = rng.choice([135, 405, 945, 945, 2835, 315, 525, 1155, 225, 675]); qs = [q for p, q in lib22.ppfac(n)]
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs}; X = []
    while len(X) < 14:
        res = [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in qs]; x, M = 0, 1
        for q, r in res: t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
        X += [x] * min(14 - len(X), rng.choice([1, 2, 2, 2])
)
    return n, X
t0 = time.time(); k = 0; cnt = Counter(); top = {}
while time.time() - t0 < secs:
    if k < len(NAMED): n, X = NAMED[k]; fam = 'named'
    else: fam = ['near', 'gen'][k % 2]; n, X = near() if fam == 'near' else gen()
    k += 1
    j, cl = lib22.split3(X, n); sp = tuple(len(c) for c in cl); z = int(p22.ZC(X, n, 0).sum())
    assert z <= CAP[sp], ('Z14', n, X, sp, z)
    cnt[fam] += 1
    if z > top.get(sp, (-1,))[0]: top[sp] = (z, n, sorted(X))
print('seed %d: %s multisets of fourteen elements in %.0f seconds; |Z_0(X)| <= the cap of the 3-split for each (asserted)' % (seed, dict(cnt), time.time() - t0))
for sp in sorted(top, reverse=True): print('   %s: cap %d, largest |Z_0| met %d (Z_%d %s)' % (sp, CAP[sp], top[sp][0], top[sp][1], top[sp][2] if top[sp][0] >= 500 else '...'))
