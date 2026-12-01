# self-check of zz14lib: (a) against floating-point evaluation of the definition on small random multisets;
# (b) T14's multiset on Z_945 (4046 bad signings; |Z_0| = 580); (c) my (12,1,1) example on Z_15; the caps table.
import sys, random, cmath, itertools
import numpy as np
from zz14lib import *

random.seed(5)
# (a)
nchk = 0
for n in (9, 15, 21, 27, 45, 63, 75, 105, 135, 147, 315):
    for _ in range(6):
        m = random.choice((5, 6, 7, 8, 9))
        pool = [random.randrange(n) for _ in range(random.choice((2, 3, 4, m)))]
        B = [random.choice(pool) for _ in range(m)]
        masks = allmasks(B, n)
        for d in divisors(n):
            z = cmath.exp(2j * cmath.pi / d)
            pw = [z ** (b % d) for b in B]
            for i in range(1 << m):
                s = sum((1 - 2 * ((i >> k) & 1)) * pw[k] for k in range(m))
                assert (abs(s) < 1e-9) == bool(masks[d][i]), (n, B, d, i)
        nchk += 1
print("(a) exact masks equal the floating-point definition on", nchk, "small multisets")

# (b)
B = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
p = pieces14(B, 945)
print("(b) T14's multiset on Z_945:", p)
assert p["bad"] == 4046 and p["Z"] == 580 and p["sizes"] == (10, 2, 2)

# (c) my example: 3-split (12,1,1) with Z_0 not empty
B = [0] * 9 + [6, 12, 3, 4, 14]
p = pieces14(B, 15)
print("(c) (12,1,1) on Z_15:", B, p)

caps = {s: zcap(s) for s in T14}
srt = sorted(caps.items(), key=lambda t: -t[1])
print("caps, largest first:", srt)
assert len(T14) == 24 and srt[0] == ((10, 2, 2), 580) and srt[1][1] == 570
assert all(sum(s) == 14 for s in T14)
parts = set()
for a in range(14, 0, -1):
    for b in range(min(a, 14 - a), -1, -1):
        c = 14 - a - b
        if 0 <= c <= b:
            parts.add(tuple(x for x in (a, b, c) if x))
assert parts == set(T14), parts ^ set(T14)
print("24 partitions of 14 into at most three parts: table complete; largest cap 580 at (10,2,2), next 570 at",
      [s for s, c in srt if c == 570])
print("131498-100100-10470 =", 131498 - 100100 - 10470, "= 36*581 +", 131498 - 100100 - 10470 - 36 * 581, "; 36*580 =", 36 * 580,
      "; 36*570 =", 36 * 570, "; 36*622 =", 36 * 622, "; 420+8+152 =", 420 + 8 + 152)
