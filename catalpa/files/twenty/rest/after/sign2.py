"""AFTER-LOOK (made knowing the run): the sign of his sums for the stars whose figure the sealed run could not have, or had from one period only.
The sealed rule compared his sums with mine only in periods whose counts agree with the table's periods. Here his counts are laid along each star's
lines in order of date (when his count in all is the number of lines), and his constant c_b from ALL his period lines is set over mine from the same
allotment, with n = r. Where his count in all is one short of the lines, each line is left out in turn and the one that brings (b) and (bb), which
hold no observation, nearest his is named.
usage: sign2.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, datetime
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); his = R.load_his(names)
order = [T for T in R.FIVE] + sorted(T for T in table if T not in R.FIVE)
FAKE = {1: 1728, 2: 1732, 3: 1737, 4: 1742}
def date_of(w): return datetime.date(w['year'], w['month'], 17 if w['day'] == 1718 else w['day'])
def laid(rows, hm):
    """rows in order of date with the year replaced by one of the period his counts give it"""
    rs = sorted(rows, key=date_of); out = []; i = 0
    for k in (1, 2, 3, 4):
        for _ in range(hm[k - 1]):
            w = dict(rs[i]); w['year'] = FAKE[k]; out.append(w); i += 1
    return out
def ratio(T, rows, hm):
    hw = {i: his[T][i] for i in (1, 2, 3, 4) if i in his[T]}; hw['Sums'] = {q: sum(hw[i][q] for i in hw) for q in S0.Q}
    mw = S0.my_sums(rows, P[T][3], -1.0, False, rules[T])
    cells = [(q, i, hw[i][q], mw[i][q]) for i in sorted(k for k in hw if k != 'Sums') for q in ('b', 'bb', 'n', 'bn', 'an')]
    return S0.p14(hw)[-1][0] / S0.p14(mw)[-1][0], cells
print('star, sense, his counts, lines; his constant c_b over mine with n = r (the sealed run\'s figure beside); for each of his periods (b), (bb), (n), (bn), (an): his / mine')
for T in order:
    nm = names.get(T, ('', T))[1]
    if T not in his: print('  %-4s %-14s not in his table of sums' % (T, nm)); continue
    hm = [int(his[T][i]['m']) if i in his[T] else 0 for i in (1, 2, 3, 4)]; rows = table[T]
    if sum(hm) == len(rows):
        rt, cells = ratio(T, laid(rows, hm), hm); note = ''
    elif sum(hm) == len(rows) - 1:
        best = None
        for j in range(len(rows)):
            sub = rows[:j] + rows[j + 1:]; rt, cells = ratio(T, laid(sub, hm), hm)
            miss = sum(abs(h - m) for q, i, h, m in cells if q in ('b', 'bb'))
            if best is None or miss < best[0]: best = (miss, j, rt, cells)
        miss, j, rt, cells = best; w = rows[j]; note = '   [his count is one short: left out %d-%02d-%s (page %d line %d, flag %s), which brings (b) and (bb) within %.2f in all; the next best %.2f]' % (
            w['year'], w['month'], w['day'], w['page'], w['line'], w.get('flag', ''), miss, sorted(sum(abs(h - m) for q, i, h, m in ratio(T, laid(rows[:jj] + rows[jj + 1:], hm), hm)[1] if q in ('b', 'bb')) for jj in range(len(rows)))[1])
    else:
        print('  %-4s %-14s his %s, lines %d: not tried' % (T, nm, hm, len(rows))); continue
    print('  %-4s %-14s sense %+d  his %s  lines %d: %+.3f%s' % (T, nm, rules[T], hm, len(rows), rt, note))
    for i in sorted({c[1] for c in cells}):
        print('          %-3s ' % {1: 'I', 2: 'II', 3: 'III', 4: 'IV'}[i] + '; '.join('(%s) %+.2f / %+.2f' % (q, h, m) for q, ii, h, m in cells if ii == i))
