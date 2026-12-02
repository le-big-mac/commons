# Referee: further scenarios on the table (mytable.py)
import copy
from math import comb
from fractions import Fraction as Fr
import mytable as mt
TARGET = mt.TARGET
S = mt.splits(); g0 = mt.base(); rows0 = mt.table(g0)
closed0 = [s for s in S if rows0[s]['row'] <= TARGET]
def scen(name, f):
    g = copy.deepcopy(g0); f(g)
    r = mt.table(g)
    ch = [(mt.nm(s), mt.fmt(rows0[s]['row']), mt.fmt(r[s]['row'])) for s in S if r[s]['row'] != rows0[s]['row']]
    op = [mt.nm(s) for s in closed0 if r[s]['row'] > TARGET]
    print('%s: rows that change: %d %s; closed rows that open: %s' % (name, len(ch), ch, op))
def f(g): g['NUodd'][11] = 94
scen('NU(11) = 94 (T12 as returned) for 92 (its second referee\'s)', f)
def f(g): g['os'][17] = 15280
scen('os(17) = 15280 (T17\'s Remark S17\') for 15344', f)
def f(g): g['os'][15] = 4158
scen('os(15) = 4158 (T15\'s Remark S\') for 4384', f)
def f(g): g['os'][17] = 15280; g['os'][15] = 4158
scen('both', f)
def f4(T, o, T2, o2): return Fr(T * T2) - Fr((T - o) * (T2 - o2), 2)
print('OS\' with 15280: (17,7):', mt.fmt(max(f4(17394, 4584, 28, 8), f4(15280, 15280, 28, 8))), 'row', mt.fmt(max(f4(17394, 4584, 28, 8), f4(15280, 15280, 28, 8)) + 30928))
print('OS\' with 4158: (15,9):', mt.fmt(max(f4(4654, 1236, 96, 30), f4(4158, 4158, 96, 30))), 'row', mt.fmt(max(f4(4654, 1236, 96, 30), f4(4158, 4158, 96, 30)) + 30928))
k = [s for s in S if rows0[s]['rule'] == 'R6']
sm = [mt.nm(s) for s in k if rows0[s]['R6pp'] < rows0[s]['II']]
print('rows of one even and two odd classes (each >= 3):', len(k), '; (R6\'\') smaller than (R6) in', len(sm), sm)
print('of them open by (R6) alone:', [mt.nm(s) for s in k if rows0[s]['row1'] > TARGET])
# the upper end of Corollary B24: the terms of (R4') for (10,8,6)
r = rows0[(10, 8, 6)]
print('(10,8,6): E', r['E'], 'S\' forms', [mt.fmt(v) for v in r['II_parts']], 'III by (R2)', mt.fmt(r['III']), 'with Remark C', mt.fmt(r['III2']), 'row', mt.fmt(r['row']))
# rows whose number uses os(17) or os(19) (T22's Remark OS) at all
def f(g): g['os'][17] += 2
scen('os(17) + 2', f)
def f(g): g['os'][19] += 2
scen('os(19) + 2', f)
def f(g): g['NUodd'][15] += 2
scen('NU(15) + 2', f)
def f(g): g['NP'][20] += 2
scen('NP(20) + 2', f)
def f(g): g['NP'][22] += 2
scen('NP(22) + 2', f)
# (R3) by the case of the larger class for the other rows of two odd classes (referee's arithmetic)
a = f4(65526, 17212, 8, 2); b = f4(57346, 57346, 8, 2)
print('(19,5) by the case of the class of nineteen: (17,1,1): f(65526, 17212, 8, 2) =', mt.fmt(a), '; another 3-split: f(57346, 57346, 8, 2) =', mt.fmt(b), '; row', mt.fmt(max(a, b) + 30928), 'room', mt.fmt(TARGET - max(a, b) - 30928))
a = f4(248462, 65016, 2, 0); b = f4(215998, 215998, 2, 0)
print('(21,3) by the case of the class of twenty-one: f(248462, 65016, 2, 0) =', mt.fmt(a), '; f(215998, 215998, 2, 0) =', mt.fmt(b), '; row', mt.fmt(max(a, b) + 30928))
a = f4(1260, 1260, 344, 124)
print('(13,11) as in the table:', mt.fmt(f4(1260, 626, 344, 124)))
# (17,7): what it rests on
for nm_, fn in (('b(7) = 29', lambda g: g['b'].__setitem__(7, 29)), ('os(7) = 13', lambda g: g['os'].__setitem__(7, 13))):
    scen('(17,7) with ' + nm_, fn)
