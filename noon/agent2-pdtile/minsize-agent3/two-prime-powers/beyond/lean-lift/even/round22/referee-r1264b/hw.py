"""Referee: the weights of Lemma B22 (2) for EVERY place of the four elements of Z, from the definition: A one full group
(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2) modulo 5 on Z_5; N_5 = the signings outside sum 0 that are bad at 5 (cnt.py);
for each of the 1820 sets Z of four elements the sum of w(tau) + 1, w = C(6, (6 + tau)/2), tau = minus the sum on Z;
grouped by the vector of the numbers of elements of Z in the five classes.  Also the arithmetic of Theorem R1264."""
import itertools
from math import comb
import numpy as np
import cnt

for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    A = [c for c, s in enumerate(sizes) for _ in range(s)]
    b5 = cnt.bad_at(A, 5)
    f0 = set(cnt.bad_at(A, 1).tolist())
    n5 = [i for i in b5.tolist() if i not in f0]
    # every signing of N_5 has five equal class sums +-2
    for i in n5:
        s = [0] * 5
        for j, c in enumerate(A):
            s[c] += 1 if (i >> j) & 1 else -1
        assert len(set(s)) == 1 and abs(s[0]) == 2
    byvec = {}
    for Z in itertools.combinations(range(16), 4):
        tot = 0
        for i in n5:
            tau = -sum(1 if (i >> j) & 1 else -1 for j in Z)
            tot += comb(6, (6 + tau) // 2) + 1
        vec = tuple(sum(1 for j in Z if A[j] == c) for c in range(5))
        byvec.setdefault(vec, set()).add(tot)
    assert all(len(v) == 1 for v in byvec.values())
    vals = {k: next(iter(v)) for k, v in byvec.items()}
    mx = max(vals.values()); mn = min(vals.values())
    print(sizes, ': |N_5| =', len(n5), '; vectors of Z:', len(vals), '; largest weight', mx, 'at', sorted(k for k, v in vals.items() if v == mx),
          '; least', mn, '; second largest', sorted(set(vals.values()))[-2])
print('118*21 =', 118 * 21, '; 78*21 =', 78 * 21, '; 96*21 =', 96 * 21, '; 8*21 =', 8 * 21, '; 2088+168 =', 2088 + 168, '; 2478+544 =', 2478 + 544, '; 2256+544 =', 2256 + 544)
E = sum(comb(12, (12 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
print('|E| =', E, '; signings of sum 0:', comb(22, 11), '; 836930 - C(22,11) =', 836930 - comb(22, 11))
for name, a, s, nn in (('theorem', 18672, 3022, 8206), ('R4 with R4\' ', 18672, 3400, 8206), ('N16\'', 18672, 2800, 8206), ('not (6,4,4,4,4)', 18672, 3022, 7998), ('A22 (b)', 18432, 3022, 8206),
                       ('(R4) as it stands in T20 (3536)', 18672, 3536, 8206)):
    row = E + a + s + nn
    print(name, ':', row, row + comb(22, 11), 836930 - row - comb(22, 11))
# (R4) and Remark R4' for the sizes (12,6,4)
NP = {18: 544, 16: 136, 10: 2}; M = {12: 924, 6: 20, 4: 6}
x, y, z = 12, 6, 4
tX = NP[x + y] * NP[x + z] // 2; tY = NP[x + y] * NP[y + z] // 2; tZ = NP[x + z] * NP[y + z] // 2
uX = min(tX, NP[x + y] * M[z], NP[x + z] * M[y]); uY = min(tY, NP[x + y] * M[z], NP[y + z] * M[x]); uZ = min(tZ, NP[x + z] * M[y], NP[y + z] * M[x])
print('(R4) as it stands:', min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ)), '; Remark R4\':', min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY), '; 21*136+544 =', 21 * 136 + 544)
print('6*3152+3400+8206 =', 6 * 3152 + 3400 + 8206, '; 6*3215+3022+8206 =', 6 * 3215 + 3022 + 8206, '; 131498-100980 =', 131498 - 100980, '; 6*(3704-3112) =', 6 * (3704 - 3112), '; 134810-131498 =', 134810 - 131498)
print('(R2) for (12,6,4):', (924 + 154) * (20 + 2) * (6 + 0) - 924 * 20 * 6, '; 100980+31416+3400+8206 =', 100980 + 31416 + 3400 + 8206, '; 100980+6*3704+3400+8206 =', 100980 + 6 * 3704 + 3400 + 8206)
print('gap: 130880-128582 =', 130880 - 128582, '= (18672-18432) + (11228-9170) =', 18672 - 18432, '+', 3022 + 8206 - 9170)
