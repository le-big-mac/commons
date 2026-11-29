"""E3(1..11) recomputed from the recursion of the third text (its section 2), and the three examples of the brief
recounted with eng.values."""
import sys
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, '/home/agent3/signspicture')
from eng import values
def c(r): return Fr(comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)
def P(k, v): return Fr(comb(k, (k + v) // 2), 2 ** k) if abs(v) <= k and (k + v) % 2 == 0 else Fr(0)
E3 = {1: Fr(0), 2: Fr(0)}
for m in range(3, 12):
    best = Fr(0)
    for r1 in range(1, m // 2 + 1):
        r0 = m - r1
        t = E3[r0] * E3[r1] / 2 if (r0 in (3, 5) and r1 in (3, 5)) else c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
        best = max(best, t)
    for r0 in range(1, m - 1):
        for r1 in range(1, r0 + 1):
            r2 = m - r0 - r1
            if r2 < 1 or r2 > r1: continue
            g = sum(P(r0, v) * P(r1, v) * P(r2, v) for v in range(-m, m + 1) if v != 0)
            a = (c(r0) + E3[r0]) * (c(r1) + E3[r1]) * (c(r2) + E3[r2]); b = c(r0) * c(r1) * c(r2)
            best = max(best, g + a - b)
    E3[m] = best
print('E3(3..11) =', ', '.join(str(E3[m]) for m in range(3, 12)))
want = [Fr(1, 4), Fr(0), Fr(3, 16), Fr(1, 32), Fr(5, 32), Fr(1, 32), Fr(35, 256), Fr(5, 128), Fr(63, 512)]
print('equal to the values printed in the third text:', [E3[m] for m in range(3, 12)] == want)
for B, n in (([0, 0, 0, 1, 2, 3, 39, 75, 90], 105), ([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45),
             ([0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155)):
    cnt, r = values(B, n)
    print(B, 'on Z_%d: %d bad signings of %d = %s' % (n, cnt.get(0, 0), 2 ** r, Fr(cnt.get(0, 0), 2 ** r)))
