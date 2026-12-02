# Lemma S1086 (c), (d) and Theorem R1086: the bound SX + SY + SZ for S' over ALL placements (k_X, k_Y, k_Z) of the
# three classes of the row in the five classes of a heavy B, for the thirteen heavy lists; asserts the sums of the theorem.
# usage: sprime86.py [IIIMAX [n16 n14]]    (n16, n14: the bounds for N' of a union of sixteen, of fourteen elements that is
# not a full group at level i; 96 and 22 in the lemma; 118 and 30 without the Remarks N16' and N14': Remark V)
import sys
from lib86 import *
IIIMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 61472
n16 = int(sys.argv[2]) if len(sys.argv) > 3 else 96
n14 = int(sys.argv[3]) if len(sys.argv) > 3 else 22
E = 393840; TARGET = 501954
assert E == 2 * (210 * 56 * 15 + 120 * 28 * 6 + 45 * 8 * 1)
nplace = 0; rowmax = 0; allS = 0; over = []
for s in NB24:
    best = (-1, None); cnt = 0
    for kZ in vecs(6, s):
        capY = tuple(s[c] - kZ[c] for c in range(5))
        for kY in vecs(8, capY):
            kX = tuple(s[c] - kZ[c] - kY[c] for c in range(5))
            assert sum(kX) == 10 and min(kX) >= 0
            cnt += 1
            SX, SY, SZ, sx, sy, nxz, nyz = sbound(kX, kY, kZ, n16, n14)
            assert SX <= 9520 and SY <= 8568 and SZ <= 2312
            tot = SX + SY + SZ
            if tot > best[0]: best = (tot, (kX, kY, kZ, sx, sy, SX, SY, SZ))
    nplace += cnt
    total = E + IIIMAX + best[0] + NB24[s]
    rowmax = max(rowmax, total); allS = max(allS, best[0])
    print("%-16s placements %6d  largest SX+SY+SZ %6d  at k_X, k_Y, k_Z = %s %s %s (X u Z %s, Y u Z %s; %d + %d + %d)  with N24's %d: row at most %d, %d below %d" % (
        s, cnt, best[0], best[1][0], best[1][1], best[1][2], best[1][3], best[1][4], best[1][5], best[1][6], best[1][7], NB24[s], total, TARGET - total, TARGET))
    if total > TARGET: over.append(s)
notheavy = E + IIIMAX + 20400 + 17440
print("III deg at most %d; a union that is not a full group at level i: at most %d (sixteen elements), %d (fourteen)" % (IIIMAX, n16, n14))
print("placements in all: %d; the largest bound for S' under a heavy list: %d" % (nplace, allS))
print("B not heavy: %d + %d + 20400 + 17440 = %d, %d below %d" % (E, IIIMAX, notheavy, TARGET - notheavy, TARGET))
print("the row: at most %d outside sum 0 (%d in all), %d below %d" % (max(rowmax, notheavy), max(rowmax, notheavy) + 2704156, TARGET - max(rowmax, notheavy), TARGET))
if (n16, n14) == (96, 22):
    assert not over and max(rowmax, notheavy) <= TARGET
    if IIIMAX == 61472: assert max(rowmax, notheavy) == 500952 and allS == 18086
    if IIIMAX == 60176: assert max(rowmax, notheavy) == 499656
    print("ASSERTED: every placement of every heavy list, and B not heavy, at most %d" % TARGET)
else:
    print("lists above %d: %s" % (TARGET, over if over else "none"))
