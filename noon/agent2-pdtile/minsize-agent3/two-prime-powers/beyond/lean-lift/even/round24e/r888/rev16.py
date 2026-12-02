"""Role R888, revision.  Referee r888a's two multisets of sixteen elements that are not large and have 78 signings in N'
(its R3), recounted with my counter (exactn.Signings.bad_at at every divisor), with Statement U (i), (v) asserted."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
from u16test import large_at, fives_at, S16, SUM
for n, A in ((175, [0, 0, 0, 0, 10, 30, 41, 50, 50, 61, 95, 100, 115, 131, 146, 151]),
             (5005, [140, 275, 280, 286, 1287, 1715, 1855, 1995, 2280, 2288, 2640, 3280, 3289, 3430, 3570, 4280])):
    Nm = np.zeros(65536, dtype=bool); byd = {}
    for e in exactn.divisors(n):
        idx = S16.bad_at(A, e); new = int((~Nm[idx] & (SUM[idx] != 0)).sum())
        if new: byd[e] = new
        Nm[idx] = True
    nA = int((Nm & (SUM != 0)).sum()); lg = large_at(A, n); fv = fives_at(A, n)
    sizes = {p: sorted([sum(1 for a in A if a % p == r) for r in set(a % p for a in A)], reverse=True) for p in (5, 7, 11, 13, 25) if n % p == 0}
    print(f'Z_{n} {A}: |N\'| = {nA}; large: {lg is not None}; fives: {fv}; signings outside F_0 by least divisor {byd}; sizes of the classes {sizes}')
    assert nA == 78 and lg is None and not fv and nA <= 80
print('rev16: both have 78 and are neither large nor fives (asserted)')
