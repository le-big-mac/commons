# refrun6.py SIZES... : far out: every family function against the integer row of its first split (my rules, with the sum
# for E formed by recurrence along the row of the large class instead of whole rows of binomial coefficients).
import sys, time
from math import comb
from fractions import Fraction as Fr
from reflib import Num, Fam, families, fam_split, up6


class NumFar(Num):
    def Eq(self, sizes, smin):
        x, y, z = sorted(sizes, reverse=True)
        lim = min(y, z)
        par = x % 2
        s = smin if (smin - par) % 2 == 0 else smin + 1
        if s == 0:
            s = 2
        if s > lim:
            return 0
        k = (x + s) // 2
        cx = comb(x, k)
        ry, rz = self.brow(y), self.brow(z)
        tot = 0
        while s <= lim:
            tot += cx * ry[(y + s) // 2] * rz[(z + s) // 2]
            cx = cx * (x - k) // (k + 1)
            k += 1
            s += 2
        return 2 * tot


sizes = [int(a) for a in sys.argv[1:]]
T = NumFar(max(sizes))
# the recurrence against the whole rows, at small sizes
chk = Num(700)
for sp in ((402, 100, 100), (401, 101, 99), (589, 7, 5), (597, 3, 1), (580, 12, 10)):
    for smin in (1, 2, 3):
        if (smin == 2) != (sp[0] % 2 == 0):
            continue
        assert NumFar.Eq(chk, sp, smin) == Num.Eq(chk, sp, smin), sp
for m in sizes:
    t0 = time.time()
    T._rows = {r: c for r, c in T._rows.items() if r <= 200}
    F = Fam(T, m)
    unit = T.M[m]
    below = 0; above = 0; n = 0
    best = (Fr(-1), None); bestrow = (Fr(-1), None)
    for kind, p in families(m % 2):
        n += 1
        sp = fam_split(m, kind, p)
        f, fos = F.F(kind, p)
        if m % 2 == 0:
            row = T.even_row(sp)[1]
            tot = T.NP[m] + row
            if f * unit < tot:
                below += 1
            if f > T.U:
                above += 1
        else:
            res = T.odd_row(sp)
            tot = T.NU[m] + res[1]
            if f * unit < tot or fos * unit < T.NU[m] + res[2]:
                below += 1
            if f > T.W or fos > T.V:
                above += 1
        if f > best[0]:
            best = (f, sp)
        if Fr(tot, unit) > bestrow[0]:
            bestrow = (Fr(tot, unit), sp)
    print('m = %d: families %d; below the integer row: %d; above the bound: %d; largest F %s at %s; largest integer row %s at %s; seconds %.0f'
          % (m, n, below, above, up6(best[0]), best[1], up6(bestrow[0]), bestrow[1], time.time() - t0))
    sys.stdout.flush()
print('RESULT: done')
