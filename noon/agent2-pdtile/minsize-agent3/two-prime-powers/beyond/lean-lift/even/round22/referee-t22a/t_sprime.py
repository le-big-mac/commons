# Referee: a sharper S' in the row (16,4,2) when the class of two is two EQUAL elements:
# |S'| <= 4 a + 6 b, a + b <= 544, b <= 2 * 136 (see the report); so |S' with sigma(Z) = 0| <= 1632 and |S'| <= 2720.
import sys, time, random
import numpy as np
from cnt import *
from t_rows import crt, gen
from climb import X16
def sprime_split(B, n):
    j0, classes = split3(B, n)
    assert tuple(len(c) for c in classes) == (16, 4, 2)
    a, c = half_sums(range(2*H)); F0 = (a[:, None] + c[None, :]) == 0
    II = None
    for d in divisors(n):
        if v3(d) == j0:
            M = bad_matrix(B, d); II = M if II is None else (II | M)
    sums = []
    for cl in classes:
        x, y = half_sums(cl); sums.append(x[:, None] + y[None, :])
    EQ = (sums[0] == sums[1]) & (sums[1] == sums[2])
    Sp = II & ~F0 & ~EQ
    zeq = B[classes[2][0]] == B[classes[2][1]]
    return int((Sp & (sums[2] == 0)).sum()), int((Sp & (sums[2] != 0)).sum()), zeq
rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
best0 = best2 = best = 0; k = 0; keq = 0; bestne = 0
n = 25515; X = [27*x for x in X16]
cands = []
for y5 in range(5):
    for z5 in range(5):
        for y7 in range(7):
            for z7 in range(7):
                cands.append((n, X + [crt([(729, 1), (5, y5), (7, y7)])]*4 + [crt([(729, 2), (5, z5), (7, z7)])]*2))
rng.shuffle(cands)
mods = [945, 2835, 8505, 10395, 4725]
while time.time() - t0 < secs:
    if cands and rng.random() < 0.5: nn, B = cands.pop()
    else:
        nn = rng.choice(mods); B = gen(nn, (16, 4, 2), rng, pbreak=rng.choice([0.0, 0.0, 0.2]))
        if tuple(len(c) for c in split3(B, nn)[1]) != (16, 4, 2): continue
    s0, s2, zeq = sprime_split(B, nn); k += 1
    assert s0 + s2 <= 3264 and s2 <= 4*544, (nn, B, s0, s2)
    if zeq:
        keq += 1
        assert s0 <= 1632 and s0 + s2 <= 2720, (nn, B, s0, s2)
        best0 = max(best0, s0); best2 = max(best2, s2); best = max(best, s0 + s2)
    else: bestne = max(bestne, s0 + s2)
print('t_sprime: %d multisets with first split (16,4,2) in %.0f seconds, %d of them with the class of two of two equal elements: for these the largest |S-prime with sigma(Z) = 0| %d (bound 1632), with sigma(Z) != 0: %d (bound 2176), |S-prime| %d (bound 2720); the others: largest |S-prime| %d (bound 3264); no assertion failed' % (k, time.time() - t0, keq, best0, best2, best, bestne))
