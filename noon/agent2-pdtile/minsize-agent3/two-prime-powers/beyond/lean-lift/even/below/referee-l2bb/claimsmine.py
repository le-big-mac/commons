# claimsmine.py -- referee: three side numbers of the text's part 0, item 2 (what the bound 11/20 for os needs),
# by my own rule functions; and the first form of (f')2b
from reflib import *
load_table()
m = 601
unit = M(m)
k, row, osn = odd_row((599, 2))
print('601, row (599,2): row', dec_up(Fr(NU(m) + row, unit)), '; number of (O6) with Remark O7', dec_up(Fr(NU(m) + osn, unit)))
k, row, osn = odd_row((597, 3, 1))
print('601, row (597,3,1): kind', k, 'row', dec_up(Fr(NU(m) + row, unit)), '; number of (O6)', dec_up(Fr(NU(m) + osn, unit)),
      '; NU + (R5)', dec_up(Fr(NU(m) + R5(597, 3), unit)))
for mm, cl in ((207, (202, 5)), (201, (199, 1, 1)), (207, (201, 3, 3))):
    k, row, osn = odd_row(cl)
    print(mm, 'row', cl, ': row', dec_up(Fr(NU(mm) + row, M(mm))), '; number of (O6)', dec_up(Fr(NU(mm) + osn, M(mm))))
PI = Fr(314159, 100000)
ths, ws, vs = Fr(5, 4), Fr(4, 5), Fr(os_(25), M(25))
K3 = (ws * ws + 2 * ws * vs - vs * vs) / 2 + (ths - 1) * ws * ws
old2b = NU_BAR + ub(1919) * sqrt_up(Fr(20, 19)) + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
print("(f')2b in its first form:", dec_up(old2b), ' room', dec_up(Fr(1, 4) - old2b))
# the 0.85 of Lemma Uo: the largest constant (in hundredths) with which the estimate (f')2a holds, all else held
r2019 = sqrt_up(Fr(20, 19))
iii = K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019
best = None
for h in range(85, 1200):
    v = NU_BAR + (UA + Fr(h, 100) / 571) * r2019 + iii
    if v <= Fr(1, 4):
        best = h
print("(f')2a holds with the constant in the place of 0.85 up to (hundredths):", Fr(best, 100))
print('RESULT claimsmine printed')
