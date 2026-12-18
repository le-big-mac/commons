#!/usr/bin/env python3
"""AFTER-LOOK 1 (made after the sealed run of 11:21 UTC, 16 Dec 2026, knowing its result): a census, cell by cell, of Busch's table of sums
against the sums of his own lines (Table V, n = r, a = lunar - twice solar; his ten corrections applied).
A CELL is one sum of one period of one star (9 sums x the star's periods). Classes, fixed before the count:
   equal      |his - mine| <= 0.10                       (what rounding to the hundredth of some dozens of products allows)
   near       within 1 part in 100, or 3 units under 300 (the sealed sheet's "comes out")
   other
and for the three sums that carry the observation's term, (n), (an), (bn): is his nearer to mine (n = r) or to minus mine (n = -r)?
A cell is counted there only if the two alternatives are at least 2 units apart.          usage: census.py > out/census.out"""
import os, sys, collections
sys.path.insert(0, os.path.expanduser('~/busch/src')); import sums
table, P, rules = sums.load_table(); his = sums.load_sums()
PN = sums.PN; tot = collections.Counter(); sign = collections.Counter(); oth = []
for T in ('GD', 'BD', 'BC', 'IH', 'XD'):
    rows = table[T]; rule = rules[T]
    for mend in (False,):
        mine = sums.my_sums(rows, P[T][3], -1.0, mend, rule); minem = sums.my_sums(rows, P[T][3], -1.0, True, rule)
    c = collections.Counter(); s = collections.Counter()
    for i in (1, 2, 3, 4):
        if i not in his[T]: continue
        assert his[T][i]['m'] == mine[i]['m']
        for q in sums.Q[:9]:
            h, m, mm = his[T][i][q], mine[i][q], minem[i][q]
            d = min(abs(h - m), abs(h - mm))
            k = 'equal' if d <= 0.10 else ('near' if (sums.comes_out(m, h) or sums.comes_out(mm, h)) else 'other')
            c[k] += 1; tot[k] += 1
            if k == 'other': oth.append('%s %-3s (%s) his %+.2f, from his lines %+.2f (mended %+.2f): his less mine %+.2f' % (T, PN[i], q, h, m, mm, h - m))
            if q in ('n', 'an', 'bn') and abs(2 * m) >= 2.0:
                w = 'n = r' if abs(h - m) < abs(h + m) else 'n = -r'; s[w] += 1; sign[(rule, w)] += 1
    print('%s (rule %+d, %d lines): cells %d: equal %d, near %d, other %d;   the observation\'s sums nearer to n = r in %d cells, to n = -r in %d' % (T, rule, len(rows), sum(c.values()), c['equal'], c['near'], c['other'], s['n = r'], s['n = -r']))
print('ALL FIVE STARS: cells %d: equal %d, near %d, other %d' % (sum(tot.values()), tot['equal'], tot['near'], tot['other']))
print('the observation\'s sums, stars whose reading grows with the polar distance (his equation asks n = r): nearer to n = r in %d cells, to n = -r in %d' % (sign[(1, 'n = r')], sign[(1, 'n = -r')]))
print('the observation\'s sums, stars whose reading grows northward (his equation asks n = -r):            nearer to n = r in %d cells, to n = -r in %d' % (sign[(-1, 'n = r')], sign[(-1, 'n = -r')]))
print(); print('THE CELLS THAT ARE NEITHER EQUAL NOR NEAR:')
for l in oth: print('  ' + l)
print(); print('THE CONSTANT, star by star: his printed sums solved alone (the book) / the same with the observation\'s term turned / a plain fit of his lines with the reading\'s sense by its rule')
for T in ('GD', 'BD', 'BC', 'IH', 'XD'):
    rows = table[T]; rule = rules[T]; h = {k: v for k, v in his[T].items()}
    kb = sums.solve_star(h, 1.0)[2]; kt = sums.solve_star(h, -1.0)[2]; kf = sums.fit_lines(rows, rule, -1.0)
    print('  %s (rule %+d): %.3f / %.3f / %.3f +- %.3f' % (T, rule, kb, kt, kf[2], kf[3]))
