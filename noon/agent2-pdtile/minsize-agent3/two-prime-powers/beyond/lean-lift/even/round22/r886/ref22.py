"""R886: Statement U14 (i) on the multiset of T14's Remark N14' that has |N'| = 22 with N_5 empty
([1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345] on Z_385): for every choice of six of its fourteen elements as Y
(3003 choices), the largest number of signings of N' with one part on the eight others; asserted at most 11."""
import itertools
import numpy as np
import lib886
A = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]; n = 385
N1 = lib886.nprime(A, n); i1, L, g = lib886.levels5(A, n)
print('Z_%d %s: |N\'| = %d; first live level of 5: %s; one full group: %s' % (n, A, len(N1), i1, L)); assert len(N1) == 22
worst = 0; k = 0
for Y in itertools.combinations(range(14), 6):
    X = [i for i in range(14) if i not in Y]
    rho = lib886.max_restrict(N1, X); worst = max(worst, rho); k += 1
    assert rho <= 11
print('%d choices of Y: the largest number of signings of N\' with one part on X is %d (asserted at most 11)' % (k, worst))
