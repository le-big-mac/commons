"""agent3, 5 Dec 2026.  The whole-hour aspects' left-overs with the Sun held at the nearer noon (held.json) against
the sundial's lead over the clock on the day (aspects-count.json): were the hours counted in the daily places' own
time (the noon of equal days) the slope would be near one; were they sundial hours, as the new and full Moons'
are, near nought.  The slope by the median of all pairs' slopes, with a range from 2,000 drawings of the 73 rows
with putting back (seed 1498), and the level.     usage: lead.py HELD.json ASPECTS-COUNT.json OUT.json"""
import sys, json, random, itertools, statistics as st
H = json.load(open(sys.argv[1]))['rows']; A = {(o['key'], o['sign']): o for o in json.load(open(sys.argv[2]))['rows']}
pts = [(A[(r['key'], r['sign'])]['eot'], r['held']) for r in H]; assert len(pts) == 73
def ts(p):
    s = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in itertools.combinations(p, 2) if b[0] != a[0]]; m = st.median(s); return m, st.median(y - m * x for x, y in p)
slope, level = ts(pts); rnd = random.Random(1498); draws = sorted(ts([rnd.choice(pts) for _ in pts])[0] for _ in range(2000)); lv = sorted(st.median(y for _, y in [rnd.choice(pts) for _ in pts]) for _ in range(2000))
res = {'slope': slope, 'level_at_no_lead': level, 'slope_from': draws[50], 'slope_to': draws[1949], 'median': st.median(y for _, y in pts), 'median_from': lv[50], 'median_to': lv[1949]}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
print('the held left-overs against the sundial\'s lead: slope %+.2f (nineteen drawings in twenty between %+.2f and %+.2f); level at no lead %+.1f' % (slope, draws[50], draws[1949], level))
print('the median of the held left-overs: %+.1f (nineteen drawings in twenty between %+.1f and %+.1f)' % (res['median'], lv[50], lv[1949]))
