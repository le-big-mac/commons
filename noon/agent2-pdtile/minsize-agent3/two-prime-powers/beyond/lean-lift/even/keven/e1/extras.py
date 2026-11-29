"""Single facts quoted in the text."""
import numpy as np
from fractions import Fraction as Fr
from tools import *
def newshare(D, L, d, same=True):
    r = len(D); S = signs(r); V = allvalues(S, D, L); ex, v = V[d]; new = ex.copy()
    for p in [p for p in range(2, d + 1) if d % p == 0 and all(p % q for q in range(2, p))]:
        e2, v2 = V[d // p]; new &= ~(e2 & (v2 == v))
    par = (v - r) % 2 == 0
    return Fr(int((new & par).sum()), 1 << r), Fr(int((new & ~par).sum()), 1 << r)
D = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]
print("ten single elements on the axes of Z_35:", "P(v_35 new at 35, parity of r / other) =", newshare(D, 35, 35), " K_same =", ksame(D, 35))
D = [1, 1, 2, 2] + [3 * x for x in (3, 5, 6, 9, 10, 12)]
print("pairs at 1, 2 over three times {3,5,6,9,10,12}, Z_45: P(v_45 new at 45, parity of r / other) =", newshare(D, 45, 45), " K_same =", ksame(D, 45))
# two triples: a layer of six elements that is flat at 9 with a nonzero sum (Lemma 2 fails for six)
r = 6; S = signs(r); T = [1, 4, 7, 1, 4, 7]; f = flat(S, T, list(range(r)), 9); s = S.sum(axis=1)
print("T = {1,4,7,1,4,7} on Z_9: P(flat at 9) =", Fr(int(f.sum()), 64), " P(flat at 9, sum not 0) =", Fr(int((f & (s != 0)).sum()), 64))
T = [1, 4, 7, 10, 13, 16]; L = 27
r = 6; S = signs(r); f = flat(S, T, list(range(r)), 9); s = S.sum(axis=1)
print("T = {1,4,7,10,13,16} on Z_27: P(flat at 9, sum not 0) =", Fr(int((f & (s != 0)).sum()), 64))
