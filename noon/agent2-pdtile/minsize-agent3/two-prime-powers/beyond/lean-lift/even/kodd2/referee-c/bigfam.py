# Referee: C2 (c) and C4's gain near the top on Z_1155: the 22-element family member with b_1, b_2 moved or with a
# single doubled (18 to 23 elements), all signings (big.py).  usage: bigfam.py case...
import sys
from fractions import Fraction as Fr
from ref import *
from big import K_big
from test_c2 import crt
L = 1155; Q = [5, 7, 11]
def el(three, r5, r7, r11): return crt([three, r5, r7, r11], [3, 5, 7, 11])
S5 = [el(0, t, 0, 0) for t in range(1, 5)]; S7 = [el(0, 0, t, 0) for t in range(1, 7)]; S11 = [el(0, 0, 0, t) for t in range(1, 11)]
cases = {
 'a: b1 = b2 = 1 mod 5 (class 1 mod 5 has three elements)': [el(1, 1, 0, 0), el(2, 1, 0, 0)] + S5 + S7 + S11,
 'b: b1, b2 in the place of the singles 1, 2 of 11': [el(1, 0, 0, 1), el(2, 0, 0, 2)] + S5 + S7 + S11[2:],
 'c: b1, b2 in the place of the singles 1, 2 of 5 and of 7': [el(1, 1, 1, 0), el(2, 2, 2, 0)] + S5[2:] + S7[2:] + S11,
 'd: the family with the single 1 of 11 doubled': [el(1, 0, 0, 0), el(2, 0, 0, 0)] + S5 + S7 + S11 + [S11[0]],
 'e: b1 = b2 = 3 mod 11 (class 3 mod 11 has three elements)': [el(1, 0, 0, 3), el(2, 0, 0, 3)] + S5 + S7 + S11,
 'f: b2 moved to 1 mod 11 (class 1 mod 11 has two elements; L double-prime = 35)': [el(1, 0, 0, 0), el(2, 0, 0, 1)] + S5 + S7 + S11,
 'g: b1, b2 in the place of the singles 1, 2 of 5, of 7 and of 11': [el(1, 1, 1, 1), el(2, 2, 2, 2)] + S5[2:] + S7[2:] + S11[2:],
 'h: b1 = b2 = (1 mod 5, 1 mod 7, 1 mod 11) in the place of the singles 1 of 5, 7, 11 once': [el(1, 1, 1, 1), el(2, 1, 1, 1)] + S5 + S7 + S11,
}
for key in sys.argv[1:]:
    name = next(k for k in cases if k.startswith(key + ':'))
    D = cases[name]
    res = K_big(D, L)
    ko = res['K_other']; Ub = U(Q); gain = Fr(0)
    for p in Q:
        if any(sum(1 for b in D if b % p == t) != 1 for t in range(1, p)): gain += f(p)/4
    print(name, "|", len(D), "elements | K_other", ko, float(ko), "| U(L') - gain =", Ub - gain, float(Ub - gain), "| ok" if ko <= Ub - gain else "| FAIL", "| equal to U(L')" if ko == Ub else "", flush=True)
