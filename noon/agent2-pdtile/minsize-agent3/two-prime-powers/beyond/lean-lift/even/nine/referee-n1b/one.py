import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
import ten
def crtv(r3, r5, r7=None):
    n = 15 if r7 is None else 105
    for x in range(n):
        if x % 3 == r3 % 3 and x % 5 == r5 and (r7 is None or x % 7 == r7): return x
# (6,3,1) on Z_105: C_6 class 0 mod 3, digits mod 5 (0,0,1,2,3,4), mod 7 (1..6); C_3 = three elements 0 mod 35, class 2; u = 0 mod 35, class 1
B = [crtv(0, a, b) for a, b in zip((0, 0, 1, 2, 3, 4), (1, 2, 3, 4, 5, 6))] + [35, 35, 35] + [70]
print('(6,3,1) design on Z_105', B, ten.analyse(B, 105))
# (4,3,3) on Z_45
def c45(r9, r5):
    for x in range(45):
        if x % 9 == r9 and x % 5 == r5: return x
B = [c45(0, 1), c45(0, 2), c45(0, 3), c45(0, 4), c45(1, 0), c45(4, 0), c45(7, 0), c45(2, 0), c45(5, 0), c45(8, 0)]
print('(4,3,3) design on Z_45', B, ten.analyse(B, 45))
ten.report()
