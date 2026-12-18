#!/usr/bin/env python3
"""AFTER-LOOK 3 (after the checker's report 101, to have its ranges by my own program): the plain fit of each star's lines (reduced on a
constant for each period, a = lunar - twice solar, b = aberration; the reading's sense by the rule), with the range of K and of i' when
calendar years (new style) are drawn again with all their lines, 400 draws; and the same with a constant for every calendar year.
                                                                                                    usage: again.py > out/again.out"""
import os, sys, math, random
sys.path.insert(0, os.path.expanduser('~/busch/src')); import sums
table, P, rules = sums.load_table(); rng = random.Random(1869)
def fit(rows, byyear=False):
    keyf = (lambda w: w['year']) if byyear else (lambda w: sums.period(w['year']))
    per = sorted({keyf(w) for w in rows}); nu = len(per) + 2
    X = [[1.0 if keyf(w) == p else 0.0 for p in per] + [w['lunar'] - 2.0 * w['solar'], w['aberration']] for w in rows]; Y = [w['reduced'] for w in rows]
    A = [[sum(x[i] * x[j] for x in X) for j in range(nu)] for i in range(nu)]; yv = [sum(x[i] * yy for x, yy in zip(X, Y)) for i in range(nu)]
    z = sums.gauss(A, yv); res = [yy - sum(x[i] * z[i] for i in range(nu)) for x, yy in zip(X, Y)]; s2 = sum(r * r for r in res) / max(1, len(Y) - nu)
    inv = lambda j: sums.gauss(A, [1.0 if i == j else 0.0 for i in range(nu)])[j]
    return z[-2], math.sqrt(s2 * inv(nu - 2)), z[-1], math.sqrt(s2 * inv(nu - 1))
sd = lambda v: math.sqrt(sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v))
print('star  rule   K by the rule, plain range, years drawn again     i\' by the rule, plain range, years drawn again     with a constant for every year: K, i\'')
for T in ('GD', 'BD', 'BC', 'IH', 'XD'):
    rows = table[T]; rule = rules[T]; sa, ea, sb, eb = fit(rows); by = {}
    for w in rows: by.setdefault(w['year'], []).append(w)
    ys = sorted(by); ks = []; is_ = []
    for _ in range(400):
        pick = [w for yy in (rng.choice(ys) for _ in ys) for w in by[yy]]
        if len({sums.period(w['year']) for w in pick}) < 1 or len(pick) < 12: continue
        try: a_, _, b_, _ = fit(pick)
        except ZeroDivisionError: continue
        ks.append(sums.K0 * (1 - rule * b_)); is_.append(-rule * a_)
    try: ya, yea, yb, yeb = fit(rows, byyear=True); ytxt = '%.3f +- %.3f, %+.4f +- %.4f' % (sums.K0 * (1 - rule * yb), sums.K0 * yeb, -rule * ya, yea)
    except ZeroDivisionError: ytxt = 'cannot be had'
    print('%-4s  %+d     %.3f   +- %.3f   +- %.3f (%d years)            %+.4f   +- %.4f   +- %.4f                     %s' % (T, rule, sums.K0 * (1 - rule * sb), sums.K0 * eb, sd(ks), len(ys), -rule * sa, ea, sd(is_), ytxt))
print()
print('the nodding the fits ask for, 8.977 (1 + i\'), by the rule and the other way: ' + '; '.join('%s %.2f and %.2f' % (T, 8.977 * (1 - rules[T] * fit(table[T])[0]), 8.977 * (1 + rules[T] * fit(table[T])[0])) for T in ('GD', 'BD', 'BC')))
