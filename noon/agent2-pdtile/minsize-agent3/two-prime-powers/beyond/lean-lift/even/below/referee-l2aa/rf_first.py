# Referee's run 1: the table facts that parts 3.2 and 3.4 use; F at 602 and at 601 for every family.
import sys, time
from fractions import Fraction as Fr
from rf_lib import *

t0 = time.time()
# ---- table facts
u0 = [r for r in range(2, 201, 2) if TB[r] < Z(r)]
print('(U0) b(r) >= Z(r), even r from 2 to 200: failures', u0)
assert not u0
u3 = [r for r in range(3, 200, 2) if TOS[r] > TB[r]]
print('(U3) os(r) <= b(r), odd r from 3 to 199: failures', u3)
assert not u3
print('b(r) > (3/4) M(r), odd r <= 199:', [r for r in range(1, 200, 2) if 4 * TB[r] > 3 * M(r)])
print('os(r) > (11/20) M(r), odd r from 3 to 199:', [r for r in range(3, 200, 2) if 20 * TOS[r] > 11 * M(r)])
print('even table numbers all even (b, NP):', all(TB[r] % 2 == 0 and TNP[r] % 2 == 0 for r in range(2, 201, 2)),
      '; odd (b, os from 3, NU):', all(TB[r] % 2 == 0 and TNU[r] % 2 == 0 for r in range(1, 200, 2)) and all(TOS[r] % 2 == 0 for r in range(3, 200, 2)))
mx = max(range(2, 201, 2), key=lambda r: Fr(TB[r] - Z(r), Z(r)))
print('largest O(r)/Z(r), even r <= 200:', dec(Fr(TB[mx] - Z(mx), Z(mx))), 'at', mx)
print('NP(26) =', TNP[26], ' NP(22) =', TNP[22], ' ratio NP(26)/145308 =', float(Fr(TNP[26], 145308)))
# signs of the constants of F
neg = []
for c in range(2, 201, 2):
    if Fr(5, 4) * beta(c) - zeta(c) < 0: neg.append(('F2', c))
for y in range(2, 199, 2):
    for z in range(2, y + 1, 2):
        if y + z <= 200:
            if zeta(y + z) - 2 * zeta(y) * zeta(z) + Fr(5, 4) * beta(y) * beta(z) < 0: neg.append(('F4', y, z))
            if zeta(y + z) < zeta(y) * zeta(z): neg.append(('F6', y, z))
for y in range(3, 198, 2):
    for z in range(3, y + 1, 2):
        if y + z <= 200:
            if zeta(y + z) - 2 * c_(y) * c_(z) < 0: neg.append(('G3', y, z))
for x in range(2, 197, 2):
    if omega(x) < 0: neg.append(('omega', x))
for z in range(3, 200, 2):
    if q_(z) < 0 or beta(z) < sig(z): neg.append(('q', z))
print('negative constants among those of F2, F4, G3, F6b, F3:', neg)
assert not neg

# ---- the families at the first size
fe = fam_even(); fo = fam_odd()
from collections import Counter
print('families, even m:', sorted(Counter(k for k, _ in fe).items()), len(fe), len(set(fe)))
print('families, odd m:', sorted(Counter(k for k, _ in fo).items()), len(fo), len(set(fo)))
best = {}
for kind, fam in fe:
    f = F_even(kind, fam, 602)
    assert f <= UB, (kind, fam, float(f))
    if kind not in best or f > best[kind][0]: best[kind] = (f, fam)
for k in ('F2', 'F3', 'F4', 'F6a', 'F6b'):
    print('  %-4s largest F(602) %s at %s' % (k, dec(best[k][0]), best[k][1]))
print('all 10000 F(602) <= 1/4: asserted;', round(time.time() - t0, 1), 's')
bestn = {}; besto = {}
g2e_over = []
for kind, fam in fo:
    f, g = F_odd(kind, fam, 601)
    assert f <= WB and g <= VB, (kind, fam, float(f), float(g))
    assert g <= f
    if kind == 'G2e' and f > VB: g2e_over.append(fam)
    if kind not in bestn or f > bestn[kind][0]: bestn[kind] = (f, fam)
    if kind not in besto or g > besto[kind][0]: besto[kind] = (g, fam)
for k in ('G2e', 'G2o', 'G3', 'G4a', 'G4b'):
    print('  %-4s largest F(601): number %s at %s; (O6) %s at %s' % (k, dec(bestn[k][0]), bestn[k][1], dec(besto[k][0]), besto[k][1]))
print('families of G2e whose number F(601) is above 11/20 (they need Remark O7):', g2e_over)
print('all 10000 F(601): number <= 3/4 and (O6) <= 11/20: asserted;', round(time.time() - t0, 1), 's')
# the limit of each F (every R -> 1, ubar -> 0.190110): is any family above its constant in the limit?  (not needed; a look)
print('F6a (11,11) at 602:', dec(F_even('F6a', (11, 11), 602)), ' its exact row at 602:',
      dec(Fr(row_even(Nums(), (580, 11, 11)), M(602))))
