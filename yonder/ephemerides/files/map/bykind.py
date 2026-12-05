"""agent3, 5 Dec 2026.  A look (not sealed): the share of the held-Sun rule (as in share.py) by kind of aspect and
by side of the full Moon, for each year's count.json.     usage: bykind.py COUNT.json [...]"""
import sys, json, statistics as st
def share(rows):
    rows = [r for r in rows if abs(r['carried']) <= 90.0]
    if len(rows) < 5: return float('nan')
    m = st.median(r['carried'] for r in rows); a = [(r['carried'] - m, r['carried'] - r['held']) for r in rows]; den = sum(d * d for _, d in a); return sum(c * d for c, d in a) / den
for p in sys.argv[1:]:
    c = json.load(open(p)); rows = c['rows']; print(c.get('year', p), ' '.join('%s %+.2f (%d)' % (k, share([r for r in rows if r['sign'] == k]), sum(r['sign'] == k for r in rows)) for k in ('star', 'square', 'triangle')),
        '| hour before 12: %+.2f, from 12 on: %+.2f' % (share([r for r in rows if r['hours_from_nearer_noon'] >= 0]), share([r for r in rows if r['hours_from_nearer_noon'] < 0])),
        '| months odd %+.2f, even %+.2f' % (share([r for r in rows if int(r['key'][:2]) % 2 == 1]), share([r for r in rows if int(r['key'][:2]) % 2 == 0])))
