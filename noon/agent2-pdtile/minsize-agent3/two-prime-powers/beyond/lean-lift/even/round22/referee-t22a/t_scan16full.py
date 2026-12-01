# Referee: the complete scan in the row (16,4,2): X = 27 * (T16's best sixteen), Y = four equal elements, Z = two equal elements on Z_25515,
# Y = 1, Z = 2 modulo 729, ALL residues of Y and of Z modulo 5 and modulo 7 (1225 multisets).  Every count exact.
import time
from cnt import *
import t_rows
from t_rows import check, crt, FAILS
from climb import outcount, X16
n = 25515; X = [27*x for x in X16]; t0 = time.time(); res = []
for y5 in range(5):
    for z5 in range(5):
        for y7 in range(7):
            for z7 in range(7):
                B = X + [crt([(729, 1), (5, y5), (7, y7)])]*4 + [crt([(729, 2), (5, z5), (7, z7)])]*2
                c = outcount(B, n); assert c <= 130622, (B, c)       # the sharper number of the report for a class of two equal elements
                res.append((c, y5, z5, y7, z7, B))
res.sort(key=lambda t: -t[0])
hist = {}
for t in res: hist[t[0]] = hist.get(t[0], 0) + 1
print('scan16full:', len(res), 'multisets in %.0f seconds; the largest counts outside F_0 with the number of multisets:' % (time.time() - t0), sorted(hist.items(), reverse=True)[:8])
print('the five largest with (y mod 5, z mod 5, y mod 7, z mod 7):', [t[:5] for t in res[:5]])
for t in res[:2]: check(t[5], n, 'scan16full best', want=(16, 4, 2))
import numpy as np
def sprime(B, n):
    j0, classes = split3(B, n)
    a, c = half_sums(range(2*H)); F0 = (a[:, None] + c[None, :]) == 0
    II = None
    for d in divisors(n):
        if v3(d) == j0:
            M = bad_matrix(B, d); II = M if II is None else (II | M)
    sums = []
    for cl in classes:
        x, y = half_sums(cl); sums.append(x[:, None] + y[None, :])
    EQ = (sums[0] == sums[1]) & (sums[1] == sums[2])
    return int((II & ~F0 & ~EQ).sum())
sp = sorted(((sprime(t[5], n), t[0], t[1:5], t[5]) for t in res), key=lambda u: (-u[0], -u[1]))
assert sp[0][0] <= 2720
print('the largest rest of II in the scan:', sp[0][0], 'in', sum(1 for u in sp if u[0] == sp[0][0]), 'multisets; the one of them with the largest total:', sp[0][1], sp[0][2])
check(sp[0][3], n, 'scan16full, largest rest of II', want=(16, 4, 2))
print('FAILURES:', len(FAILS))
