# Referee's built multisets: S' without a large union (B in two classes modulo 5, not one full group), and the kind of (f) with 7.
import sys
from lib888 import *
from run888 import build

def show(name, n, r5, r7=None, r3=None):
    X = []
    for j in range(3):
        X.append(build(n, r3[j] if r3 else [j] * 8, r5[j], r7[j] if r7 else [0] * 8))
    r = analyse(X, n, name=name)
    return r

# E1: two unions are two full groups (7,1,1,1,1) with (1^5) at level 2 of 5; B lies in two classes modulo 5
r = show("E1 (unions (7,1,1,1,1)+(1^5), no large union)", 75,
         [[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]])
assert r["nlarge"] == 0 and r["S"] >= 2450
# E2: two unions are ((6,2,2,2,2); 2)
r = show("E2 (unions ((6,2,2,2,2); 2), no large union)", 75,
         [[0] * 6 + [1, 1], [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]])
assert r["nlarge"] == 0 and r["S"] >= 1800
# E1 with 7: the two classes of seven and one (2,1,1,1,1,1,1) at 7, the third too
r = show("E1 with every class (2,1^6) at 7", 525,
         [[0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]],
         [[0, 0, 1, 2, 3, 4, 5, 6]] * 3)
assert r["nlarge"] == 0
# E3: (5,3,1,1,1)+(1^5) twice
r = show("E3 (unions (5,3,1,1,1)+(1^5))", 75,
         [[0] * 5 + [5] * 3, [0] * 5 + [5] * 3, [10, 15, 20, 1, 6, 11, 16, 21]])
# E4: (5,1^4) with (3,1^4)
r = show("E4 (unions (5,1,1,1,1)+(3,1,1,1,1))", 75,
         [[0] * 5 + [1] * 3, [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]])
# F1: the kind of (f) with every class (2,1^6) at 7 on Z_105 (S' = 6272 + 36)
r = show("F1 (the kind of (f), every class (2,1^6) at 7)", 105,
         [[0] * 8, [0] * 8, [1, 1, 2, 2, 3, 3, 4, 4]], [[0, 0, 1, 2, 3, 4, 5, 6]] * 3)
assert r["S"] == 6308
# F2: the kind of (f), the class of sixteen (4,4,4,2,2) modulo 25, every class (2,1^6) at 7
r = show("F2 (the kind of (f), second level (4,4,4,2,2), every class (2,1^6) at 7)", 525,
         [[0, 0, 5, 5, 10, 10, 15, 20], [0, 0, 5, 5, 10, 10, 15, 20], [1, 1, 2, 2, 3, 3, 4, 4]], [[0, 0, 1, 2, 3, 4, 5, 6]] * 3)
print("extra888: done; no assertion failed")
