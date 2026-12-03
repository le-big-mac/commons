# refrun3.py -- side numbers: the rows (597,3,1) and (599,2) of 601; the count of first splits of 201..602;
# the family (11,11) of Ef at 602 term by term; the numbers below 18 that the table takes.
from fractions import Fraction as Fr
from reflib import Num, Fam, splits, up6, ubar

T = Num(602)
M = T.M
m = 601
res = T.odd_row((597, 3, 1))
print('601, (597,3,1): row %s; number of (O6) (the smaller of S\' and (R5) - E) %s; NU + S\' alone %s; NU + (R5) - E alone %s'
      % (up6(Fr(T.NU[m] + res[1], M[m])), up6(Fr(T.NU[m] + res[2], M[m])), up6(Fr(T.NU[m] + res[3], M[m])),
         up6(Fr(T.NU[m] + T.R5(597, 3) - T.Eq((597, 3, 1), 1), M[m]))))
r2 = T.odd_row((599, 2))
print('601, (599,2): row %s; with Remark O7 %s' % (up6(Fr(T.NU[m] + r2[1], M[m])), up6(Fr(T.NU[m] + r2[2], M[m]))))
r4 = T.odd_row((597, 4))
print('601, (597,4): row %s; with Remark O7 %s' % (up6(Fr(T.NU[m] + r4[1], M[m])), up6(Fr(T.NU[m] + r4[2], M[m]))))
# the largest NU + S' alone over the rows (a, c, 1), a, c odd, at every odd m from 201 to 601
best = (Fr(-1), None)
n = 0
for mm in range(201, 602, 2):
    for c in range(1, (mm - 1) // 2 + 1, 2):
        a = mm - 1 - c
        if a % 2 == 0:
            continue
        n += 1
        v = Fr(T.NU[mm] + T.Sp(a, c, 1), M[mm])
        if v > best[0]:
            best = (v, (mm, a, c))
print('rows (a, c, 1), a, c odd, of every odd m from 201 to 601: %d; largest NU(m) + (bound for S\') over M(m): %s at %s'
      % (n, up6(best[0]), best[1]))
print('first splits of the sizes 201 to 602:', sum(1 for mm in range(201, 603) for _ in splits(mm)))
print('first splits of the sizes 18 to 200:', sum(1 for mm in range(18, 201) for _ in splits(mm)))
F = Fam(T, 602)
print('Ef (11,11) at 602: nu %s + A %s + III %s = %s; ubar(591) %s, R(602,11) %s, R(602,22) %s, PP(11,11) = %d'
      % (up6(T.nu), up6(F.A(11, 11)), up6(F.F('Ef', (11, 11))[0] - T.nu - F.A(11, 11)), up6(F.F('Ef', (11, 11))[0]),
         up6(ubar(591)), up6(F.R[11]), up6(F.R[22]), T.PP(11, 11)))
print('b(1..17):', [T.b[r] for r in range(1, 18)])
print('largest NP(r)/Z(r), even r <= 200: %s at %d' % (lambda t: (up6(t[0]), t[1]))(max((Fr(T.NP[r], T.Z[r]), r) for r in range(2, 201, 2))))
print('largest NU(r)/M(r), odd r from 25 to 199: %s at %d' % (lambda t: (up6(t[0]), t[1]))(max((Fr(T.NU[r], M[r]), r) for r in range(25, 200, 2))))
print('RESULT: done')
