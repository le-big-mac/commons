# Referee, second look: small exact K values that my first report had from hand reasoning (section 8a of the text), by program.
from kcore import Mod
for L, D, what in ((3, [2, 0, 0, 1, 0], "{2,3,6,7,9} modulo 3"), (5, [2, 3, 1, 2, 4], "{2,3,6,7,9} modulo 5"), (5, [3, 1, 4], "the multiples of 3 in {2,3,6,7,9}, read modulo 5"),
                   (5, [1, 2, 3, 4], "singles on Z_5"), (15, [3, 3, 6, 6, 9, 9, 12, 12, 5, 10], "first factor of the coincidence case"), (7, [1, 2, 3, 4, 5, 6], "singles on Z_7"),
                   (15, [2, 3, 6, 7, 9], "{2,3,6,7,9} on Z_15")):
    ks, ko, per = Mod(L).K(D)
    print("Z_%d %s: (K_same, K_other) = (%s, %s)" % (L, what, ks, ko))
from fractions import Fraction as Fr
s1, o1 = Mod(15).K([3, 3, 6, 6, 9, 9, 12, 12, 5, 10])[:2]; s2, o2 = Mod(7).K([1, 2, 3, 4, 5, 6])[:2]
print("product of the pairs for the coincidence case:", (s1 * s2 + o1 * o2, s1 * o2 + o1 * s2), " (text: 8385/8192, 2193/4096)")
