# cb_s36.py -- N22's by-product: twenty-two elements on Z_31185 = 3^4*5*7*11, 836514 bad signings claimed (all divisors).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cb_lib import *
B = [1757, 4036, 4592, 5541, 5774, 6497, 6893, 12541, 16424, 16883, 16955, 17837, 19010, 20597, 22625, 22784, 23432,
     23903, 24929, 25388, 27515, 28221]
n = 31185
C = Count(B, n)
N = C.zeros.copy()
by = {}
for d in divisors(n):
    x = C.bad(d)
    new = x & ~N
    if new.any():
        by[d] = cnt(new)
    N |= x
print("N22's multiset on Z_31185: bad signings in all:", cnt(N), "of", 2 ** 22, "; by least divisor:", by)
