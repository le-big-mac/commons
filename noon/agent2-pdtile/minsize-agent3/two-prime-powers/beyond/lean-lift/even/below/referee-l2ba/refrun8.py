# refrun8.py -- the kinds Ef and Od1 (cap A): the family function against the integer row formed with (R6) ALONE
# (without (R6'')), at 601, 602, 1001, 1002: F must not be below it; how close are they.
from fractions import Fraction as Fr
from reflib import Num, Fam, families, fam_split, up6
T = Num(1002)
for m in (601, 602, 1001, 1002):
    F = Fam(T, m)
    unit = T.M[m]
    worst = Fr(-1); below = 0; n = 0; exactA = 0
    for kind, p in families(m % 2):
        if kind not in ('Ef', 'Od1'):
            continue
        n += 1
        y, z = p
        x = m - y - z
        NU, NP, M, Z, O, b = T.NU, T.NP, T.M, T.Z, T.O, T.b
        r6 = min(NU[x + y] * min(NU[x + z] // 2, M[z] + NP[y + z] // 2, 2**z),
                 NU[x + z] * min(NU[x + y] // 2, M[y] + NP[y + z] // 2, 2**y))
        if kind == 'Ef':
            row = T.NP[m] + r6 + Z[x] * T.PP(y, z) + O[x] * O[y] * O[z]
        else:
            row = T.NU[m] + r6 + b[x] * b[y] * b[z]
        f = F.F(kind, p)[0]
        d = f - Fr(row, unit)
        if d < 0:
            below += 1
        worst = max(worst, d)
    print('m = %d: families of the cap A (%s): %d; F below the row with (R6) alone: %d; largest F - row: %s'
          % (m, 'Ef' if m % 2 == 0 else 'Od1', n, below, up6(worst)))
print('RESULT: done')
