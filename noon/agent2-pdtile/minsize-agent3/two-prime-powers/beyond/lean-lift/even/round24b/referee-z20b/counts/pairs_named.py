# pairs_named.py -- sixteen elements U = X + Y with 3-split (10,6): |Z(U)| against 828, on the pairs of R1064's Remark E3;
# also the claim |Z_III(C)| = 6 |Z(U)| for C = U + four equal elements, on one case.
import time
from zc20 import analyze, show
named = [
 ('E3 pair, 820 in the proof set', 31185, [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009], [1540, 12475, 6160, 17095, 30625, 1870]),
 ('E3 pair, 828 in the proof set', 6891885, [0, 0, 1837836, 1837836, 3675672, 3675672, 4747743, 4747743, 1225224, 1225224], [4959955, 1540540, 5432350, 2854930, 3024385, 157795]),
]
for name, n, X, Y in named:
    t = time.time(); r = analyze(n, X + Y)
    print(name, 'on Z_%d:' % n, 'X =', X, 'Y =', Y)
    print("   |Z(U)| = %d (828: %s); Z in N' = %d; III minus F_0 = %d; III minus (F_0 u N') = %d   (%.1f s)" % (r['Z'], 'ABOVE' if r['Z'] > 828 else 'not above', r['Z_in_Np'], r['III_out_F0'], r['III_out_F0_Np'], time.time() - t))
    print('   ', show(r), flush=True)
n, X, Y = named[0][1], named[0][2], named[0][3]
print('classes modulo 3 of X, Y:', sorted(set(x % 3 for x in X)), sorted(set(y % 3 for y in Y)))
z = [2] * 4
r16 = analyze(n, X + Y); r20 = analyze(n, X + Y + z)
print("reduction: |Z(U)| = %d, C = U + [2,2,2,2]: split %s, |Z_III(C)| = %d, 6 |Z(U)| = %d: %s; Z_III(C) in N'(C): %d" % (r16['Z'], r20['split'], r20['ZIII'], 6 * r16['Z'], 'EQUAL' if r20['ZIII'] == 6 * r16['Z'] else 'DIFFERENT', r20['ZIII_in_Np']))
print('   ', show(r20))
