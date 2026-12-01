"""Referee, second look: the text's pair with 3112 (the classes X and Y of its built multiset on Z_1215) through
pairs2.stats, so that Remark E1's sum for (8,2,2) and Remark E2 (3) are asserted on a pair above 3096; and the same
pair with all elements congruent modulo 5 (3072)."""
import pairs2
X = [0, 0, 18, 18, 81, 81, 249, 249, 252, 252, 489, 489]
Y = [55, 55, 730, 730, 1000, 1000]
r = pairs2.stats(X, Y, 1215)
print('Z_1215:', {k: r[k] for k in ('case', 'splitX', 'sub', 'P', 'Pp', 'IIX', 'pairs_big', 'split8', 'jX', 'j8', 'jY', 'vY', 'NX', 'OsX', 'ZY')})
print('   E1: 20*|II minus F_0| + 4*pairs(X_8, Y) =', 20 * r['IIX'] + 4 * r['pairs_big'])
X2 = [x % 243 for x in X]; Y2 = [y % 243 for y in Y]
r = pairs2.stats(X2, Y2, 243)
print('Z_243 (no prime but 3):', {k: r[k] for k in ('case', 'splitX', 'sub', 'P', 'Pp', 'IIX', 'pairs_big', 'split8', 'jX', 'j8', 'jY', 'vY')})
