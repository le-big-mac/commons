"""T20, last replacements: (1) for the multiset of Remark III, the number of signings that lie in exactly one, two,
three and four of the four pieces E, the rest of II, III \\ F_0, N' (exact, all 2^20 signings, fast20); the numbers of
the third referee's replacement R1 are ASSERTED.  (2) the second referee's multiset on Z_35 for 2170: |N'| ASSERTED."""
import numpy as np, fast20, lib20
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
B = [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172, 1, 1, 2, 2]; n = 8505
assert sorted(len([b for b in B if b % 3 == r]) for r in range(3)) == [2, 2, 16]
bs = fast20.bad_sets(B, n); F0 = bs[1]; N = len(F0); A = fast20.signsf(20)
U = lambda ds: np.any([bs[d] for d in ds], axis=0) if ds else np.zeros(N, dtype=bool)
ds = [d for d in bs if d > 1]
sums = [A[:, [i for i in range(20) if B[i] % 3 == r]].sum(axis=1) for r in range(3)]
E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0)
II = U([d for d in ds if v3(d) == 1]); III = U([d for d in ds if v3(d) > 1]) & ~F0; NP = U([d for d in ds if d % 3]) & ~F0
S = II & ~F0 & ~E; bad = U(ds) & ~F0
assert not (E & ~II).any() and not (bad & ~(E | S | III | NP)).any()
c = lambda x: 2 * int(x.sum()); k = E.astype(int) + S.astype(int) + III.astype(int) + NP.astype(int)
by = [c(k == j) for j in (1, 2, 3, 4)]
print('Remark III, Z_%d %s: |E| = %d, rest of II = %d, |III \\ F_0| = %d, |N\'| = %d, sum of the four %d; bad outside F_0 %d' % (n, B, c(E), c(S), c(III), c(NP), c(E) + c(S) + c(III) + c(NP), c(bad)))
print('   signings in exactly one, two, three, four of the four pieces: %s; of the rest of II, in III \\ F_0 and in N\': %d; in E and another piece: %d' % (by, c(S & III & NP), c(E & (S | III | NP))))
assert (c(E), c(S), c(III), c(NP), c(bad)) == (22880, 544, 9392, 2048, 33776) and by == [33232, 0, 544, 0] and c(S & III & NP) == 544
assert 33232 + 544 == 33776 and 33232 + 3 * 544 == 34864 and 34864 - 33776 == 1088
B2 = [6, 6, 25, 25, 14, 14, 22, 22, 1, 1, 0, 0, 33, 33, 3, 3, 7, 7, 9, 9]; b2 = fast20.bad_sets(B2, 35)
n2 = 2 * int(((b2[5] | b2[7] | b2[35]) & ~b2[1]).sum())
print('the second referee\'s multiset for 2170, Z_35 %s: |N\'| = %d; classes modulo 5: %s, modulo 7: %s; outside F_0 at 5: %d, at 7: %d, at 35: %d' % (B2, n2, lib20.classes(B2, 5), lib20.classes(B2, 7), 2 * int((b2[5] & ~b2[1]).sum()), 2 * int((b2[7] & ~b2[1]).sum()), 2 * int((b2[35] & ~b2[1]).sum())))
assert n2 == 2170 and lib20.classes(B2, 5) == (4, 4, 4, 4, 4)
assert 34434 - 26656 - 1120 - 4512 == 2146 and 2 * 9278 + 2178 == 20734
print('all assertions of the last replacements hold')
