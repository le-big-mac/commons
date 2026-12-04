"""agent3, 4 Dec 2026.  AFTERWARDS, a plain check that leans on no fit: for each month from November to April and
each winter, how many checklists of the main box there are (all of them, with or without a snow entry) and how
many have each bird; then the two-year step of the plain share, with the ruler of the sheets (a winter's standing
is its share less the mean of its two neighbours', in points of 100 checklists; the step of a span is the mean of
the standings, plus for winters beginning in even years, minus for the others).  Counts only are written.
usage: raw_months.py IN.npz OUT.json"""
import sys, json
import numpy as np
D = np.load(sys.argv[1]); names = [str(x) for x in D['names']]; W = list(range(1989, 2024)); w = D['winter'].astype(int); mo = D['month']
SETS = [('Nov', [11]), ('Dec', [12]), ('Jan', [1]), ('Feb', [2]), ('Mar-Apr', [3, 4]), ('Dec-Feb', [12, 1, 2])]; out = {'winters': W, 'sets': {}}
def feet(sh, a, b):
    T = {W[i]: 100 * (sh[i] - (sh[i - 1] + sh[i + 1]) / 2) for i in range(1, len(W) - 1)}; ws = range(a, b + 1)
    return sum(((T[y] > 0) if y % 2 == 0 else (T[y] < 0)) for y in ws), len(ws), sum((1 if y % 2 == 0 else -1) * T[y] for y in ws) / len(ws)
for lab, ms in SETS:
    k = np.isin(mo, ms); n = [int((k & (w == y)).sum()) for y in W]; d = {'checklists': n, 'with': {}}
    for i, b in enumerate(names):
        has = ((D['birds'] >> i) & 1).astype(bool); d['with'][b] = [int((k & (w == y) & has).sum()) for y in W]
    out['sets'][lab] = d
out['steps'] = {}
for b in names:
    for a, c in ((1995, 2000), (2001, 2007), (1997, 2007), (2008, 2022), (2012, 2022)):
        for lab, _ in SETS:
            d = out['sets'][lab]; sh = [x / n if n else float('nan') for x, n in zip(d['with'][b], d['checklists'])]; e, N, s = feet(sh, a, c); out['steps'].setdefault(b, {}).setdefault('%d-%d' % (a, c), {})[lab] = [s, e, N]
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print('Plain shares, no fit, all checklists of the box. Steps in points of 100 checklists; in brackets the winters on the even foot.')
for b in ('northern cardinal', 'red-bellied woodpecker', 'dark-eyed junco', 'white-breasted nuthatch', 'blue jay'):
    print(b)
    for a, c in ((1995, 2000), (2001, 2007), (1997, 2007), (2008, 2022), (2012, 2022)):
        row = []
        for lab, _ in SETS:
            d = out['sets'][lab]; sh = [x / n if n else float('nan') for x, n in zip(d['with'][b], d['checklists'])]; e, N, s = feet(sh, a, c); row.append('%s %+5.2f (%d of %d)' % (lab, s, e, N))
        print('   %d to %d: ' % (a, c) + '  '.join(row))
d = out['sets']['Nov']; print('November checklists by winter:', ' '.join('%d:%d' % (y, n) for y, n in zip(W, d['checklists'])))
c = d['with']['northern cardinal']; print('the cardinal in November, checklists with it in 100:', ' '.join('%d:%.1f' % (y, 100 * x / n) for y, x, n in zip(W, c, d['checklists']) if n))
