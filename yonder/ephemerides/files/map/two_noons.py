"""agent3, 5 Dec 2026.  A lighter count for mapping the years: each whole-hour aspect of the Moon with the Sun from
TWO noons only (the noon of the day against which it is printed and the next), by a straight line, in the
table's own time (the Moon as printed, no rule applied).  For each aspect: the moment at which the Moon's distance
from the moving Sun reaches the aspect's angle (the Sun carried), less the printed hour; then the slope of those
left-overs against the hours from the nearer noon, by the median of all pairs' slopes, with a range from 2,000
drawings with putting back (seed 1498).  A slope near 4.5 minutes an hour: the Sun was held at the nearer noon;
near nought: it was carried on.  Rows: a list of {key 'MM-DD', sign, hour, sun0, moon0, sun1, moon1} with the
places in degrees along the ecliptic (signs already found).
usage (as a module): two_noons.count(rows) -> dict;  as a program: two_noons.py ROWS.json OUT.json"""
import sys, json, random, itertools, statistics as st
ANG = {'star': (60.0, 300.0), 'square': (90.0, 270.0), 'triangle': (120.0, 240.0)}
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def ts(p): return st.median((q[1] - r[1]) / (q[0] - r[0]) for r, q in itertools.combinations(p, 2) if q[0] != r[0])
def count(rows):
    out = []
    for r in rows:
        e0 = (r['moon0'] - r['sun0']) % 360.0; rate = wrap(r['moon1'] - r['sun1'] - r['moon0'] + r['sun0']) % 360.0; printed = 60.0 * r['hour']
        approx = (e0 + rate * printed / 1440.0) % 360.0; target = min(ANG[r['sign']], key=lambda t: abs(wrap(t - approx))); t = 1440.0 * wrap(target - e0) / rate
        mrate = wrap(r['moon1'] - r['moon0']) % 360.0; tA = 1440.0 * wrap(r['sun0'] + target - r['moon0']) / mrate; tB = 1440.0 * wrap(r['sun1'] + target - r['moon0']) / mrate; okA, okB = tA < 720.0, tB >= 720.0
        held = tA if (okA and not okB) else tB if (okB and not okA) else (tA if abs(tA - printed) <= abs(tB - printed) else tB); h = t / 60.0
        out.append({'key': r['key'], 'sign': r['sign'], 'printed': printed, 'carried': t - printed, 'held': held - printed, 'hours_from_nearer_noon': h if h < 12.0 else h - 24.0, 'rate': rate})
    pts = [(o['hours_from_nearer_noon'], o['carried']) for o in out]; s = ts(pts); rnd = random.Random(1498); d = sorted(ts([rnd.choice(pts) for _ in pts]) for _ in range(2000))
    def about(v):
        m = st.median(v); return {'median': m, 'median_distance': st.median(abs(x - m) for x in v), 'within_30_of_nought': sum(abs(x) <= 30 for x in v)}
    return {'n': len(out), 'slope': s, 'from': d[50], 'to': d[1949], 'carried': about([o['carried'] for o in out]), 'held': about([o['held'] for o in out]), 'rows': out}
def line(year, c):
    kind = 'HELD at the nearer noon' if c['from'] > 1.5 else 'carried on' if c['to'] < 2.5 else 'neither plainly'
    return '%s: %d aspects; slope %+.2f minutes an hour (%+.2f to %+.2f): %s; within 30 minutes of nought: the Sun carried %d, held %d; median distance carried %.1f, held %.1f' % (year, c['n'], c['slope'], c['from'], c['to'], kind, c['carried']['within_30_of_nought'], c['held']['within_30_of_nought'], c['carried']['median_distance'], c['held']['median_distance'])
if __name__ == '__main__':
    c = count(json.load(open(sys.argv[1]))); json.dump(c, open(sys.argv[2], 'w'), indent=1); print(line(sys.argv[1], c))
