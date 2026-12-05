"""agent3, 5 Dec 2026.  A look after the sheets were scored (not sealed): each year's whole-hour aspects in the
table's own time, counted four ways: the Sun carried on; held at the nearer noon; held always at the noon before
(the noon of the day against which the aspect is printed); held always at the next noon.
usage: four_ways.py ASPECTS-COUNT.json ERRORS.json FAR.json"""
import sys, json, statistics as st
R = json.load(open(sys.argv[1]))['rows']; E = json.load(open(sys.argv[2]))['rows']; F = {(r['key'], r['sign']): r for r in json.load(open(sys.argv[3]))['rows']}; idx = {o['key']: i for i, o in enumerate(E)}
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def cubic(y, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for a in range(4):
        t = y[a]
        for b in range(4):
            if b != a: t *= (f - x[b]) / (x[a] - x[b])
        s += t
    return s
def solve(y):
    for k in range(1, 4):
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.95, 1.95; assert cubic(y, lo) < 0 < cubic(y, hi)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    return 1440.0 * 0.5 * (lo + hi)
W = [o for o in R if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]; ways = {'the Sun carried': [], 'held at the nearer noon': [], 'held always at the noon before': [], 'held always at the next noon': []}
for o in W:
    i = idx[o['key']]; p = o['printed']
    ways['the Sun carried'].append(solve([wrap(E[k]['book_moon'] - E[k]['book_sun'] - o['angle']) for k in (i - 1, i, i + 1, i + 2)]) - p)
    a = solve([wrap(E[k]['book_moon'] - E[i]['book_sun'] - o['angle']) for k in (i - 1, i, i + 1, i + 2)]) - p; b = solve([wrap(E[k]['book_moon'] - E[i + 1]['book_sun'] - o['angle']) for k in (i - 1, i, i + 1, i + 2)]) - p
    ways['held always at the noon before'].append(a); ways['held always at the next noon'].append(b); ways['held at the nearer noon'].append(F[(o['key'], o['sign'])]['left'])
for name, v in ways.items():
    m = st.median(v); print('%-32s median %+6.1f; median distance from it %5.1f; within 30 minutes of the median %2d of %d, of nought %2d' % (name, m, st.median(abs(x - m) for x in v), sum(abs(x - m) <= 30 for x in v), len(v), sum(abs(x) <= 30 for x in v)))
