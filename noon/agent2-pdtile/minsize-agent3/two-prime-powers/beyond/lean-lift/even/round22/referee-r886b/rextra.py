# Referee's small extra checks: (1) the multiset of T14's Remark N14' on Z_385; (2) the arithmetic of my E-items.
import numpy as np
import rlib, runion
from runion import info, masks8, maxpart, check14

A = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]
n = 385
idx, n5, lv = info(A, n)
print("T14's multiset on Z_385: |N'| =", len(idx), " |N_5| =", len(n5), " live levels of 5:", lv)
rho = maxpart(idx, masks8(14))
print("  the largest number of signings of N' with one part on eight elements, over the 3003 parts:", int(rho.max()))
print("  list modulo 5:", sorted((len(v) for v in rlib.classes(A, 5).values()), reverse=True),
      " modulo 7:", sorted((len(v) for v in rlib.classes(A, 7).values()), reverse=True),
      " modulo 11:", sorted((len(v) for v in rlib.classes(A, 11).values()), reverse=True))
# by least divisor
Np, bm = rlib.nprime(A, n)
seen = np.zeros(1 << 14, dtype=bool)
first = {}
for d in sorted(bm):
    new = bm[d] & Np & ~seen
    if new.sum():
        first[d] = int(new.sum())
    seen |= bm[d]
print("  N' by least divisor:", first)
check14(A, n)
print("  check14 passed (Remark N14', U14 (i))")

# (2) my E-items.  Fourteen elements, not special: the pairs (rho, n) that U14's proof allows
opts = [(11, 22), (10, 34), (11, 32)]        # N_5 empty or |N_5| <= 20; (4,4,2,2,2); (6,2,2,2,2) not special
best = 0
for r2, n2 in opts:
    for r3, n3 in opts:
        best = max(best, (r2 + r3) * 96 + n2 * n3 // 2)
print("(d) neither special, by the pairs (rho, n):", best)
one = max(16 * 96 + r3 * 96 + min(n3, 34) for r3, n3 in opts)
print("(d) exactly one special:", one)
print("(d) both special with n_1 <= 8 (Fact E16):", 32 * 8 + 34, " with 10:", 32 * 10 + 34)
# (e): the top vector has T_Y <= 34 (Y in the class of eight: A_2 or A_3 special) or n_3 <= 22
print("(e): top vector:", max(2082 + 34, 2082 + 34 * 22 // 2), " the other vectors:", 1480 + 578)
tot = max(best, one, 32 * 8 + 34, 2082 + 34 * 22 // 2, 1480 + 578)
print("S' at most", tot, "; the row:", 103616 + 16192 + tot + 8206, "; to spare", 131498 - (103616 + 16192 + tot + 8206))
# the row without both remarks: which cases the argument closes (room for S': 131498 - 103616 - 16192 - 8206)
room = 131498 - 103616 - 16192 - 8206
print("room for S' beside 8206:", room)
print("  A_1 not large, N_5(A_1) not empty (n_1 <= 78):", 32 * 78 + 578)
print("  N_5(A_1) empty (118), N_5(A_2), N_5(A_3) not empty: ", 22 * 118 + 578, 27 * 118 + 34, 32 * 102 + 34)
print("  N_5(A_1) empty (118), N_5(A_2) empty (15; 30), N_5(A_3) not empty, not special:", 26 * 118 + 30 * 34 // 2, " special:", 31 * 118 + 30)
print("  all three empty:", 30 * 118 + 30 * 30 // 2)
