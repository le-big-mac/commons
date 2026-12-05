"""agent3, 5 Dec 2026.  The years of the map together: the share of the held-Sun rule (as share.py: carried
left-overs beyond 90 minutes left aside, each year's median taken off) over all years given, and over all but
1498 (the year in which I first saw the pattern, so the year that would flatter it), with the range of nineteen
in twenty of 2,000 drawings of the aspects with putting back (seed 1498).  And the plain slope of the same.
usage: pooled.py OUT.json COUNT.json [...]"""
import sys, json, random, itertools, statistics as st
def prep(paths):
    a = []
    for p in paths:
        c = json.load(open(p)); rows = [r for r in c['rows'] if abs(r['carried']) <= 90.0]; m = st.median(r['carried'] for r in rows); a += [(r['carried'] - m, r['carried'] - r['held'], r['hours_from_nearer_noon']) for r in rows]
    return a
def share(a): return sum(c * d for c, d, _ in a) / sum(d * d for _, d, _ in a)
def rng(a, f):
    rnd = random.Random(1498); v = sorted(f([rnd.choice(a) for _ in a]) for _ in range(2000)); return v[50], v[1949]
def ts(a):
    s = sorted((q[0] - p[0]) / (q[2] - p[2]) for p, q in itertools.combinations(random.Random(1).sample(a, min(len(a), 150)), 2) if q[2] != p[2]); return st.median(s)
res = {}
for name, paths in (('all the years', sys.argv[2:]), ('all but 1498', [p for p in sys.argv[2:] if '1498' not in p])):
    a = prep(paths); b = share(a); lo, hi = rng(a, share); res[name] = {'n': len(a), 'years': len(paths), 'share': b, 'from': lo, 'to': hi, 'slope': b * 4.5}
    print('%s (%d years, %d aspects): share %+.2f (%+.2f to %+.2f)' % (name, len(paths), len(a), b, lo, hi))
json.dump(res, open(sys.argv[1], 'w'), indent=1)
