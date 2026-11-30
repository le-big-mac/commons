# second look: three multisets built by hand, exact counts (modulus prime to 3: N' = all bad signings outside F_0)
import numpy as np
import exactlib as X
def crt(r5, r7, m5, m7):
    for b in range(r5, m5 * m7, m5):
        if b % m7 == r7:
            return b
def count(B, n):
    s = X.sums(20); f0 = s == 0
    bad = np.zeros(1 << 20, dtype=bool)
    by = {}
    for d in X.divisors(n):
        if d > 1:
            bd = X.bad_at(B, d)
            new = bd & ~bad & ~f0
            if new.any():
                by[d] = int(new.sum())
            bad |= bd
    return int((bad & ~f0).sum()), by
# (12,2,2,2,2) at 5, the twelve (4,2,2,2,2) at 25, (4,4,4,2,2,2,2) at 7
r25 = [0, 0, 0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1, 2, 2, 3, 3, 4, 4]
r7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
B = [crt(a, b, 25, 7) for a, b in zip(r25, r7)]
print('(12,2,2,2,2) at 5 with the twelve (4,2,2,2,2) at 25 and (4,4,4,2,2,2,2) at 7, Z_175', B, '->', count(B, 175), '(Remark R2: at most 1840)')
# (16,1,1,1,1) at 5 with (14,1^6) at 7: T u {b0} is (11,1,1,1,1), b0 in the class of eleven
r5 = [0] * 10 + [1, 2, 3, 4] + [0] * 6
r7 = [0] * 14 + [1, 2, 3, 4, 5, 6]
B = [crt(a, b, 5, 7) for a, b in zip(r5, r7)]
print('(14,1^6) at 7 and (16,1,1,1,1) at 5, Z_35', B, '->', count(B, 35), '(Remark R1: N_7 > 762, nothing at 5, at most 1052)')
# (11,6,1,1,1) at 5 with (14,1^6) at 7: b0 in a class of one
r5 = [0] * 11 + [2, 3, 4] + [1] * 6
B = [crt(a, b, 5, 7) for a, b in zip(r5, r7)]
print('(14,1^6) at 7 and (11,6,1,1,1) at 5, Z_35', B, '->', count(B, 35))
# (11,4,1^5) at 7 and (16,1,1,1,1) at 5
r7 = [0] * 11 + [1] * 4 + [2, 3, 4, 5, 6]
r5 = [0] * 11 + [1, 2, 3, 4] + [0] * 5
B = [crt(a, b, 5, 7) for a, b in zip(r5, r7)]
print('(11,4,1^5) at 7 and (16,1,1,1,1) at 5, Z_35', B, '->', count(B, 35))
