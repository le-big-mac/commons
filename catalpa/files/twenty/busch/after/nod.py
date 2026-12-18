#!/usr/bin/env python3
"""AFTER-LOOK 2 (after the sealed run, knowing its result): the nodding as a second witness of the sign. The correction i' of the nutation's
constant is one number for the whole sky. Star by star, from a plain fit of his lines (reduced on a constant for each period, a = lunar -
twice solar, b = aberration), it is told with the reading's sense by the star's rule, and the other way round (which is what the book's sums
amount to for a reading that grows northward). Ranges: plain, from the fit.               usage: nod.py > out/nod.out"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/busch/src')); import sums
table, P, rules = sums.load_table()
def fit(rows):
    per = sorted({sums.period(w['year']) for w in rows}); nu = len(per) + 2
    X = [[1.0 if sums.period(w['year']) == p else 0.0 for p in per] + [w['lunar'] - 2.0 * w['solar'], w['aberration']] for w in rows]; Y = [w['reduced'] for w in rows]
    A = [[sum(x[i] * x[j] for x in X) for j in range(nu)] for i in range(nu)]; yv = [sum(x[i] * yy for x, yy in zip(X, Y)) for i in range(nu)]
    z = sums.gauss(A, yv); res = [yy - sum(x[i] * z[i] for i in range(nu)) for x, yy in zip(X, Y)]; s2 = sum(r * r for r in res) / (len(Y) - nu)
    inv = lambda j: sums.gauss(A, [1.0 if i == j else 0.0 for i in range(nu)])[j]
    return z[-2], math.sqrt(s2 * inv(nu - 2)), z[-1], math.sqrt(s2 * inv(nu - 1)), len(per)
print('star  rule  lines  periods   i\' by the rule        i\' the other way     k by the rule         K by the rule    K the other way')
for T in ('GD', 'BD', 'BC', 'IH', 'XD'):
    rows = table[T]; rule = rules[T]; sa, ea, sb, eb, npr = fit(rows)
    i1 = -rule * sa; k1 = -rule * sb
    print('%-4s  %+d    %3d      %d      %+.4f +- %.4f     %+.4f               %+.4f +- %.4f     %.3f           %.3f' % (T, rule, len(rows), npr, i1, ea, -i1, k1, eb, sums.K0 * (1 + k1), sums.K0 * (1 - k1)))
print()
print('Today\'s constant of nutation over his 8.977: i\' = 9.2025 / 8.97707 - 1 = %+.4f.   His own final i\' (p. 22): +0.028391.' % (9.2025 / 8.97707 - 1))
