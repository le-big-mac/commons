"""R1264: named pairs (X, Y) for Lemma A22, counted by t_pairs22.check (the set that the proof counts).
(1) a pair built to have the two further signings of II(X) outside F_0 (T12's 114 for 112) beside the largest rest:
X = (8,2,2) at level 1, X_8 = (4,2,2) at level 2, its four = (2,2) at level 4, Y = (2,2,2) at level 3; modulo 5 the four
pairs of X_8 lie in four classes and both other pairs in the fifth, Y in one class."""
import sys
import t_pairs22 as t
def crt(r, q, x, m): return t.crt(r, q, x, m)
stats = {}
q = 81
x3 = [0, 27, 3, 6, 1, 2]; x5 = [0, 1, 2, 3, 4, 4]
y3 = [0, 9, 18]
for name, x5_, y5 in (('X_8 u P and X_8 u P\' each five pairs in five classes modulo 5, Y in one class', x5, [0, 0, 0]),
                      ('the same residues modulo 3^4, all elements congruent modulo 5', [0] * 6, [0, 0, 0]),
                      ('the same, Y in three classes modulo 5', x5, [0, 1, 2])):
    X = [crt(r, q, a, 5) for r, a in zip(x3, x5_) for _ in (0, 1)]; Y = [crt(r, q, a, 5) for r, a in zip(y3, y5) for _ in (0, 1)]
    c, case = t.check(X, Y, q * 5, stats)
    bx = t.bad_all(X, q * 5); fx = t.facts(X, q * 5, bx)
    print('%s: Z_%d X = %s Y = %s: pairs %d, case %s; |II(X) minus F_0| = %d, |III(X) minus F_0| = %d, |N\'(X)| = %d' % (name, q * 5, X, Y, c, case, fx['IIout'], fx['IIIout'], fx['Np']))
# (2) case (C2a) with N'(X) = 8: X = (8,2,2) with the first live level of 5 ((4,2,2,2,2); 0), Y = (2,2,2) split at the level of X
x3 = [0, 27, 3, 6, 1, 2]; x5 = [0, 0, 1, 2, 3, 4]
for name, y3, y5 in (('C2a: Y splits at level 1 = j_X, N\'(X) not empty', [0, 1, 2], [0, 0, 0]), ('C2a: the same, Y in three classes modulo 5', [0, 1, 2], [0, 1, 2])):
    X = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)]; Y = [crt(r, q, a, 5) for r, a in zip(y3, y5) for _ in (0, 1)]
    c, case = t.check(X, Y, q * 5, stats)
    bx = t.bad_all(X, q * 5); fx = t.facts(X, q * 5, bx)
    print('%s: Z_%d X = %s Y = %s: pairs %d, case %s; |O*(X)| = %d, |N\'(X)| = %d' % (name, q * 5, X, Y, c, case, fx['Ostar'], fx['Np']))
for k in sorted(k for k in stats if k not in ('n', 'cases')):
    v = stats[k]; print('  case %s: largest %d (P+ %d), bound there %d' % (k, v[0], v[5], v[1]))
