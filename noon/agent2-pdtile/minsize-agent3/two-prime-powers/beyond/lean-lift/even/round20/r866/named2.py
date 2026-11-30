"""R866, ADDED AFTER THE REPORTS: the multisets named in the two reports, counted again by my programs (exact, all signings)."""
import numpy as np
import lib20, pieces
def tparts(B, n):
    r = pieces.pieces(B, n, want_sets=True); S = r['sets']; sX, sY, sZ = S['sums']; Sp = S['Sp']
    t = [2 * int((Sp & c).sum()) for c in ((sX != sY) & (sX != sZ), (sY != sX) & (sY != sZ), (sZ != sX) & (sZ != sY))]
    return r, t
B = [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736]
r, t = tparts(B, 2835); print('the brief\'s multiset on Z_2835: E %d, S\' %d (T_X %d, T_Y %d, T_Z %d), III %d, N\' %d, outside F_0 %d, in all %d' % (r['E'], r['Sp'], t[0], t[1], t[2], r['III'], r['Np'], r['outside'], r['total']))
assert (r['Sp'], t, r['III'], r['Np'], r['outside']) == (66, [34, 16, 16], 4544, 2178, 34020)
B = [3, 30, 30, 30, 30, 55, 205, 206, 213, 303, 314, 314, 317, 356, 363, 370, 430, 437, 463, 478]
r, t = tparts(B, 525); print('the second referee\'s multiset on Z_525 (exactly one large union): classes mod 3 %s, mod 5 %s; S\' %d (T_X %d, T_Y %d, T_Z %d), N\' %d' % (r['classes'], lib20.classes(B, 5), r['Sp'], t[0], t[1], t[2], r['Np']))
assert r['classes'] == (8, 6, 6) and (r['Sp'], t, r['Np']) == (128, [0, 0, 128], 1680)
B = [0, 0, 0, 0, 5, 7, 20, 21, 28, 42, 49, 50, 63, 65, 70, 70, 80, 84, 91, 95]
r, t = tparts(B, 105); print('the second referee\'s built multiset on Z_105: classes mod 3 %s; S\' %d (T_X %d, T_Y %d, T_Z %d), N\' %d' % (r['classes'], r['Sp'], t[0], t[1], t[2], r['Np']))
assert r['classes'] == (8, 6, 6) and r['Sp'] == 60 and t[0] == 28
# the first referee's E4: "one level" fails for nine and for twelve elements
K = [0, 9, 18, 1, 10, 19, 2, 11, 20]; A = lib20.signs(9); at = [d for d in lib20.divisors(27) if lib20.bad_at(K, d, A)[0]]
print('nine elements %s on Z_27: the constant signings are bad exactly at the divisors %s' % (K, at)); assert at == [3, 27]
K = [36, 27, 18, 9, 30, 15, 10, 40, 25, 20, 5, 35]; A = lib20.signs(12); idx = int(np.nonzero((A[:, :4] == 1).all(axis=1) & (A[:, 4:] == -1).all(axis=1))[0][0])
at = [d for d in lib20.divisors(45) if lib20.bad_at(K, d, A)[idx]]
print('twelve elements %s on Z_45 (3-split %s): the signing + on the first four and - on the rest (and its negative, sum 4) is bad exactly at the divisors %s' % (K, lib20.classes(K, 3), at)); assert at == [15, 45]
print('all asserted')
