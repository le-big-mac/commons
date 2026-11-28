# Check of the referee's comparison (5): for odd n, the share bounds of Theorem A for odd n (Section 4) against (c) of Theorem A.
from fractions import Fraction as Fr
from math import comb
Wlo, Whi = Fr(844473, 10**6), Fr(844478, 10**6)        # W of Lemma patterns: 0.844473 < W < 0.844478
Vlo, Vhi = Fr(1185646, 10**7), Fr(1185683, 10**7)      # W' : 0.1185646 < W' < 0.1185683
def pi_(m): return Fr(1, 3) + Fr(2, 3) * Fr(-1, 2)**m
def sec4(m):   # (lower, upper) value of the bound of Section 4
    if m % 2: return (1 - Whi, 1 - Wlo)
    small = {2: Fr(1, 2), 4: Fr(3, 8), 6: Fr(3, 16), 8: Fr(9, 128), 10: Fr(11, 256), 12: Fr(23, 1024)}
    if m in small: return (small[m], small[m])
    c = Fr(comb(m, m // 2), 2**m)
    return (Fr(17, 16) - c - Whi, Fr(17, 16) - c - Wlo)
def sec5(m):   # (lower, upper) value of the bound (c)
    if m == 3: return (Fr(1, 2), Fr(1, 2))
    if m == 4: return (Fr(1, 4), Fr(1, 4))
    return (pi_(m - 1) - 2 * Vhi, pi_(m - 1) - 2 * Vlo)
c_larger, s4_larger, unclear = [], [], []
for m in range(3, 3001):
    a, b = sec4(m), sec5(m)
    if b[0] > a[1]: c_larger.append(m)
    elif a[0] > b[1]: s4_larger.append(m)
    else: unclear.append(m)
print("(c) larger:", c_larger)
print("Section 4 larger: m = 4, 6:", 4 in s4_larger, 6 in s4_larger,
      "; all odd m>=5 up to 3000:", all(m in s4_larger for m in range(5, 3001, 2)),
      "; all even m>=44 up to 3000:", all(m in s4_larger for m in range(44, 3001, 2)))
print("unclear:", unclear)
print("m=42:", [float(x) for x in sec4(42)], [float(x) for x in sec5(42)], " m=44:", [float(x) for x in sec4(44)], [float(x) for x in sec5(44)])
# with the cruder form p_{m-1} - 1/4 of (c): where would (c) still be the larger for even m?
print("with the form p_(m-1) - 1/4 instead:", [m for m in range(8, 60, 2) if pi_(m - 1) - Fr(1, 4) > sec4(m)[1]])
