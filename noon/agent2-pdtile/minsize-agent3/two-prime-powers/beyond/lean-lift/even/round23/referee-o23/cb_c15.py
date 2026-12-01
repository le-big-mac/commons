# cb_c15.py -- recount of N22's multiset C15 (twenty-two elements, Remark D's form): |N'| = 3848 claimed there.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cb_lib import *
B = [76076, 138565, 152152, 218790, 228228, 277130, 304304, 415695, 498355, 537460, 554260, 692825, 777920, 877590,
     1016155, 1057485, 1154720, 1293285, 1337050, 1431850, 1555840, 1570415]
n = 1616615
C = Count(B, n)
F0 = C.bad(1)
N = C.zeros.copy()
by = {}
for d in divisors(n):
    if d == 1:
        continue
    x = C.bad(d) & ~F0
    new = x & ~N
    if new.any():
        by[d] = cnt(new)
    N |= x
print("N22's C15 on Z_1616615: |N'| =", cnt(N), "by least divisor (outside sum 0):", by)
for p in (5, 7, 11, 13, 17, 19):
    print("  classes modulo", p, sizes_of(level_groups(B, p, 1)))
