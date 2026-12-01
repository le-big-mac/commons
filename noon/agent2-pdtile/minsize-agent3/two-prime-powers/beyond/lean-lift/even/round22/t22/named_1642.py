"""T22: one multiset of the row (16,4,2), with its pieces: the best of that first split that my search B met (by hash
830264, on Z_467775; four single elements).  Every signing, every divisor (fast22).  ASSERTED: (R0), |E| = 91520,
E inside II, each piece at most its column, the whole at most the row."""
import numpy as np
import fast22, tlib22, tables22
n = 467775
B = [29440, 29440, 81220, 101320, 101320, 215005, 215005, 223045, 262130, 262130, 311265, 311265, 317500, 317500, 421420, 422235, 422235, 440650, 440650, 464020, 464020, 464020]
j0, s, parts = tlib22.split3(B, n); bs = fast22.bad_sets(B, n); F0 = bs[1]; v3 = tlib22.v3
U = lambda ds: np.any([bs[d] for d in ds], axis=0)
ds = [d for d in bs if d > 1]; bad = U(ds) & ~F0; Np = U([d for d in ds if d % 3]) & ~F0
II = U([d for d in ds if v3(d) == j0]); III = U([d for d in ds if v3(d) > j0])
A = fast22.signsf(22); sums = [A[:, p].sum(axis=1) for p in parts]
E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0); c = lambda x: 2 * int(x.sum())
sp, e, ii, iii_rules, iii, npr, first, tot, why = {r[0]: r for r in tables22.rows22()}[s]
print("Z_%d, first split %s at level %d: %d bad signings = 705432 + %d; equal sums %d, the rest of II outside F_0 %d (column %d), III outside F_0 %d (column %d), N' %d; the row: %d" % (n, s, j0, c(bad) + c(F0), c(bad), c(E), c(II & ~F0 & ~E), ii, c(III & ~F0), iii, c(Np), tot))
assert s == (16, 4, 2) and c(F0) == 705432 and not (bad & ~Np & ~II & ~III).any() and c(E) == e == 91520 and not (E & ~II).any() and c(II & ~F0 & ~E) <= ii and c(III & ~F0) <= iii and c(Np) <= 8206 and c(bad) <= tot
