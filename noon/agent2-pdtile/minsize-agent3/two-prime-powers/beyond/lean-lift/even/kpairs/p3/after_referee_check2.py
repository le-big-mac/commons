"""Role P3, after the referee's report: its 11 elements with odd layers on Z_15."""
from fractions import Fraction as Fr
from ev3 import *
D = [4, 13, 7, 13, 1, 5, 14, 5, 11, 2, 3]; L = 15; r = len(D); S = signings(r); ALL = list(range(r))
val = {d: value(S, ALL, D, d) for d in divisors(L)}
par = lambda v: (v != NONE) & ((v - r) % 2 == 0)
new15 = par(val[15]) & (val[15] != val[5]) & (val[15] != val[3])
inA = new15 & ((val[15] == val[1]) | (val[15] == val[5]))
print('Z_15, D = %s, classes modulo 3 (0, 1, 2): %s: signings with v_15 new at 15 and = r mod 2: %d; of them with v_15 = v_1: %d; with v_15 a value at 1 or 5: %d (of %d signings)'
      % (D, [sum(1 for b in D if b % 3 == t) for t in (0, 1, 2)], int(new15.sum()), int((new15 & (val[15] == val[1])).sum()), int(inA.sum()), 2**r))
