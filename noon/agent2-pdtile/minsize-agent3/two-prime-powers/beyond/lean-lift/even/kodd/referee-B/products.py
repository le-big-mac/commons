"""Referee B: K_other of structured decorations of 20 to 26 elements in each shape, by exact counts over all signings
(not by the product formula): a structure for 3 of the shape, with one element in each nonzero class modulo 5, 7 and 11."""
import sys, time
from fractions import Fraction
from hill import Fast
from kval import shape, BOUND
from rbound import rbound
from fam import singles, layer3

def lift(L, small_L, els):
    """elements given modulo small_L (a divisor of L prime to L/small_L), made = 0 modulo the rest of L"""
    m = L // small_L
    e = m * pow(m, -1, small_L) % L
    return [(b * e) % L for b in els]

jobs = []
L = 385
jobs.append(('N', L, singles(L, 5) + singles(L, 7) + singles(L, 11)))
L = 1155
s7_11 = singles(L, 7) + singles(L, 11)
s = singles(L, 5) + s7_11
jobs.append(('S1n', L, layer3(L, 1, 3) + s))
jobs.append(('S1n', L, lift(L, 15, [1, 2, 4, 13]) + s7_11))                 # the best of the exhaustive run on Z_15, with 7 and 11
jobs.append(('OO', L, lift(L, 15, [1, 2, 4, 8, 5, 10]) + s7_11))
L = 3465
s7_11 = singles(L, 7) + singles(L, 11)
s = singles(L, 5) + s7_11
jobs.append(('M0', L, lift(L, 45, [1, 4, 7, 18]) + s7_11))                  # the bests of the exhaustive run on Z_45, with 7 and 11
jobs.append(('E0', L, lift(L, 45, [1, 19, 3, 42]) + s7_11))
jobs.append(('M2', L, lift(L, 45, [1, 2, 4, 38, 25]) + s7_11))
jobs.append(('EE', L, lift(L, 45, [1, 2, 19, 38, 15, 30]) + s7_11))
jobs.append(('M0', L, lift(L, 9, [1, 4, 7]) + s))
jobs.append(('E0', L, lift(L, 9, [1, 1, 3, 6]) + s))
L = 17325
jobs.append(('OO', L, lift(L, 1575, [140, 150, 175, 225, 350, 375, 450, 483, 504, 700, 910, 1125, 1190, 1197, 1281, 1350]) + singles(L, 11)))  # the climb's best on Z_1575, with 11
only = sys.argv[1:] if __name__ == "__main__" else ["none"]
for name, L, els in jobs:
    if only and name not in only:
        continue
    t0 = time.time()
    sh, L2, _ = shape(L, els)
    assert sh == name, (sh, name)
    F = Fast(L, len(els))
    k = F.k_other(els)
    rb = rbound(sh, L2)
    print(f'{name}: Z_{L}, {len(els)} elements {sorted(els)}: K_other = {k} = {float(k):.6f}; bound of the shape {BOUND[sh]};'
          f' the proof gives {float(rb):.6f} for Z_{L2}; {"FAIL" if k > rb or float(k) >= BOUND[sh] else "ok"}; {time.time()-t0:.0f} s;'
          f' candidates verified exactly {F.nverified}, false {F.nfalse}', flush=True)
