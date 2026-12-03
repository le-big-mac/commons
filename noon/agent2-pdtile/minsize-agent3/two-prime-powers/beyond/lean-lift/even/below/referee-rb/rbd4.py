# (D4) in rows of mixed parity: are the second and third terms of (D2) ever below the first (T24's L996 (c))?
# and does (b) + (D4) ever beat min((R6), (R6''))?  Given numbers, U(25) for 25 elements; rows with every number known.
from rblib import *
U25 = U_of(25)[0]
nu = dict(NUo); nu[25] = U25; nums = Nums(NUodd=nu)
for m in range(7, 27):
    n = k = k2 = 0
    for s in splits(m):
        if len(s) != 3:
            continue
        odd = [c for c in s if c % 2]
        ev = [c for c in s if c % 2 == 0]
        if len(odd) not in (1, 2):
            continue
        x = odd[0] if len(odd) == 1 else ev[0]
        y, z = ev if len(odd) == 1 else odd
        if max(x + y, x + z, y + z) > 25 or y + z > 24:
            continue
        n += 1
        first = nums.NP(y + z) * 2 ** x
        other = min(nums.NU(x + y) * 2 ** z, nums.NU(x + z) * 2 ** y)
        if other < first:
            k += 1
            print("   m=%d %s: the other pairs give %d < %d" % (m, s, other, first))
        R6, R6pp = r6pair(x, y, z, nums)
        b = min(nums.NU(x + y) * M(z), nums.NU(x + z) * M(y))
        if b + min(first, other) < min(R6, R6pp):
            k2 += 1
    print("m=%2d: rows of mixed parity %3d; second or third term of (D2) below the first in %d; (b) + (D4) below min((R6),(R6'')) in %d" % (m, n, k, k2))
