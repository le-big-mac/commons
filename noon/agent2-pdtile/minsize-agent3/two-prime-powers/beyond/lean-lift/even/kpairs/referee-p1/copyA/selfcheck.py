# Referee copy A: self-check of the evaluator of test_c4.py against known values.
from test_c4 import *
def Ksame(D, L):
    S, val = values(D, L); r = len(D); tot = 0
    for k in range(len(S)):
        tot += len(set(int(val[d][1][k]) for d in val if val[d][0][k] and (int(val[d][1][k]) - r) % 2 == 0))
    return Fr(tot, len(S))
print("chain of pairs for 3, depth 2, on Z_9 (37/32):", Ksame([1, 1, 2, 2, 3, 3, 6, 6], 9))
print("chain of pairs for 3, depth 1, on Z_3 (9/8):", Ksame([1, 1, 2, 2], 3))
print("pairs for 5 on Z_5 (1 + 2/256 = 129/128):", Ksame([1, 1, 2, 2, 3, 3, 4, 4], 5))
print("ten single elements on Z_35 (257/256 by the brief):", Ksame([7, 14, 21, 28, 5, 10, 15, 20, 25, 30], 35))
print("Proposition O, q = 5, pairs at 1, 2 mod 3 over pairs for 5 on Z_15 (1 + 1/8 + 2/256 + 2/1024):",
      Ksame([10, 10, 5, 5] + [3, 3, 6, 6, 9, 9, 12, 12], 15), "=?", 1 + Fr(1, 8) + Fr(2, 256) + Fr(2, 1024))
print("Proposition O as stated, q = 5 (581/512):", Ksame([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15))
