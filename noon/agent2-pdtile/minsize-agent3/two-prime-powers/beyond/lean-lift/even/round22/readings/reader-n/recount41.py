# Recount of the numbers of "On even moduli" (section 41), from the definition, exact integers.
import sys, time
import numpy as np
from badlib import bad_set, divisors, factor

t0 = time.time()
REC_ODD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
N1 = 93555
N2 = 187110
SEC = [38207, 44540, 44540, 65930, 65930, 67814, 67814, 82098, 82098, 113038, 113038, 131762, 153956, 153956,
       164486, 164486, 167360, 167360, 185534, 185534, 186602, 186602]
print("93555 =", factor(N1), " 187110 =", factor(N2), " 3^5*5*7*11 =", 3**5*5*7*11, " 2*93555 =", 2*93555)
print("number of divisors of 93555:", len(divisors(N1)), " of 187110:", len(divisors(N2)))
print("elements in the section's multiset:", len(SEC), " distinct:", len(set(SEC)))
red = sorted(x % N1 for x in SEC)
rec = sorted(REC_ODD * 2)
print("reduction of the section's multiset modulo 93555:", red)
print("is it the record's eleven pairs:", red == rec)
print("odd elements of the section's multiset:", [x for x in SEC if x % 2])
# is each element the even lift, but one at 38207
lift = []
for b in rec:
    lift.append(b if b % 2 == 0 else b + N1)
lift_sorted = sorted(lift)
alt = list(lift_sorted)
alt.remove(38207 + N1)
alt.append(38207)
print("all-even lift with one copy of 38207 left odd equals the section's multiset:", sorted(alt) == sorted(SEC))

# (b) the record on Z_93555.  Order of positions: the sorted multiset (pairs adjacent).
B1 = rec
bad1, per1 = bad_set(B1, N1)
n1 = int(bad1.sum())
print("(b) record on Z_93555: bad signings", n1, "of", bad1.size, " time %.1f" % (time.time() - t0))
print("    bad at d (d: count) for d with count > 0:", {d: c for d, c in per1.items() if c})
np.save("bad-odd.npy", bad1)

# (a) the section's multiset on Z_187110, at every divisor.
B2 = sorted(SEC)
bad2, per2 = bad_set(B2, N2)
n2 = int(bad2.sum())
print("(a) section's multiset on Z_187110: bad signings", n2, "of", bad2.size, "; twice the odd count:", 2 * n1,
      " equal:", n2 == 2 * n1, " time %.1f" % (time.time() - t0))
print("    bad at d (d: count) for d with count > 0:", {d: c for d, c in per2.items() if c})
print("    1 - 2*836930/4194304 as a fraction: ", end="")
from fractions import Fraction
print(1 - 2 * Fraction(n1, bad1.size), " good signings counted on Z_187110:", bad2.size - n2,
      " share:", Fraction(bad2.size - n2, bad2.size))

# (c) overlaps for all parity patterns: c(P) = #{eps in Bad : eps flipped on P in Bad}
#     = autocorrelation of the indicator on (Z_2)^22, by the Walsh-Hadamard transform in int64.
#     Sizes: |WHT| <= 836930 < 2^20, squares < 2^40, the second transform sums 2^22 of them: < 2^62. Exact.
def wht(a):
    a = a.copy()
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1)
        h *= 2
    return a.reshape(-1)

f = bad1.astype(np.int64)
F = wht(f)
assert int(np.abs(F).max()) <= n1
G = wht(F * F)
assert np.all(G % f.size == 0)
c = G // f.size
print("(c) c(empty) =", int(c[0]), " (must be the count", n1, ")")
m = 22
zero = np.flatnonzero(c == 0)
print("    number of parity patterns P (of all 4194304, the empty one and complements included) with overlap 0:", zero.size)
def members(x):
    return [i for i in range(m) if (x >> i) & 1]
for x in zero:
    P = members(int(x))
    print("      P = positions", P, "size", len(P), " elements:", [B1[i] for i in P] if len(P) <= 11 else "complement of " + str([B1[i] for i in range(m) if i not in P]))
vals, cnts = np.unique(c, return_counts=True)
print("    the eight smallest overlaps with the number of patterns:", list(zip(vals[:8].tolist(), cnts[:8].tolist())))
print("    the largest overlap of a pattern other than empty/full:", int(np.sort(c)[-3]))
single = [int(c[1 << i]) for i in range(m)]
print("    overlap of each single-element pattern, by position:", single)
print("    positions with single-element overlap 0:", [(i, B1[i]) for i in range(m) if single[i] == 0])
# a direct check of one overlap without the transform
i0 = B1.index(38207)
idx = np.flatnonzero(bad1)
print("    direct: bad signings that stay bad when the sign of position", i0, "(element", B1[i0], ") is flipped:",
      int(bad1[idx ^ (1 << i0)].sum()))
# the count on Z_187110 against the overlap rule: |Bad u flip(Bad)| = 2|Bad| - c(P)
P_sec = 0
for i, b in enumerate(B1):
    pass
print("    check of the rule 'bad on Z_2n' iff it or its twist is bad mod n'': 2*%d - c = %d, counted %d" % (n1, 2 * n1 - int(c[1 << i0]), n2))
print("total time %.1f" % (time.time() - t0))
