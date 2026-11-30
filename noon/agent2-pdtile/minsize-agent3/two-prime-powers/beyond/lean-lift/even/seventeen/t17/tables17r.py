"""Proposition 5's numbers for seventeen elements (third text: lambda = 2^(-(k-1)) * prod beta(r_t + 1) * omega(R)),
beside the numbers of tables17.py; and the rows as they read after the reports."""
from fractions import Fraction as Fr
import tables17 as T
BETA = {4: Fr(3, 8), 6: Fr(11, 32), 8: Fr(39, 128)}
def prop5(sizes, R):
    k = sum(1 for r in sizes if r == 1); f = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: f *= BETA[r + 1]
    return f * (Fr(1, 2) if R >= 2 else 1) * 2 ** 17
for q, tab, keys in ((13, T.T13_17, [((5,) + (1,) * 12, 0), ((3, 3) + (1,) * 11, 0), ((3,) + (1,) * 12, 2), ((1,) * 13, 4)]),
                     (11, T.T11_17, [((7,) + (1,) * 10, 0), ((5, 3) + (1,) * 9, 0), ((3, 3, 3) + (1,) * 8, 0), ((5,) + (1,) * 10, 2), ((1,) * 11, 6), ((3, 3) + (1,) * 9, 2), ((3,) + (1,) * 10, 4)]),
                     (17, T.T17_17, [((1,) * 17, 0)])):
    for key in keys: print(q, key[0][:4], '... R =', key[1], ': Proposition 5', prop5(*key), ' the text', tab[key])
s5 = sorted(set(T.T5_17.values()))
print('pure powers of 5, the three largest:', s5[-1], s5[-2], s5[-3], ' structures with', s5[-2], ':', [k for k, v in T.T5_17.items() if v == s5[-2]])
print('not heavy at 5, with (11,3,1,1,1):', s5[-2], '+ 924 + 70 + 20 + 2 =', s5[-2] + 924 + 92, '; not heavy at 7:', s5[-2] + 762 + 92, '; without it:', s5[-3], '+ 932 + 92 =', s5[-3] + 932 + 92)
X = 12870
print('Theorem 1, not heavy at 5:', X + s5[-2] + 128 + 924 + 70 + 78 + 22 + 2, 'or', X + s5[-3] + 128 + 932 + 70 + 78 + 22 + 2, ' (as returned', X + s5[-2] + 128 + 932 + 70 + 78 + 22 + 2, ')')
print('Theorem 1, heavy at 5, not at 7:', X + 3432 + 762 + 70 + 76 + 20 + 2, 'or', X + 3432 + 0 + 70 + 78 + 20 + 2)
print('by modulus: prime to 17:', 17394 - 2, ' prime to 13:', 17394 - 20, ' prime to 11:', 17394 - 76, ' prime to 7:', X + 3432 + 76 + 20 + 2, ' (not heavy at 5:', X + s5[-2] + 128 + 78 + 22 + 2, ')')
print('rows: (13,3,1):', 4448 + 3 * (3432 + 30), ' not heavy at 5:', 3796 + 10398, '; (11,3,3):', T.ROW[(11, 3, 3)] - 2 * 4 * 8, '; (9,5,3):', T.ROW[(9, 5, 3)] - 4 * 8, '; (7,7,3):', T.ROW[(7, 7, 3)] - 4 * 8, '; (7,5,5):', T.ROW[(7, 5, 5)])
print('Proposition 7: without (viii):', 17226 + 70 + 70, '+ |N_13| + |N_17| <=', 17226 + 70 + 70 + 22)
