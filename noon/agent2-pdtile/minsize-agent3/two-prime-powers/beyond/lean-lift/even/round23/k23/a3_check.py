"""Role K23.  The remark in Lemma A23 (A3): at the structure ((3,2^10); 0) of 11 with S_3 inside the class of three,
2048 signings are bad at 11^a * 3^(i_3) for a level a ABOVE the first live level of 11 at which the eleven classes
do not split (that level is not live).  One multiset on Z_(3*5*7*11^2), built here; exact counts by lib23."""
import numpy as np
import lib23, setm23
M = 23
S3 = [0, 1]; S5 = [3, 4, 5, 6]; S7 = [7, 8, 9, 10, 11, 12]
cls = [[0, 1, 2]] + [[3 + 2 * i, 4 + 2 * i] for i in range(10)]            # the class of three contains S_3
r3 = [0] * M; r5 = [0] * M; r7 = [0] * M; r121 = [0] * M
for j, x in enumerate(S3): r3[x] = j + 1
for j, x in enumerate(S5): r5[x] = j + 1
for j, x in enumerate(S7): r7[x] = j + 1
for c, cl in enumerate(cls):
    for x in cl: r121[x] = c + 11 * ((3 * c + 5) % 11)                    # one class modulo 11 = one class modulo 121
n = 3 * 5 * 7 * 121
B = [lib23.crt([r3[x], r5[x], r7[x], r121[x]], [3, 5, 7, 121]) for x in range(M)]
pr = setm23.predict(B, n); assert pr is not None
L = pr['live']; assert setm23.shape(L[11]) == ([(3,) + (2,) * 10], []) and L[11][0] == 1 and pr['nlive'][11] == 1
a33 = lib23.bad_at(B, 33); a363 = lib23.bad_at(B, 363); N = lib23.nsign(M)
v33 = np.zeros(N, bool); v33[a33] = True; v363 = np.zeros(N, bool); v363[a363] = True
print('modulus %d; 11 has the structure %s at level 1, its one live level; classes modulo 121: %s' % (n, setm23.shape(L[11]), lib23.sizes(B, 121)))
print('bad at 3*11: %d signings; bad at 3*121: %d signings; those at 3*121 inside those at 3*11: %s; all of those at 3*121 in E_3 (inside W): %s; the signings bad at 3*11 and not at 3*121: %d, of them outside W: %d' % (2 * a33.size, 2 * a363.size, bool((v363 <= v33).all()), bool((v363 <= pr['W']).all()), 2 * int((v33 & ~v363).sum()), 2 * int((v33 & ~v363 & ~pr['W']).sum())))
assert 2 * a33.size == 2050 and 2 * a363.size == 2048 and (v363 <= v33).all() and (v363 <= pr['W']).all()
assert (v33 == pr['H'][11]).all()
tot = lib23.count(B, n); print('the count of this multiset, every divisor: %d = 938808 + 3432 + 2: %s' % (tot, tot == 938808 + 3432 + 2))
