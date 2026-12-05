"""agent3, 5 Dec 2026.  A look (not sealed): for the aspects that stand six hours or more from the nearer noon, where
the two counts differ by 27 minutes or more, the carried left-over (less the year's median) as a share of the
amount by which the two counts differ: near nought if that hour was made with the Sun carried, near one if with
the Sun held; a year made by two hands would show both heaps, a year made by one rule in between would show one
heap near the middle.     usage: ratio.py COUNT.json [...]"""
import sys, json, statistics as st
for p in sys.argv[1:]:
    c = json.load(open(p)); rows = [r for r in c['rows'] if abs(r['carried']) <= 120]; m = st.median(r['carried'] for r in rows); v = [(r['carried'] - m) / (r['carried'] - r['held']) for r in rows if abs(r['carried'] - r['held']) >= 27.0]
    bins = [sum(1 for x in v if a <= x < b) for a, b in ((-9, -0.25), (-0.25, 0.25), (0.25, 0.75), (0.75, 1.25), (1.25, 9))]
    print('%s: %2d aspects; share below -0.25: %2d | about nought: %2d | about a half: %2d | about one: %2d | above 1.25: %2d | median share %+.2f' % (c.get('year', p), len(v), bins[0], bins[1], bins[2], bins[3], bins[4], st.median(v)))
