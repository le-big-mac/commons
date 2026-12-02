"""Reader of the numbers: the box multisets of sections 35 and 41 (and 36, as J20's Remark J4 has it) multiplied by an odd k,
on Z_(k n): the bad signings counted exactly at every divisor of k n and held, signing by signing, against those on Z_n.
Also: the box multisets reduced modulo proper divisors n/p of their modulus (is the record lost there?)."""
import numpy as np
from badcount_n import cut_boxes, count

boxes = cut_boxes()
for m, ks in ((18, (3, 11)), (20, (5,)), (22, (3, 13))):
    B, n, _ = boxes[m]
    t0, o0, _, _, per0, bad0 = count(B, n)
    for k in ks:
        Bk = [k * b for b in B]
        t, o, _, _, per, bad = count(Bk, k * n)
        print('m = %d: k = %d, Z_%d (%d divisors): %d bad signings, %d outside "sum 0"; the same signings as on Z_%d: %s'
              % (m, k, k * n, len(per), t, o, n, bool(np.array_equal(bad, bad0))))
    # reductions modulo n/p
    for p in (3, 5, 7, 11):
        if n % p == 0:
            q = n // p
            t, o, _, _, per, bad = count([b % q for b in B], q)
            print('m = %d: the box multiset reduced modulo %d = %d/%d: %d bad signings, %d outside "sum 0" (%d fewer)' % (m, q, n, p, t, o, t0 - t))
