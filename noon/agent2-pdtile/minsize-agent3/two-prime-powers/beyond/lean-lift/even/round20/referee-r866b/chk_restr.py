# Check of list_c2.max_restr against exact counts: for every k_X below an order of (4,4,2,2,2) or (6,2,2,2,2) the multiset
# X u Y on Z_5 and on Z_35 (X u Y also one full group (2^7) of 7, so that the two constant signings are in N'), the largest
# number of signings of N'(X u Y) with one given part on X, and on Y, counted from the definition.
import itertools
import numpy as np
import cyc
from list_c import A_LIST
from list_c2 import max_restr

ST = cyc.sums_table(14)
n_chk = 0
for a in A_LIST:
    for kX in itertools.product(*[range(x + 1) for x in a]):
        if sum(kX) != 8:
            continue
        kY = tuple(x - y for x, y in zip(a, kX))
        r5 = [c for c in range(5) for _ in range(kX[c])] + [c for c in range(5) for _ in range(kY[c])]
        for n in (5, 35):
            if n == 5:
                A = r5
            else:
                # residues modulo 7: seven pairs; pair up positions arbitrarily (0,1), (2,3), ...
                r7 = [t // 2 for t in range(14)]
                A = [(r5[t] * 21 + r7[t] * 15) % 35 for t in range(14)]
                assert all(A[t] % 5 == r5[t] and A[t] % 7 == r7[t] for t in range(14))
            Np, by = cyc.nprime_small(A, n)
            idx = np.nonzero(Np)[0]
            if n == 35:
                assert Np[0] and Np[(1 << 14) - 1]          # the constants are in N'
            cx = int(np.unique(idx & 255, return_counts=True)[1].max())
            cy = int(np.unique(idx >> 8, return_counts=True)[1].max())
            mx, my = max_restr(kX, kY), max_restr(kY, kX)
            assert cx <= mx and cy <= my, (a, kX, n, cx, mx, cy, my)
            if n == 35:
                assert cx == mx and cy == my, ('not attained', a, kX, cx, mx, cy, my)
            n_chk += 1
print('checked', n_chk, 'multisets of fourteen: the exact largest counts by a part on X and on Y are at most max_restr, and equal to it on Z_35 (with the constants)')
