"""T22, AFTER THE REPORTS: Remark NN on the second referee's two multisets on Z_945 (where the pairs "N with N" are
not empty): the pairs of bad signings of the two classes with a common d, 9 | d, sums not adding up to 0 (= |III \\ F_0|),
and those of them that have NO common divisor e > 1 prime to 3 (= |III°(B)|), asserted at most the number of their case
without "N with N" (after22.L175n, L157n)."""
import numpy as np
import lib22, tlib22, after22
n = 945
def run(name, C, K, cap):
    ds = [d for d in lib22.divisors(n) if d % 9 == 0]; d0 = [d for d in lib22.divisors(n) if d % 3 and d > 1]
    tC, tK = tlib22.bad_table(C, ds + d0), tlib22.bad_table(K, ds + d0); sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    M = (np.array([tC[d] for d in ds]).astype(np.int32).T @ np.array([tK[d] for d in ds]).astype(np.int32)) > 0; M &= (sC[:, None] + sK[None, :]) != 0
    M0 = (np.array([tC[d] for d in d0]).astype(np.int32).T @ np.array([tK[d] for d in d0]).astype(np.int32)) > 0
    c, c2 = int(M.sum()), int((M & ~M0).sum())
    print('%s on Z_945, classes %s and %s: |III \\ F_0| = %d; of them with no common divisor e > 1 prime to 3 of the two parts: %d (the number of the case without "N with N": %d)' % (name, tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2], c, c2, cap))
    assert c2 <= cap
run('(17,5)', [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1], [378, 567, 756, 630, 504], after22.L175n()['K (3,1,1), j_K = j_C, C (15,1,1)'])
run('(15,7)', [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811], [189, 891, 837, 405, 540, 738, 180], 35000)
