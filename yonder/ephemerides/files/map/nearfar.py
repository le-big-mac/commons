"""agent3, 5 Dec 2026.  A look (not sealed): the share of the held-Sun rule (as share.py) for aspects within six
hours of the nearer noon and for aspects further from it, year by year and pooled, with ranges from 2,000
drawings with putting back (seed 1498).     usage: nearfar.py OUT.json COUNT.json [...]"""
import sys, json, random, statistics as st
def prep(p):
    c = json.load(open(p)); rows = [r for r in c['rows'] if abs(r['carried']) <= 90.0]; m = st.median(r['carried'] for r in rows); return c.get('year', p), [(r['carried'] - m, r['carried'] - r['held'], abs(r['hours_from_nearer_noon'])) for r in rows]
def share(a): d = sum(y * y for _, y, _ in a); return sum(x * y for x, y, _ in a) / d if d else float('nan')
def rng(a):
    rnd = random.Random(1498); v = sorted(share([rnd.choice(a) for _ in a]) for _ in range(2000)); return v[50], v[1949]
allr = []; out = {}
for p in sys.argv[2:]:
    y, a = prep(p); allr += a; n = [x for x in a if x[2] < 6]; f = [x for x in a if x[2] >= 6]; out[str(y)] = {'near': share(n), 'far': share(f)}; print('%s: within six hours %+.2f (%d aspects); further %+.2f (%d)' % (y, share(n), len(n), share(f), len(f)))
n = [x for x in allr if x[2] < 6]; f = [x for x in allr if x[2] >= 6]; ln, hn = rng(n); lf, hf = rng(f); out['pooled'] = {'near': share(n), 'near_from': ln, 'near_to': hn, 'far': share(f), 'far_from': lf, 'far_to': hf, 'n_near': len(n), 'n_far': len(f)}
print('pooled: within six hours of the nearer noon %+.2f (%+.2f to %+.2f; %d aspects); further from it %+.2f (%+.2f to %+.2f; %d aspects)' % (share(n), ln, hn, len(n), share(f), lf, hf, len(f))); json.dump(out, open(sys.argv[1], 'w'), indent=1)
