# Referee: a second count of whole multisets of twenty elements by another method than row20.py: floating evaluation at
# exp(2 pi i / d) for every divisor d, all signings with first sign + (2^19), threshold 1e-9; the number of bad signings is
# twice the count.  Control: the brief's best of the row (218722).
import sys, cmath, json
import numpy as np
import rf_lib as L
S = L.signs(19)
def count(B, n):
    bad = np.zeros(1 << 19, dtype=bool)
    for d in L.divisors(n):
        z = cmath.exp(2j * cmath.pi / d)
        v = np.array([z ** (x % d) for x in B])
        val = v[0] + S @ v[1:]
        bad |= np.abs(val) < 1e-9
    return 2 * int(bad.sum())
cases = [("the brief's best of the row", 2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533], 33966),
         ("the text's 33678", 945, [55, 55, 55, 55, 420, 420, 486, 486, 618, 618, 627, 627, 650, 650, 650, 650, 789, 789, 876, 876], 33678),
         ("mine with |O*(C)| = 146 and (4,4,4,4,4) at 5", 945, [81, 81, 150, 150, 348, 348, 380, 380, 384, 384, 471, 471, 568, 568, 784, 784, 812, 812, 897, 897], 33736),
         ("C = 9 * T12's on Z_405, Y = 1 x 4, Z = 2 x 4", 405, [9 * x for x in [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]] + [1] * 4 + [2] * 4, 33390)]
for extra in sys.argv[1:]:
    n, B, want = json.loads(extra)
    cases.append(("given on the command line", n, B, want))
for name, n, B, want in cases:
    c = count(B, n)
    print(name, "on Z_%d" % n, sorted(B), ": bad signings by the second method", c, "= 184756 +", c - 184756, "; row20.py had", want, "; equal:", c - 184756 == want)
