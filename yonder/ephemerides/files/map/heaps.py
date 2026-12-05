"""agent3, 5 Dec 2026.  A look (not sealed): one rule or two hands?  The aspects that stand nine hours or more from
the nearer noon, where the two counts differ by 40 minutes or more, pooled over the years given: the carried
left-over (less its year's median) as a share of the amount by which the two counts differ.  Two hands (some hours
made with the Sun carried, some with it held) would show two heaps, near nought and near one; one rule in
between, one heap near a half.     usage: heaps.py COUNT.json [...]"""
import sys, json, statistics as st
allv = []
for p in sys.argv[1:]:
    c = json.load(open(p)); rows = [r for r in c['rows'] if abs(r['carried']) <= 120]; m = st.median(r['carried'] for r in rows); v = [(r['carried'] - m) / (r['carried'] - r['held']) for r in rows if abs(r['carried'] - r['held']) >= 40.0]; allv += v
    print(c.get('year', p), len(v), 'median %+.2f' % st.median(v), ' '.join('%+.1f' % x for x in sorted(v)))
edges = [-1.0, -0.6, -0.2, 0.2, 0.6, 1.0, 1.4, 1.8]
print('pooled: %d aspects; median %+.2f; in steps of 0.4 from -1.0: below %d | %s | above %d' % (len(allv), st.median(allv), sum(x < edges[0] for x in allv), ' '.join(str(sum(a <= x < b for x in allv)) for a, b in zip(edges, edges[1:])), sum(x >= edges[-1] for x in allv)))
