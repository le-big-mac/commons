"""AFTER-LOOK (made knowing the run): where do Busch's counts by period put his cuts? For each of the stars in his table of sums whose count in all is
the number of its lines: the lines in order of date, his counts laid along them, and so the two dates between which each cut must fall.
(Two lines dated "17, 18" January 1728 in the print stand in my gathered table as day 1718: here they are taken as the 17th.)
usage: periods.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, datetime
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); his = R.load_his(names)
order = [T for T in R.FIVE] + sorted(T for T in table if T not in R.FIVE)
def date_of(w): return datetime.date(w['year'], w['month'], 17 if w['day'] == 1718 else w['day'])
lo = {1: [], 2: [], 3: []}; hi = {1: [], 2: [], 3: []}
print('star, his counts, lines; for each cut: the last line he counts before it and the first after it')
for T in order:
    nm = names.get(T, ('', T))[1]
    if T not in his: print('  %-4s %-14s not in his table of sums' % (T, nm)); continue
    hm = [int(his[T][i]['m']) if i in his[T] else 0 for i in (1, 2, 3, 4)]; ds = sorted(date_of(w) for w in table[T])
    if sum(hm) != len(ds): print('  %-4s %-14s his %s in all %d, lines %d: NOT LAID' % (T, nm, hm, sum(hm), len(ds))); continue
    s = '  %-4s %-14s his %s' % (T, nm, hm); cum = 0
    for k in (1, 2, 3):
        cum += hm[k - 1]
        a = ds[cum - 1] if cum >= 1 else None; b = ds[cum] if cum < len(ds) else None
        if hm[k - 1] == 0 and (k == 1 or sum(hm[:k - 1]) == cum) and False: pass
        s += ' | cut %d: %s .. %s' % (k, a.isoformat() if a else '-', b.isoformat() if b else '-')
        if a: lo[k].append((a, T))
        if b: hi[k].append((b, T))
    print(s)
print()
for k in (1, 2, 3):
    a = max(lo[k]); b = min(hi[k])
    print('cut %d: after %s (%s) and before %s (%s)%s' % (k, a[0].isoformat(), a[1], b[0].isoformat(), b[1], '' if a[0] < b[0] else '   NO ONE DATE SERVES ALL'))
    if a[0] >= b[0]:
        print('     stars that ask the cut after', b[0].isoformat(), ':', ', '.join('%s %s' % (T, d.isoformat()) for d, T in sorted(lo[k]) if d >= b[0]))
        print('     stars that ask it before', a[0].isoformat(), ':', ', '.join('%s %s' % (T, d.isoformat()) for d, T in sorted(hi[k]) if d <= a[0]))
