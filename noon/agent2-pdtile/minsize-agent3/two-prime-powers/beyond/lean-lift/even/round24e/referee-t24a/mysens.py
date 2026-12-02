# Referee: what the table needs (Remark B, Corollary B24, the weaker numbers), from mytable.py
import copy
from math import comb
from fractions import Fraction as Fr
import mytable as mt

TARGET = mt.TARGET; F0 = mt.F0
S = mt.splits()
g0 = mt.base(); rows0 = mt.table(g0)
closed0 = [s for s in S if rows0[s]['row'] <= TARGET]
open0 = [s for s in S if rows0[s]['row'] > TARGET]
print('closed:', len(closed0), 'open:', len(open0), [mt.nm(s) for s in open0])

def changed(g):
    r = mt.table(g)
    ch_final = [mt.nm(s) for s in S if r[s]['row'] != rows0[s]['row']]
    ch_first = [mt.nm(s) for s in S if r[s]['row1'] != rows0[s]['row1'] and r[s]['row'] == rows0[s]['row']]
    opened = [mt.nm(s) for s in closed0 if r[s]['row'] > TARGET]
    return ch_final, ch_first, opened

print('(1) b(r) raised alone by 2: rows whose number changes; [rows where only the superseded first number changes]; closed rows that open')
for r in range(18, 24):
    g = copy.deepcopy(g0); g['b'][r] += 2
    if r == 21: g['os'][21] = g['b'][21]
    print('   b(%d):' % r, changed(g))

def limit(setter, start, step=1, cap=4000000):
    """largest value >= start (searched up to start + cap) at which no closed row opens; rows are monotone"""
    def opens(v):
        g = copy.deepcopy(g0); setter(g, v)
        r = mt.table(g)
        return [mt.nm(s) for s in closed0 if r[s]['row'] > TARGET]
    if opens(start): return None, opens(start)
    lo, hi = start, start + cap
    if not opens(hi): return 'no closed row opens up to +%d' % cap, []
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if opens(mid): hi = mid
        else: lo = mid
    return lo, opens(hi)

print('(2) each number raised alone (the quoted lemma numbers S19 = 57346 and O1 = 215998 HELD): largest value with all 50 closed rows closed; rows that open above it')
for r in range(2, 24):
    def st(g, v, r=r):
        g['b'][r] = v
        if r == 21: g['os'][21] = v
    print('   b(%d) = %d:' % (r, g0['b'][r]), limit(st, g0['b'][r]))
for r in range(10, 25, 2):
    def st(g, v, r=r): g['NP'][r] = v
    print('   NP(%d) = %d:' % (r, g0['NP'][r]), limit(st, g0['NP'][r]))
for r in range(5, 24, 2):
    def st(g, v, r=r): g['NUodd'][r] = v
    print('   NU(%d) = %d:' % (r, g0['NUodd'][r]), limit(st, g0['NUodd'][r]))
for r in range(5, 21, 2):
    def st(g, v, r=r): g['os'][r] = v
    print('   os(%d) = %d:' % (r, g0['os'][r]), limit(st, g0['os'][r]))
def st(g, v): g['S19'] = v
print('   S19 = 57346:', limit(st, 57346))
def st(g, v): g['O1'] = v
print('   O1 = 215998:', limit(st, 215998))

print('(3) the weaker numbers')
def scen(name, f):
    g = copy.deepcopy(g0); f(g)
    r = mt.table(g)
    ch = [(mt.nm(s), mt.fmt(rows0[s]['row']), mt.fmt(r[s]['row'])) for s in S if r[s]['row'] != rows0[s]['row']]
    op = [mt.nm(s) for s in closed0 if r[s]['row'] > TARGET]
    print('   %s: rows that change: %d %s; closed rows that open: %s' % (name, len(ch), ch, op))
def f(g): g['NUodd'][15] = 1204
scen('NU(15) = 1204 for 1202', f)
def f(g): g['os'][17] = g['b'][17]
scen('os(17) trivial (17394)', f)
def f(g): g['os'][19] = g['b'][19]
scen('os(19) trivial (65526)', f)
def f(g): g['os'][17] = g['b'][17]; g['os'][19] = g['b'][19]
scen('os(17) and os(19) trivial', f)
def f(g): g['O1'] = 245886
scen('O1 = 245886 (T21) for 215998', f)
def f(g): g['O1'] = 210194
scen('O1 = 210194 (O21, Theorem O\')', f)
def f(g): g['b'][18] = comb(18, 9) + 9278
scen('O(18) = 9278 (T18 alone, as T22\'s Remark B quotes it)', f)
def f(g): g['b'][20] = comb(20, 10) + 35538
scen('O(20) = 35538 (T20\'s Corollary B20, as T22\'s Remark B quotes it)', f)
def f(g): g['b'][22] = 851172
scen('b(22) = 851172 (T22\'s Corollary B22 alone)', f)
def f(g):
    g['b'][20] = comb(20, 10) + 35538; g['b'][22] = 851172
scen('both of the last two', f)
def f(g):
    for r in (5, 9, 11, 13, 15): g['os'][r] = g['b'][r]
scen('os(5), os(9), os(11), os(13), os(15) trivial', f)
def f(g): g['os'][7] = g['b'][7]
scen('os(7) trivial', f)

print('(4) rows of three even classes: (R4) first form, second form, (R4\'):')
for s in S:
    if len(s) == 3 and all(q % 2 == 0 for q in s):
        c1, c2, c3 = rows0[s]['II_parts']
        print('   ', mt.nm(s), mt.fmt(c1), mt.fmt(c2), mt.fmt(c3), 'closed' if rows0[s]['row'] <= TARGET else 'open', '(R4\') smaller' if c3 < min(c1, c2) else '')

print('(5) Corollary B24')
mx = max(S, key=lambda s: rows0[s]['row'])
print('   largest row:', mt.nm(mx), mt.fmt(rows0[mx]['row']), '+ F0 =', mt.fmt(rows0[mx]['row'] + F0))
cl = sorted(closed0, key=lambda s: -rows0[s]['row'])
print('   largest closed rows:', [(mt.nm(s), mt.fmt(rows0[s]['row'])) for s in cl[:5]], '; + F0:', mt.fmt(rows0[cl[0]]['row'] + F0))
odd = sorted([s for s in S if any(q % 2 for q in s)], key=lambda s: -rows0[s]['row'])
print('   first splits with a class of odd size: %d, all closed: %s; largest: %s; + F0: %s' % (len(odd), all(s in closed0 for s in odd),
      [(mt.nm(s), mt.fmt(rows0[s]['row'])) for s in odd[:5]], mt.fmt(rows0[odd[0]]['row'] + F0)))
def f(T, o, T2, o2): return Fr(T * T2) - Fr((T - o) * (T2 - o2), 2)
os177 = max(f(17394, 4584, 28, 8), f(15344, 15344, 28, 8)); os159 = max(f(4654, 1236, 96, 30), f(4384, 4384, 96, 30))
print('   OS\': (17,7):', mt.fmt(f(17394, 4584, 28, 8)), mt.fmt(f(15344, 15344, 28, 8)), 'row', mt.fmt(os177 + 30928), 'room', mt.fmt(TARGET - os177 - 30928),
      '; (15,9):', mt.fmt(f(4654, 1236, 96, 30)), mt.fmt(f(4384, 4384, 96, 30)), 'row', mt.fmt(os159 + 30928), 'room', mt.fmt(TARGET - os159 - 30928))
print('   the table\'s numbers as f at the corners: (17,7)', mt.fmt(f(17394, 15344, 28, 8)), '(15,9)', mt.fmt(f(4654, 4384, 96, 30)))
print('   OS\' with 1204 for 1202: (15,9) first case', mt.fmt(f(4654, 1238, 96, 30)))
alt = {s: rows0[s]['row'] for s in S}
alt[(17, 7)] = os177 + 30928; alt[(15, 9)] = os159 + 30928
odd2 = sorted([s for s in S if any(q % 2 for q in s)], key=lambda s: -alt[s])
print('   with OS\': largest rows with an odd class:', [(mt.nm(s), mt.fmt(alt[s])) for s in odd2[:4]], '+ F0:', mt.fmt(alt[odd2[0]] + F0))
alt[(18, 4, 2)] = 350064 + 13068 + 12 * 8468 + 30928
cl2 = sorted(closed0, key=lambda s: -alt[s])
print('   with OS\' and 12*8468 for (18,4,2): largest closed rows:', [(mt.nm(s), mt.fmt(alt[s])) for s in cl2[:4]], '+ F0:', mt.fmt(alt[cl2[0]] + F0))
print('   (18,4,2): 2*C(18,10)*C(4,3)*C(2,2) =', 2 * comb(18, 10) * 4, '; 2178*6 =', 2178 * 6, '; 8984*12 =', 8984 * 12, '; sum with 30928:', 2 * comb(18, 10) * 4 + 2178 * 6 + 8984 * 12 + 30928)
print('   (17,7) with os(17) trivial:', 17394 * 28 + 30928, '; (21,3) closed while O1 <=', (TARGET - 30928) // 2)
# b(19) traced through O21's table (its row (19,2): 62838 + 2 b(19); row (18,3): 62838 + 2 b(18))
print('(6) traced through O21\'s Lemma S21 (rows (19,2) = 62838 + 2 b(19), (18,3) = 62838 + 2 b(18) of its table, as printed there: 193890, 178046):')
print('   O1 moves when b(19) >', (215998 - 62838) // 2, '; the row (21,3) = 2(62838 + 2 b(19)) + 30928 <= 501954 while b(19) <=', ((TARGET - 30928) // 2 - 62838) // 2)
print('   O1 moves when b(18) >', (215998 - 62838) // 2, '; (18,4,2) opens long before (57611)')
