# Copy B of the referee.  Two special decorations for Corollary 3 (i).
import sys
from fractions import Fraction
from cor23_test import check
from vals import K
which = sys.argv[1]
if which == 'B':
    # reading B of "new at d" (v_(d/p) must exist and differ) breaks (C3) with QQ empty: a full group over {1,2,3,4}
    D = [1, 6, 11, 16, 21, 5, 10, 15, 20]; L = 25
    res = check(D, L)
    print("Z_25", D, "K =", K(D, L), "; (C3) fails, reading A:", res['fail3'], "sets QQ; reading B:", res['fail3B'], "sets QQ (of 2: empty, {5}); expected counts at powers of 5:", res['nq'])
if which == 'coinc':
    # Z_15, 24 elements: classes modulo 3 of sizes (4, 10, 10), classes modulo 5 of sizes (0, 6, 6, 6, 6):
    # at the constant signings v_3 = v_1 + 30 = v_5: one value of the parity of r met at 3 and at 5
    D = []
    for t in (1, 2, 3, 4):
        n1, n2 = (3, 2) if t <= 2 else (2, 3)
        for c, n in ((0, 1), (1, n1), (2, n2)):
            b = [x for x in range(15) if x % 5 == t and x % 3 == c][0]
            D += [b] * n
    L = 15
    print("Z_15", sorted(D), len(D), "elements")
    res = check(D, L)
    print("(C2) failures:", res['fail2'], "; (C3) failures reading A:", res['fail3'], "; sets QQ with a strict signing:", res['strict'], "of 4; counts at prime powers:", {q: (str(a), str(b)) for q, (a, b) in res['nq'].items()})
