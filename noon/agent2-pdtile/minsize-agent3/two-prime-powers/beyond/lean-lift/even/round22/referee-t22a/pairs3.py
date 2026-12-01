# Referee, second look: statement 23 on built classes: C with 3-split (10,2,2) at level 1 from palettes, K of six elements in one class modulo 3^deep.
import sys, time, random
from pairs2 import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); best = {}; k = 0; cases = {}
mods = [243, 729, 405, 1215, 945, 2835, 567]
def cls(n, sz, base, deep, npal3, pairs=0.8):
    q3 = 3**v3(n); rest = n // q3
    pal = rng.sample(range(rest), rng.randint(1, min(rest, 3)))
    pal3 = rng.sample(range(q3 // 3**deep), rng.randint(1, min(q3 // 3**deep, npal3))); A = []
    while len(A) < sz:
        x3 = (base + 3**deep*rng.choice(pal3)) % q3; xr = rng.choice(pal)
        x = next(y for y in range(x3, n, q3) if y % rest == xr)
        A += [x]*(2 if sz - len(A) >= 2 and rng.random() < pairs else 1)
    return A
while time.time() - t0 < secs:
    n = rng.choice(mods)
    C = cls(n, 10, 0, 1, 4) + cls(n, 2, 1, 1, 1, pairs=rng.choice([1.0, 1.0, 0.0])) + cls(n, 2, 2, 1, 1, pairs=rng.choice([1.0, 1.0, 0.0]))
    deep = rng.randint(1, v3(n) - 1); K = cls(n, 6, rng.randrange(3**deep), deep, 3)
    mv = moves_of(n, keep3=True)
    cur, cap, case = count_case('p146', C, K, n); k += 1; assert cur <= cap, (n, C, K, cur, cap, case)
    for step in range(40):
        C2, K2 = list(C), list(K); A = K2 if rng.random() < 0.6 else C2
        v = rng.choice(A); idx = [i for i, x in enumerate(A) if x == v]
        if len(idx) > 1 and rng.random() < 0.3: idx = idx[:1]
        w = (v + rng.choice(mv)) % n
        for i in idx: A[i] = w
        c2, cap2, case2 = count_case('p146', C2, K2, n); k += 1; cases[case2] = cases.get(case2, 0) + 1
        assert c2 <= cap2, (n, C2, K2, c2, cap2, case2)
        if c2/cap2 > best.get(case2, (0,))[0]: best[case2] = (c2/cap2, c2, cap2, n, sorted(C2), sorted(K2))
        if c2*cap >= cur*cap2: C, K, cur, cap, case = C2, K2, c2, cap2, case2
        if time.time() - t0 > secs: break
print('p146 on built classes: seed', seed, ':', k, 'pairs of classes counted in %.0f seconds; no pair above the number of its case; pairs by case:' % (time.time() - t0), cases)
for case, v in sorted(best.items(), key=lambda kv: -kv[1][0])[:8]:
    print('   case %-34s largest share %.4f: %d of %d   Z_%d %s %s' % (case, v[0], v[1], v[2], v[3], v[4], v[5]))
