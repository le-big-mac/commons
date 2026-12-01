# Referee (for E): classes of fourteen with |Z_0| = 580 and another structure at 7 than T14's multiset:
# T14's multiset on Z_945 with the residue modulo 7 of one pair replaced by that of another pair (42 variants),
# and with all seven pairs in one class modulo 7 (so the class lives on Z_135); and the climb's second multiset.
import sys
from zz14lib import *

T14M = [97, 127, 298, 469, 481, 500, 870]
n = 945
def crt3(r27, r5, r7):
    for x in range(n):
        if x % 27 == r27 and x % 5 == r5 and x % 7 == r7:
            return x
def show(lab, X, n):
    p = pieces14(X, n)
    prof5 = sorted([sum(1 for x in X if x % 5 == r) for r in range(5)], reverse=True)
    prof7 = sorted([sum(1 for x in X if x % 7 == r) for r in range(7)], reverse=True)
    print(lab, "| Z_%d" % n, sorted(X), "| 3-split", p["sizes"], "| Z", p["Z"], "| II", p["II"], "III", p["III"], "| N'", p["Np"], "| bad", p["bad"],
          "| at 5:", prof5, "| at 7:", prof7, flush=True)
    return p
show("T14's multiset", [x for x in T14M for _ in range(2)], n)
keep = []
for i in range(7):
    for j in range(7):
        if i == j:
            continue
        vals = list(T14M)
        vals[i] = crt3(T14M[i] % 27, T14M[i] % 5, T14M[j] % 7)
        X = [x for x in vals for _ in range(2)]
        p = show("pair %d takes the residue modulo 7 of pair %d" % (T14M[i], T14M[j]), X, n)
        if p["Z"] == 580:
            keep.append((T14M[i], T14M[j], sorted(X), p["Np"]))
print("variants with |Z_0| = 580:", len(keep), "of 42")
# all in one class modulo 7: the same as the multiset reduced modulo 135
X135 = [x % 135 for x in T14M for _ in range(2)]
show("T14's multiset reduced modulo 135", X135, 135)
X405 = [(3 * x + 1) % 405 for x in X135]
show("the same, split level 2, on Z_405", X405, 405)
show("the climb's multiset", [1142, 1142, 1411, 1411, 1439, 1439, 2255, 2255, 2708, 2708, 2720, 2720, 2766, 2766], 2835)
