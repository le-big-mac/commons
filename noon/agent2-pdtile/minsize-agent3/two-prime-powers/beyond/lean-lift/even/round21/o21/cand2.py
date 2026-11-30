"""Role O21, after the report.  Exact counts (lib19) of two multisets of the referee's report: its multiset on
Z_969969 (change 1: 198848 on a modulus prime to 5) and copy A's multiset on Z_35 (E7: |N_7(B)| = 9320)."""
import numpy as np
import lib19, setm19
R5 = [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763]
n = 969969; tot, byd = lib19.count(R5, n, detail=True)
print('the referee\'s multiset on Z_%d = Z_(3*7*11*13*17*19): %d bad signings; by least divisor: %s' % (n, tot, byd))
print('  classes:', '; '.join('%d: %s' % (p, str(lib19.sizes(R5, p)).replace(' ', '')) for p in (3, 7, 11, 13, 17, 19)), '; single structure at 3:', setm19.single_structure(R5, n, 3) is not None, ' at 7:', setm19.single_structure(R5, n, 7) is not None)
assert tot == 198848 and n % 5 != 0
E7 = [0, 0, 0, 21, 21, 7, 7, 28, 28, 14, 14, 15, 15, 15, 15, 15, 30, 10, 25, 5, 20]
A = lib19.signs(21); Z = np.zeros(A.shape[0], bool); n7 = Z.copy(); pure = {}
for d in (7, 35):
    ix = lib19.bad_at(E7, d, A); n7[ix] = True; pure[d] = 2 * len(ix)
print('copy A\'s multiset on Z_35: classes modulo 5: %s, modulo 7: %s; heavy at 5: %s; bad at 7: %d, at 35: %d; |N_7(B)| = %d' % (lib19.sizes(E7, 5), lib19.sizes(E7, 7), setm19.single_structure(E7, 35, 5) is not None, pure[7], pure[35], 2 * int(n7.sum())))
assert 2 * int(n7.sum()) == 9320 and lib19.sizes(E7, 7) == (11, 5, 1, 1, 1, 1, 1)
