# plain listing of all signings, by polynomial arithmetic modulo Phi_d (the definition), for a few named decorations
import itertools, sys
from fractions import Fraction as Fr
from th2_lib import *
cases = [(105, [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90], "Z_105: wrong-parity share 1/2 (two 3-lines joined by a 5-line, junctions removed, and a 7-line)"),
         (15, [4, 6, 8, 12, 13, 14], "Z_15: wrong-parity share 1/2"),
         (15, [1, 2, 3, 7, 9, 11], "Z_15: the base text's equality case of Lemma Y"),
         (35, [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20], "Z_35: wrong-parity share 1/8"),
         (35, [0, 3, 5, 7, 8, 12, 13, 14, 18, 19, 21, 23, 26], "Z_35: Road B's equality case as quoted in the author's tl.py"),
         (15, [10, 10, 10, 10, 5, 5, 5, 5, 6, 12, 3, 9], "Z_15: cross, 3-line with four elements at each point: 17/64")]
for g, D, name in cases:
    ps = primes_of(g); n = len(ps); r = len(D); new = wrong = 0
    for signs in itertools.product((1, -1), repeat=r):
        v = newval_poly(g, ps, D, signs)
        if v is None: continue
        new += 1
        if (v - r - n) % 2: wrong += 1
    pf = Fr(1)
    for p in ps: pf /= 2 ** (p - 2)
    print("%s: %s, r = %d: %d signings with v_g new at g, %d of them with v_g != r + n (mod 2), of %d; shares of prod f: new %s, wrong parity %s" % (name, D, r, new, wrong, 2 ** r, Fr(new, 2 ** r) / pf, Fr(wrong, 2 ** r) / pf))
