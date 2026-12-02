# Lemma S1086 (c), (d), Statement S15982 and Theorem R1086: the bound SX + SY + SZ for S' over ALL placements
# (k_X, k_Y, k_Z) of the three classes of the row in the five classes of a heavy B, for the thirteen heavy lists.
# usage: sprime86.py [IIIMAX [n16 n14 [WIDE [NB]]]]
#   n16, n14: the bounds for N' of a union of sixteen, of fourteen elements that is not a full group at level i
#             (96 and 22 in the lemma; 118 and 30 without the Remarks N16' and N14': Remark V)
#   WIDE = 1: a union inside one class of B takes max(n16*70, 6720 + 560) and max(n14*252, 6300 + 90) for 136*70 and
#             34*252, and B not heavy takes the 15982 of Statement S15982 for 20400 (referee r1086b's argument)
#   NB = final | noprop | returned: N24's numbers for the four lists with a class of twelve, fourteen or sixteen as they
#        stand, without its Propositions T24 and P24, or as N24 was returned (Remark V (V5))
# ASSERTS in the program itself (changed after the reports: before, the per-list numbers were checked by chk86.py on the
# printed output only): for the forms of the text the largest SX + SY + SZ of EACH list and the sum of EACH list.
import sys
from lib86 import *
IIIMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 61472
n16 = int(sys.argv[2]) if len(sys.argv) > 3 else 96
n14 = int(sys.argv[3]) if len(sys.argv) > 3 else 22
WIDE = len(sys.argv) > 4 and sys.argv[4] == '1'
NBK = sys.argv[5] if len(sys.argv) > 5 else 'final'
NB = dict(NB24)
if NBK == 'noprop': NB.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
if NBK == 'returned': NB.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27952, (16,2,2,2,2): 27432, (12,6,2,2,2): 27126})
E = 393840; TARGET = 501954
assert E == 2 * (210 * 56 * 15 + 120 * 28 * 6 + 45 * 8 * 1)
assert SXALL == 7280 and SYALL == 6390 and W16[0] == 6720 and W14[0] == 6300
SALL = max(n16 * 70, W16[0] + 560) + max(n14 * 252, W14[0] + 90) + 2312        # Statement S15982 (with n16, n14)
nplace = 0; rowmax = 0; allS = 0; over = []; bylist = {}
for s in NB:
    best = (-1, None); cnt = 0
    for kZ in vecs(6, s):
        capY = tuple(s[c] - kZ[c] for c in range(5))
        for kY in vecs(8, capY):
            kX = tuple(s[c] - kZ[c] - kY[c] for c in range(5))
            assert sum(kX) == 10 and min(kX) >= 0
            cnt += 1
            SX, SY, SZ, sx, sy, nxz, nyz = sbound(kX, kY, kZ, n16, n14, WIDE)
            assert SX <= 9520 and SY <= 8568 and SZ <= 2312
            if WIDE and (n16, n14) == (96, 22): assert SX <= 7280 and SY <= 6390 and SX + SY + SZ <= 15982
            tot = SX + SY + SZ
            if tot > best[0]: best = (tot, (kX, kY, kZ, sx, sy, SX, SY, SZ))
    nplace += cnt
    total = E + IIIMAX + best[0] + NB[s]
    rowmax = max(rowmax, total); allS = max(allS, best[0]); bylist[s] = (best[0], total)
    print("%-16s placements %6d  largest SX+SY+SZ %6d  at k_X, k_Y, k_Z = %s %s %s (X u Z %s, Y u Z %s; %d + %d + %d)  with N24's %d: row at most %d, %d below %d" % (
        s, cnt, best[0], best[1][0], best[1][1], best[1][2], best[1][3], best[1][4], best[1][5], best[1][6], best[1][7], NB[s], total, TARGET - total, TARGET))
    if total > TARGET: over.append(s)
snh = SALL if WIDE else 20400
notheavy = E + IIIMAX + snh + 17440
print("III deg at most %d; a union that is not a full group at level i: at most %d (sixteen elements), %d (fourteen); unions in one class: %s; N24's numbers: %s" % (IIIMAX, n16, n14, "Statement S15982" if WIDE else "136*70 and 34*252", NBK))
print("placements in all: %d; the largest bound for S' under a heavy list: %d" % (nplace, allS))
print("B not heavy: %d + %d + %d + 17440 = %d, %d below %d" % (E, IIIMAX, snh, notheavy, TARGET - notheavy, TARGET))
top = max(rowmax, notheavy)
print("the row: at most %d outside sum 0 (%d in all), %d below %d" % (top, top + 2704156, TARGET - top, TARGET))
print("lists above %d: %s" % (TARGET, over if over else "none"))
if (n16, n14, NBK) == (96, 22, 'final'):
    assert not over and top <= TARGET and nplace == 182141
    S0 = {(6,6,4,4,4): 14232, (8,4,4,4,4): 14232, (14,4,2,2,2): 15846 if WIDE else 18024, (16,2,2,2,2): 15846 if WIDE else 18086}
    for s in NB:
        assert bylist[s][0] == S0.get(s, 14646), (s, bylist[s])
        assert bylist[s][1] == E + IIIMAX + S0.get(s, 14646) + NB24[s]
    if IIIMAX == 61472 and not WIDE:
        row = {(6,6,4,4,4): 500472, (8,4,4,4,4): 500328, (10,4,4,4,2): 499758, (6,6,6,4,2): 499014, (8,6,4,4,2): 498894, (12,4,4,2,2): 498510,
               (10,6,4,2,2): 498174, (14,4,2,2,2): 500952, (16,2,2,2,2): 500382, (8,6,6,2,2): 497214, (8,8,4,2,2): 497102, (12,6,2,2,2): 497054, (10,8,2,2,2): 496654}
        for s in NB: assert bylist[s][1] == row[s], s
        assert top == 500952 and allS == 18086 and notheavy == 493152
    if IIIMAX == 60176 and not WIDE: assert top == 499656
    if IIIMAX == 61376 and not WIDE: assert top == 500856
    if IIIMAX == 61472 and WIDE: assert top == 500472 and bylist[(14,4,2,2,2)][1] == 498774 and bylist[(16,2,2,2,2)][1] == 498142 and notheavy == 488734 and allS == 15846
    if IIIMAX == 61376 and WIDE: assert top == 500376 and bylist[(6,6,4,4,4)][1] == 500376
    if IIIMAX == 60176 and WIDE: assert top == 499176
    print("ASSERTED in this program: the largest SX + SY + SZ of each list, the sum of each list, B not heavy, and the row at most %d" % top)
