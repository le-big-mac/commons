# Referee b, second look: the numbers 614, 34, 580 of Remark Z0 (4) for T14's multiset on Z_945.
import numpy as np
from cnt_b import *
X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
n = 945
m = len(X)
bad = {d: bad_at(X, d) for d in divisors(n)}
F0 = bad[1]
Bad = np.zeros(1 << m, dtype=bool); N = Bad.copy()
for d, b in bad.items():
    Bad |= b
    if d % 3:
        N |= b
print("T14's multiset on Z_945: bad signings", int(Bad.sum()), "; outside F_0:", int((Bad & ~F0).sum()), "; |N'|:", int((N & ~F0).sum()),
      "; bad outside F_0 and N':", int((Bad & ~F0 & ~N).sum()))
assert int((Bad & ~F0).sum()) == 614 and int((N & ~F0).sum()) == 34 and int((Bad & ~F0 & ~N).sum()) == 580
