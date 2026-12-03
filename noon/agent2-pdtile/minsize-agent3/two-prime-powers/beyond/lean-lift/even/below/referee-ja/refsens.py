# Referee's own: how the thresholds h0(m) of Corollary J5 move with the constant (exact fractions)
from fractions import Fraction as F
from math import comb
def c(h):
    return F(comb(h, h // 2), 2 ** h)
def h0(A, m):
    return next(h for h in range(1, m + 1) if A * A * c(h) ** 2 * m < 1)
consts = [("1.182175 (Theorem V (b))", F(1182175, 10**6)), ("1.182713 (without P1, combination text sec. 4)", F(1182713, 10**6)),
          ("1.186869 (Theorem V')", F(1186869, 10**6)), ("1.191097 (Theorem W)", F(1191097, 10**6)), ("2.192 (root/three, Theorem H)", F(2192, 1000))]
for name, A in consts:
    row = []
    for m in range(26, 40, 2):
        try:
            row.append(h0(A, m))
        except StopIteration:
            row.append(None)
    print(name, row)
# the largest constant A (to 6 places) for which h0(32) is still 27
A = F(1182175, 10**6)
while h0(A + F(1, 10**6), 32) == 27:
    A += F(1, 10**6)
print("largest six-place constant with h0(32) = 27:", float(A))
assert h0(F(1182175, 10**6), 32) == 27 and h0(F(1186869, 10**6), 32) == 29
