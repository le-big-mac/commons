"""agent3, 5 Dec 2026.  Where in the run of years does the habit change?  For each whole-hour aspect the two counts
differ by a known amount: left-over with the Sun carried, less left-over with the Sun held at the nearer noon
(about four and a half minutes for every hour from that noon).  Were the printed hour made with the Sun held, the
carried left-over would be that amount plus the hour's roughness; were it made with the Sun carried, it would be
the roughness alone.  So over any run of aspects the SHARE b = sum(carried * amount) / sum(amount * amount) is
near one where the Sun was held and near nought where it was carried (carried left-overs beyond 90 minutes are
left aside, as slips of another kind; a level, the run's median, is taken off first).  Printed for each year, for
each quarter of each year, and the range of nineteen in twenty of 2,000 drawings with putting back (seed 1498).
usage: share.py OUT.json COUNT.json [COUNT.json ...]"""
import sys, json, random, statistics as st
def share(rows):
    rows = [r for r in rows if abs(r['carried']) <= 90.0]
    if len(rows) < 6: return None
    m = st.median(r['carried'] for r in rows); a = [(r['carried'] - m, r['carried'] - r['held']) for r in rows]; den = sum(d * d for _, d in a); return sum(c * d for c, d in a) / den if den else None
def rng(rows):
    rnd = random.Random(1498); v = sorted(x for x in (share([rnd.choice(rows) for _ in rows]) for _ in range(2000)) if x is not None); return v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]
out = {}
for path in sys.argv[2:]:
    c = json.load(open(path)); y = str(c.get('year', path)); rows = c['rows']; b = share(rows); lo, hi = rng(rows); q = [share([r for r in rows if a <= int(r['key'][:2]) <= a + 2]) for a in (1, 4, 7, 10)]
    out[y] = {'share': b, 'from': lo, 'to': hi, 'quarters': q, 'n': len(rows)}
    print('%s: share %+.2f (%+.2f to %+.2f) of %d aspects; by quarter: %s' % (y, b, lo, hi, len(rows), ', '.join('%+.2f' % x if x is not None else 'too few' for x in q)))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
