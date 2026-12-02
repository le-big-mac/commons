# Referee: the counts of Remark X24, of Corollary B24's lower end, and column checks, by mycount.py
import sys, time
from math import comb
from fractions import Fraction as Fr
import mycount as mc
import mytable as mt

G = mt.base(); TT = mt.T(G); ROWS = mt.table(G)
FAILS = []

def M(r): return comb(r, r // 2)

def check_columns(name, r):
    """ASSERT the columns of the table (my program's numbers, equal to the text's) and the single terms of (R4), (R4')"""
    s = r['split']
    if r['Tless_fail'] or r['R0_fail']:
        FAILS.append((name, 'T< or R0', r['Tless_fail'], r['R0_fail']))
    if sum(s) != 24: return
    row = ROWS[tuple(s)]
    II = row['II2'] if row['II2'] is not None else row['II']
    III = row['III2'] if row['III2'] is not None else row['III']
    if r['Nprime'] > row['N']: FAILS.append((name, 'N', r['Nprime']))
    if r['IIIout'] > III: FAILS.append((name, 'III', r['IIIout'], III))
    if len(s) <= 2:
        if r['II_notN']: FAILS.append((name, 'II not in N for two classes', r['II_notN']))
        if len(s) == 1 or s[1] == 1:
            if r['II'] or r['III']: FAILS.append((name, 'II, III not empty', r['II'], r['III']))
    else:
        if all(q % 2 == 0 for q in s):
            if r['E'] != row['E'] or r['E_notII'] or r['at3_ne_eq'] or r['IIeqF0']:
                FAILS.append((name, 'E', r['E'], row['E'], r['E_notII'], r['at3_ne_eq'], r['IIeqF0']))
            if r['Sprime'] > II: FAILS.append((name, 'S\'', r['Sprime'], II))
            p = list(s)
            def t(i):
                X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                return Fr(TT.NP(X + Y) * TT.NP(X + Z_), 2)
            def u(i):
                X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                return min(t(i), TT.NP(X + Y) * M(Z_), TT.NP(X + Z_) * M(Y))
            SX, SY, SZ, D = r['S_parts']
            for i, S_ in enumerate((SX, SY, SZ)):
                if S_ > u(i): FAILS.append((name, 'S_A > u_A', i, S_, u(i)))
                if S_ + D > t(i): FAILS.append((name, 'S_C + D > t_C', i, S_ + D, t(i)))
            if D > min(t(0), t(1), t(2)): FAILS.append((name, 'D > min t', D))
        else:
            if r['II'] > II: FAILS.append((name, 'II', r['II'], II))
            if s[2] == 1 and r['III']: FAILS.append((name, 'III not empty', r['III']))
    if r['out'] > row['row']: FAILS.append((name, 'row', r['out'], row['row']))

def run(name, B, n):
    t0 = time.time()
    r = mc.pieces(B, n)
    mc.show(name, B, n, r, time.time() - t0)
    check_columns(name, r)
    return r

def lift3(B0, m, res):
    """elements CRT(res_b mod 3, b mod m) on Z_3m, m prime to 3"""
    out = []
    for b, c in zip(B0, res):
        x = b % m
        while x % 3 != c: x += m
        out.append(x)
    return out

BEST = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579,
        237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
REC18 = [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604]

which = sys.argv[1:]
if 'x24' in which:
    B0 = [b % 1925 for b in BEST]
    r = run('best multiset reduced modulo 1925', B0, 1925)
    assert r['split'] == (24,) and r['out'] == 30928 == r['Nprime'], 'X24 (i) on Z_1925'
    for res, nm in (([0] * 23 + [1], '(23,1)'), ([1] + [0] * 23, '(23,1), another element apart'),
                    ([0] * 21 + [1, 1, 2], '(21,2,1)'), ([2, 1] + [0] * 20 + [1, 0], '(21,2,1), other elements apart'),
                    ([1, 1] + [0] * 21 + [2], '(21,2,1), the pair 45826? apart')):
        B = lift3(B0, 1925, res)
        r = run('lifted to Z_5775 with classes ' + nm, B, 5775)
        assert r['out'] == 30928 == r['Nprime'] and r['II'] == 0 and r['III'] == 0, 'X24 (i) lifted'
    print('X24 (i): asserted: 30928 outside F0, all in N\', II = III = 0, on Z_1925 and for five lifts to Z_5775')
    B = [9 * a for a in REC18] + [1, 1, 1, 1, 2, 2]
    r = run('nine times a multiset of eighteen with 57604 (T18: the second referee\'s) with 1,1,1,1,2,2', B, 25515)
    assert r['split'] == (18, 4, 2) and r['E'] == 350064 and r['IIIout'] == 107808, 'X24 (ii)'
    print('X24 (ii): asserted: E = 350064 and III outside F0 = 107808; sum of the four pieces with F0: %d against all bad %d (overlap %d)'
          % (r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'], r['bad'], r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'] - r['bad']))
    bad18, s18 = mc.count_all(REC18, 2835)
    print('the multiset of eighteen on Z_2835: bad %d; outside F0 %d' % (2 * int(bad18.sum()), 2 * int((bad18 & (s18 != 0)).sum())))
if 'best' in which:
    r = run('the best multiset', BEST, 467775)
    assert r['bad'] == 3206110 and r['out'] == 501954, 'the count from below'
    print('asserted: 3206110 bad, 501954 outside F0; pieces E %d, S\' %d, III outside F0 %d, N\' %d; their sum with F0: %d'
          % (r['E'], r['Sprime'], r['IIIout'], r['Nprime'], r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime']))
print('column failures:', FAILS)
