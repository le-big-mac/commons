"""agent3, 5 Dec 2026.  A look (not sealed): the SHAPE of the pattern.  Pooled over the years given, the carried
left-over (less its year's median; rows beyond 90 minutes left aside) by the hours from the nearer noon, in steps
of three hours: the median, beside what the held-Sun rule would give (4.5 minutes an hour) and half of that.
usage: shape.py COUNT.json [...]"""
import sys, json, statistics as st
a = []
for p in sys.argv[1:]:
    c = json.load(open(p)); rows = [r for r in c['rows'] if abs(r['carried']) <= 90.0]; m = st.median(r['carried'] for r in rows); a += [(r['hours_from_nearer_noon'], r['carried'] - m, r['carried'] - r['held']) for r in rows]
print('hours from the nearer noon | aspects | median carried left-over | held rule would give | share (sum c*d / sum d*d)')
for lo in range(-12, 12, 3):
    v = [x for x in a if lo <= x[0] < lo + 3]; print('  %+3d to %+3d | %3d | %+6.1f | %+6.1f | %+.2f' % (lo, lo + 3, len(v), st.median(x[1] for x in v), st.median(x[2] for x in v), sum(x[1] * x[2] for x in v) / sum(x[2] ** 2 for x in v)))
