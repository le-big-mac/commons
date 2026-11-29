from ev3 import *
from fractions import Fraction as Fr
def K_same(D, L):
    r = len(D); S = signings(r); ds = divisors(L)
    V = np.stack([value(S, list(range(r)), D, d) for d in ds], axis=1)
    m = (V != NONE) & ((V - r) % 2 == 0)
    return Fr(int(count_distinct(V, m).sum()), 2**r)
print(K_same([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15), 'expected 581/512 (Proposition O, q = 5, ten elements)')
print(K_same([1, 1, 2, 2] + [3, 3, 6, 6] + [9, 9, 18, 18]+[27,27,54,54], 81), 'expected 597/512 (chain of pairs of depth 4 on Z_81)')
