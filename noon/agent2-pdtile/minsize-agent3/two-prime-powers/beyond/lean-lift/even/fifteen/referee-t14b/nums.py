r"""Referee: the constants of the row (10,2,2) and of the head of the proof of Theorem A14, recomputed."""
from math import comb
from fractions import Fraction as Fr
S = lambda r, s: comb(r, (r + s) // 2)
want = {(10, 2): 210, (9, 1): 126, (9, 3): 84, (8, 2): 56, (7, 1): 35, (6, 2): 15, (6, 4): 6, (5, 1): 10, (4, 2): 4, (3, 1): 3}
print('signings with a given sum:', all(S(r, s) == v for (r, s), v in want.items()), {k: S(*k) for k in want})
print('sum 0 of fourteen:', comb(14, 7), '; T = 2*S(10,2) =', 2 * S(10, 2), '; 420 + 8 + 152 + 34 =', 420 + 8 + 152 + 34, '; 4*38 =', 4 * 38, '; 420 + 2*8 =', 420 + 16, '; 2*2*40 =', 160)
print('3432 + 614 =', comb(14, 7) + 614, '; share', Fr(comb(14, 7) + 614, 2 ** 14), '; 4038 ->', Fr(4038, 2 ** 14), '; 4044 ->', Fr(4044, 2 ** 14))
print('beta(6), beta(8), beta(10), beta(12) beyond sum 0:', [(m, int(b * 2 ** m) - comb(m, m // 2)) for m, b in ((6, Fr(11, 32)), (8, Fr(39, 128)), (10, Fr(73, 256)), (12, Fr(539, 2048)))])
rows512 = {'(10)': 0, '(9,1)': 0, '(8,2)': 8, '(7,3)': 10 + 8, '(6,4)': 6, '(5,5)': 9 + 1 + 6, '(8,1,1)': 13, '(7,2,1)': 0, '(6,3,1)': 12, '(5,4,1)': 10,
           '(6,2,2)': 15 + 4, '(5,3,2)': 4 + 10, '(4,4,2)': 16, '(4,3,3)': 12 + 6}
thm512 = {'(10)': 1, '(9,1)': 1, '(8,2)': 9, '(7,3)': 19, '(6,4)': 7, '(5,5)': 17, '(8,1,1)': 14, '(7,2,1)': 1, '(6,3,1)': 13, '(5,4,1)': 11, '(6,2,2)': 20, '(5,3,2)': 15, '(4,4,2)': 17, '(4,3,3)': 19}
print('N1 Theorem 5: every row of the proof (II + III, in 512ths) is the number of the theorem less 1:', all(rows512[k] + 1 == thm512[k] for k in rows512))
print('   rows (II u III) outside F0 in signings of 1024, largest first:', sorted(((2 * v, k) for k, v in rows512.items()), reverse=True))
# the pieces of N1's rows recomputed from their products
print('   (6,2,2): 2*P(S6=2)/16*512 =', Fr(2 * S(6, 2), 64) / 16 * 512, '; III: 512/4/32 =', Fr(512, 4 * 32), ' (7,3): X', Fr(5, 32) * Fr(1, 4) / 2 * 512, 'L', Fr(4, 64) * Fr(1, 4) * 512,
      ' (4,3,3): II', Fr(1, 16) * Fr(3, 8) * 512, 'III', Fr(3, 8) * Fr(1, 16) * Fr(1, 2) * 512)
print('partitions of 14 into at most three parts:', sum(1 for a in range(15) for b in range(a + 1) for c in range(b + 1) if a + b + c == 14))
