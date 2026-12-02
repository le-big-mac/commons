# Referee: two planted FALSE variants, to see that the membership tests of t996.py and t1842.py can fail.
# (1) "for EVERY signing of II the signing (eps|Y, -eps|Z) lies in N'(Y u Z)" (false where the two sums are equal): the family on Z_105.
# (2) "every signing of III outside F_0 has its part on X in Z(X)" (false without "outside N'(B)"): nine times the record of eighteen.
import numpy as np
from rcount import Full, subset_codes, norm_codes
from t1842 import class_sets

B = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9
n = 105
F = Full(B, n)
sizes = [len(c) for c in F.classes]
X = F.classes[sizes.index(6)]
Y, Z = [c for c in F.classes if len(c) == 9]
BY = [B[i] for i in Y]
BZ = [B[i] for i in Z]
NYZ = subset_codes(BY + BZ, n, lambda d: d % 3 != 0)
NpYZ = np.setdiff1d(NYZ, subset_codes(BY + BZ, n, lambda d: d == 1))
R = F.rows(F.II)
rho = norm_codes(np.concatenate([R[:, Y], -R[:, Z]], axis=1))
inside = np.isin(rho, NpYZ)
print('(1) Z_105: signings of II (first sign +):', len(R), '; with rho in N\'(Y u Z):', int(inside.sum()), '; the false variant fails:', not bool(inside.all()),
      '; rho in N(Y u Z) for all:', bool(np.isin(rho, NYZ).all()))

A0 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
B = [9 * a for a in A0] + [1] * 4 + [2] * 2
n = 25515
F = Full(B, n)
X = F.classes[0]
ZX, badX, F0X, NX = class_sets([B[i] for i in X], n)
III0 = F.III & ~F.F0
R = F.rows(III0)
eta = norm_codes(R[:, X])
inside = np.isin(eta, ZX)
inNp = F.Np[np.nonzero(III0)]
print('(2) Z_25515: signings of III outside F_0 (first sign +):', len(R), '; with the part on X in Z(X):', int(inside.sum()),
      '; the false variant fails:', not bool(inside.all()), '; those outside Z(X) all lie in N\'(B):', bool(inNp[~inside].all()),
      '; those outside N\'(B) all have the part in Z(X):', bool(inside[~inNp].all()))
