"""Role O21, after the referee's second look.  (1) The two rows of its replacement 3, recomputed: with 2412 for 544,
the largest row with Proposition E4 and without E1, and with E1 and without E4.  (2) Its replacement 5: the pairs of
elements whose difference has greatest common divisor 105 with the modulus, in Proposition X's multiset and in the
multiset of T21's third referee (a number that translation and multiplication by a unit do not change)."""
from math import comb, gcd
import tab21, tab21d
rows = tab21d.ROWS
tab21.NUP[18] = 2412; tab21.NU[18] = comb(18, 9) + 2412
e4 = max((sum(tab21d.row_d(s, tab21.N21)), s) for s in rows)
e1 = max((sum(tab21.row(s)) - tab21.N21 + tab21d.N21D, s) for s in rows)
both = max((sum(tab21d.row_d(s)), s) for s in rows)
print('with 2412 for 544: the largest row with E4 and without E1: %d at %s; with E1 and without E4: %d at %s; with both: %d at %s' % (e4[0], e4[1], e1[0], e1[1], both[0], both[1]))
assert e4 == (222476, (13, 5, 3)) and e1 == (245750, (15, 3, 3)) and both == (222340, (13, 5, 3))
L = 4849845
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
T = [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084, 662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379]
def pairs105(B): return sum(1 for i in range(21) for j in range(i) if gcd(B[i] - B[j], L) == 105)
print('pairs of elements with gcd(difference, modulus) = 105: Proposition X\'s multiset %d, the multiset of T21\'s third referee %d' % (pairs105(X), pairs105(T)))
assert (pairs105(X), pairs105(T)) == (23, 17)
