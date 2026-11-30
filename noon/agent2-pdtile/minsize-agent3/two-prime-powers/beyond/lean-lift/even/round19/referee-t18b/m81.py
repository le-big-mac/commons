# Second look, Corollary M' (second sentence): three classes of six that lie each in one class modulo 3 (the classes
# of a multiset with split level 1), on Z_27: the split levels of the classes are 2, 3 or none.  All tree shapes, all
# triples: the largest number of triples of bad signings bad at one common divisor, not all of sum 0.  The corollary
# says at most 1200 (so that 81 must divide the modulus for 1248).  On Z_81 with levels 2, 3, 4: 1248 for comparison.
import sys
sys.argv = ['k6test.py', 'rand', '1', '0']
import k6test as k
import numpy as np
from ref18core import divisors

for n, depth, lo in ((27, 3, 2), (81, 4, 3), (81, 4, 2)):
    ds = divisors(n)
    vecs = set()
    nsh = 0
    for sh in k.trees(6, depth):
        K = k.realise(sh)
        j, sp = k.split_of(K, n)
        if j is not None and j < lo:
            continue
        nsh += 1
        vecs.add(k.subset_vectors(k.profile(K, n), ds))
    vl = sorted(vecs)
    sg = k.signs_vec(ds)
    A = np.array([v[0] for v in vl], dtype=np.int64)
    Z = np.array([v[1] for v in vl], dtype=np.int64)
    best = 0
    for i in range(len(vl)):
        T = np.einsum('d,jd,kd->jk', sg * A[i], A, A) - np.einsum('d,jd,kd->jk', sg * Z[i], Z, Z)
        best = max(best, int(T.max()))
    print('Z_%d, classes of six with split level at least %d or none: shapes %d, profiles %d, ordered triples %d, largest number of triples %d'
          % (n, lo, nsh, len(vl), len(vl) ** 3, best))
    if (n, lo) != (81, 2):
        assert best <= 1200
