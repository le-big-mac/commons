"""T24: the planner's lead for L996 ("II <= |N(X u Y)| times the largest number of signings of N(X u Z) with one given part
on X, which would have to be at most 259 [guessed]") on the families of Remark L996': the number of signings of N(X u Z)
whose part on X is six equal signs, counted exactly (fast24) on Z_105, Z_1155 and Z_15015.  ASSERTED: the three counts are
252, 262 and 265 (126 at 5, 126 at 7, 10 at 11, 3 at 13)."""
import numpy as np
import fast24, tlib24
def fam(primes):
    res = {5: ([0, 0, 1, 2, 3, 4], [0] * 9), 7: ([1, 2, 3, 4, 5, 6], [0] * 9), 11: ([1, 2, 3, 4, 5, 6], [0] * 5 + [7, 8, 9, 10]), 13: ([1, 2, 3, 4, 5, 6], [0] * 3 + [7, 8, 9, 10, 11, 12])}
    X = [tlib24.crt([(3, 0)] + [(p, res[p][0][i]) for p in primes]) for i in range(6)]
    Z = [tlib24.crt([(3, 2)] + [(p, res[p][1][k]) for p in primes]) for k in range(9)]
    return X, Z
for primes, want in (((5, 7), 252), ((5, 7, 11), 262), ((5, 7, 11, 13), 265)):
    n = 3; 
    for p in primes: n *= p
    X, Z = fam(primes); A = X + Z; p_ = fast24.pieces(A, n, want_sets=True); N = p_['sets']['Np']
    idx = np.arange(1 << 14); allplus = (idx & 31) == 0            # the signs of the elements 1..5 are + (element 0 has + in this numbering): six equal signs + on X
    c = int((N & allplus).sum()); by = {}
    print('Z_%d: |N(X u Z)| = %d; signings of N(X u Z) with six signs + on X: %d (the planner\'s way needs at most 259; 1202 times this number: %d; the row needs II <= 311834)' % (n, p_['Np'], c, 1202 * c))
    assert p_['F0'] == 0 and c == want
