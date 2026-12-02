# Referee: (1) the author's built variants recounted by my counter; (2) a multiset of the row with |N'(B)| = 30928;
# (3) one with |N'(A')| = 2178; (4) a multiset with split level 2 (so that the clause "bad below the split level" meets a case).
import sys
import cnt24
from cnt24 import row, crt, FAIL

which = sys.argv[1]
if which == "variants":
    for line in open(sys.argv[2]):
        if "|" not in line:
            continue
        name, n, els = [s.strip() for s in line.split("|")]
        B = [int(x) for x in els.split(",")]
        row(B, int(n), "[author's variant] " + name)
if which == "built":
    # (2) (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11; the residues modulo 3 put 14, 6, 4 elements in the classes
    r5 = [0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4]
    r7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6]
    r11 = [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for r3 in ([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2], [0, 1, 2, 0, 1, 2, 0, 0, 0, 0, 0, 1]):
        B = []
        for i in range(12):
            B += [crt([r3[i], r5[i], r7[i], r11[i]], [3, 5, 7, 11])] * 2
        row(B, 1155, "[N'(B) = 30928 inside the row? residues modulo 3 of the pairs %s]" % (r3,))
    # (3) A' = X u Y as (4,4,4,4,4) at 5 and (4,4,4,2,2,2,2) at 7; Z anywhere
    r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1]
    r7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 0, 3]
    r3 = [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2]
    B = []
    for i in range(12):
        B += [crt([r3[i], r5[i], r7[i]], [3, 5, 7])] * 2
    row(B, 105, "[N'(A') = 2178 inside the row?]")
    # (4) split level 2: the multiset of Remark L (4) under b -> 3b + 1 on Z_1215, and the best multiset known under b -> 3b + 2 on Z_25515
    base = sorted([0, 1, 84, 87, 136, 249, 261, 271, 327, 333] * 2 + [326] * 4)
    row([3 * b + 1 for b in base], 1215, "[split level 2: Remark L (4) under b -> 3b + 1]")
    V0 = [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544]
    row([3 * b + 2 for b in V0], 25515, "[split level 2: the best multiset known on Z_8505 under b -> 3b + 2]")
print("FAILURES:", len(FAIL), FAIL)
