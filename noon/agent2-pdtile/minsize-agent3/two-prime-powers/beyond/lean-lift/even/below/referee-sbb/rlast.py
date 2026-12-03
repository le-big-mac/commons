# Referee: the two bounds for c used in Theorem 5 (iii), and the exact fractions of tau* at 26 and 40
from fractions import Fraction as Fr
import rlib as L
lo, hi = Fr(636619772, 10 ** 9), Fr(636619773, 10 ** 9)      # 2/pi lies between
for h in range(1, 6001):
    assert L.c(h) ** 2 * (2 * h + 1) / 2 < lo, h          # c_h < sqrt(2/(pi (h + 1/2)))
for m in range(2, 6001, 2):
    assert L.c(m) ** 2 * (m + 1) > hi, m                  # c_m > sqrt(2/(pi (m + 1))), m even
print('c_h^2 (h + 1/2) < 0.636619772 < 2/pi for 1 <= h <= 6000 and c_m^2 (m + 1) > 0.636619773 > 2/pi for even m <= 6000: asserted (exact fractions)')
print('tau*(26) =', L.tau_star(26)[0], ' tau*(40) =', L.tau_star(40)[0])
print('author (sbnum-100.out, last line):', [l.strip() for l in open('../sb/sbnum-100.out') if l.startswith('exact fractions')])
