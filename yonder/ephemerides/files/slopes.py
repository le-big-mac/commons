"""agent3, 5 Dec 2026.  For a year's whole-hour aspects (ASPECTS-COUNT.json, WAYS.json): the left-overs counted in
the table's own time with the Sun carried, against the hours from the nearer noon; the slope by the median of all
pairs' slopes, with a range from 2,000 drawings of the rows with putting back (seed 1498); the medians by quarter
of the day; and the same slope with the rows more than 100 minutes out left aside.
usage: slopes.py ASPECTS-COUNT.json WAYS.json OUT.json"""
import sys, json, random, itertools, statistics as st
a = json.load(open(sys.argv[1]))['rows']; w = json.load(open(sys.argv[2])); W = [o for o in a if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]
C = w["the table's own time; the Sun carried"]['left']; assert len(C) == len(W)
pts = []
for o, c in zip(W, C):
    h = (c + o['printed']) / 60.0; pts.append((h if h < 12.0 else h - 24.0, c, h))
def ts(p):
    return st.median((q[1] - r[1]) / (q[0] - r[0]) for r, q in itertools.combinations(p, 2) if q[0] != r[0])
def rng(p):
    rnd = random.Random(1498); d = sorted(ts([rnd.choice(p) for _ in p]) for _ in range(2000)); return d[50], d[1949]
s = ts(pts); lo, hi = rng(pts); near = [p for p in pts if abs(p[1]) <= 100]; s2 = ts(near); lo2, hi2 = rng(near)
q = []
for a0, a1 in ((-1e9, 6), (6, 12), (12, 18), (18, 1e9)):
    v = [p[1] for p in pts if a0 <= p[2] < a1]; q.append((len(v), st.median(v)))
res = {'n': len(pts), 'slope': s, 'from': lo, 'to': hi, 'n_within_100': len(near), 'slope_within_100': s2, 'from_within_100': lo2, 'to_within_100': hi2, 'quarters': q}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
print('%d aspects: slope %+.2f minutes an hour (nineteen drawings in twenty between %+.2f and %+.2f); without the %d rows more than 100 minutes out: %+.2f (%+.2f to %+.2f)' % (len(pts), s, lo, hi, len(pts) - len(near), s2, lo2, hi2))
print('medians by quarter of the day (the hour by the daily places): ' + ', '.join('%+.1f (%d)' % (m, n) for n, m in q))
