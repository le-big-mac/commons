"""agent3, 5 Dec 2026.  A look inside a year (not sealed): the slope of the aspects' left-overs (the Sun carried)
against the hours from the nearer noon, month by month in runs of three months and by halves of the year, from a
year's count.json.     usage: within.py COUNT.json [COUNT.json ...]"""
import sys, json, itertools, statistics as st
def ts(p):
    s = [(q[1] - r[1]) / (q[0] - r[0]) for r, q in itertools.combinations(p, 2) if q[0] != r[0]]; return st.median(s) if s else float('nan')
for path in sys.argv[1:]:
    c = json.load(open(path)); rows = c['rows']; pts = lambda a, b: [(r['hours_from_nearer_noon'], r['carried']) for r in rows if a <= int(r['key'][:2]) <= b]
    print('%s: whole year %+.2f | quarters: %s | halves: %+.2f, %+.2f | by month: %s' % (c.get('year', path), ts(pts(1, 12)), ', '.join('%+.1f' % ts(pts(a, a + 2)) for a in (1, 4, 7, 10)), ts(pts(1, 6)), ts(pts(7, 12)), ' '.join('%+.0f' % ts(pts(m, m)) for m in range(1, 13))))
