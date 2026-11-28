# the family's member for 3, 5, 11, 13 on Z_2145 by all signings (first sign +), from the definition
import time
from fractions import Fraction
from ulib import K_values
L = 2145
fam = [715 * t for t in (1, 2)] + [429 * t for t in range(1, 5)] + [195 * t for t in range(1, 11)] + [165 * t for t in range(1, 13)]
t0 = time.time()
s, o, ex, fp = K_values(L, fam)
print("family on Z_2145,", len(fam), "elements: K_same", s, "K_other", o, "false positives", fp, "seconds %.1f" % (time.time() - t0))
print("K_other == 21058579/33554432:", o == Fraction(21058579, 33554432), " K_same == 35702817/33554432:", s == Fraction(35702817, 33554432))
print("P(v_d exists):", {d: str(p) for d, p in ex.items() if p})
