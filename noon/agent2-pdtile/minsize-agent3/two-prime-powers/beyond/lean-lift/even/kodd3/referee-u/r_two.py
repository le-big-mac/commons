from r_mitm import K_other_all
from fractions import Fraction as Fr
for L, D, note in [(15, [1, 5, 12, 3, 9], "one element (1) shared between 3 and 5; family value 5/8"),
                   (15, [1, 2, 3, 9], "both singles of 3 are also singles of 5; family value 5/8"),
                   (21, [1, 14, 3, 6, 9, 12, 18], "one element shared between 3 and 7; family value 17/32"),
                   (105, [1, 35 * 2, 21 * 2, 21 * 3, 21 * 4, 15, 30, 45, 60, 75, 90], "three primes, one element (1 mod 3, 1 mod 5, 0 mod 7 -> 85?)")]:
    if L == 105:
        x = next(t for t in range(105) if t % 3 == 1 and t % 5 == 1 and t % 7 == 0)
        D = [x, 70, 42, 63, 84, 15, 30, 45, 60, 75, 90]
    print("Z_%d" % L, sorted(D), ": K_other by all signings =", K_other_all(L, D), ";", note)
