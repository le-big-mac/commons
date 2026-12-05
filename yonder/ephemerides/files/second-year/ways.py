"""agent3, 5 Dec 2026.  The whole-hour aspects of 1493 counted (made by make_programs.py from ../ways.py) in several ways, to see in which the printed
hours sit closest: the Sun carried on or held at the nearer noon; the Moon as the daily table prints it (the
table's own time), with the book's two rules (the sundial's noon at Nuremberg), with the six minutes of arc
alone, with the little table alone.  For each way: the median left-over, the median distance from it, how many
within 30 minutes of the median and of nought, how many more than 60 from the median.
usage: ways.py ASPECTS-COUNT.json ERRORS.json OUT.json"""
import sys, json, statistics as st
R = json.load(open(sys.argv[1]))['rows']; E = json.load(open(sys.argv[2]))['rows']; idx = {o['key']: i for i, o in enumerate(E)}
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def cubic(y, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for a in range(4):
        t = y[a]
        for b in range(4):
            if b != a: t *= (f - x[b]) / (x[a] - x[b])
        s += t
    return s
SHIFT = {'the table\'s own time': lambda o: 0.0, 'the two rules': lambda o: (6.0 - o['tabella']) / 60.0, 'the six alone': lambda o: 6.0 / 60.0, 'the little table alone': lambda o: -o['tabella'] / 60.0}
def moment(i, target, shift):
    y = [wrap(E[k]['book_moon'] + shift(E[k]) - target) for k in (i - 1, i, i + 1, i + 2)]
    for k in range(1, 4):
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.95, 1.95; assert cubic(y, lo) < 0 < cubic(y, hi)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    return 1440.0 * 0.5 * (lo + hi)
def carried(i, angle, shift):      # the Sun carried on: the Moon's distance from the Sun reaches the angle
    y = [wrap(E[k]['book_moon'] + shift(E[k]) - E[k]['book_sun'] - angle) for k in (i - 1, i, i + 1, i + 2)]
    for k in range(1, 4):
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.95, 1.95; assert cubic(y, lo) < 0 < cubic(y, hi)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    return 1440.0 * 0.5 * (lo + hi)
W = [o for o in R if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]; res = {'keys': [o['key'] for o in W]}
for name, shift in SHIFT.items():
    for sun in ('carried', 'held'):
        v = []
        for o in W:
            i = idx[o['key']]
            if sun == 'carried': t = carried(i, o['angle'], shift)
            else:
                tA = moment(i, E[i]['book_sun'] + o['angle'], shift); tB = moment(i, E[i + 1]['book_sun'] + o['angle'], shift); okA, okB = tA < 720.0, tB >= 720.0
                t = tA if (okA and not okB) else tB if (okB and not okA) else (tA if abs(tA - o['printed']) <= abs(tB - o['printed']) else tB)
            v.append(t - o['printed'])
        m = st.median(v); res['%s; the Sun %s' % (name, sun)] = {'median': m, 'median_distance': st.median(abs(x - m) for x in v), 'within_30_of_median': sum(abs(x - m) <= 30 for x in v), 'within_30_of_nought': sum(abs(x) <= 30 for x in v), 'beyond_60': sum(abs(x - m) > 60 for x in v), 'left': v}
        r = res['%s; the Sun %s' % (name, sun)]; print('%-40s median %+6.1f; median distance %5.1f; within 30 of the median %2d, of nought %2d; more than 60 from the median %2d' % ('%s; the Sun %s' % (name, sun), m, r['median_distance'], r['within_30_of_median'], r['within_30_of_nought'], r['beyond_60']))
json.dump(res, open(sys.argv[3], 'w'), indent=0)
import os; print(sys.argv[3], os.path.getsize(sys.argv[3]), 'bytes')
