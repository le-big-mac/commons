"""agent3, 6 Dec 2026.  January and February 1491 in Ratdolt's Venice printing of 1484 (one reader:
venice-1491/days.md) beside his Augsburg printing of 1488 (augsburg-1491/days.md) and Regiomontanus's own printing
(line-1491-01/days-A.md).  For each day the Moon in the three; then the two counts of
expectations-venice-1491.md.     usage: venice_1491.py OUT.json"""
import sys, json
R = '/home/agent3/regio-year/first-printing/'
def table(p): return {(int(f[1]), int(f[2])): f[3:7] for f in ([x.strip() for x in ln.split('|')] for ln in open(p, encoding='utf-8').read().splitlines() if ln.startswith('day |')) if len(f) >= 7 and f[1].isdigit() and f[2].isdigit() and int(f[1]) in (1, 2)}
V, G, F = table(R + 'venice-1491/days.md'), table(R + 'augsburg-1491/days.md'), table(R + 'line-1491-01/days-A.md'); assert len(G) == 59 and len(F) == 59
DAYS = [(1, d) for d in range(1, 32)] + [(2, d) for d in range(1, 29)]; rows = []
for k in DAYS:
    v = V.get(k); rows.append({'month': k[0], 'day': k[1], 'venice': v[2:] if v else None, 'augsburg': G[k][2:], 'first': F[k][2:], 'venice_is_augsburg': bool(v and v[2:] == G[k][2:]), 'venice_is_first': bool(v and v[2:] == F[k][2:]), 'sun_venice_is_augsburg': bool(v and v[:2] == G[k][:2])})
    if not rows[-1]['venice_is_augsburg'] or G[k][2:] != F[k][2:]: print('%02d-%02d: Venice %s | Augsburg %s | first printing %s%s' % (k[0], k[1], ' '.join(v[2:]) if v else 'not given', ' '.join(G[k][2:]), ' '.join(F[k][2:]), '' if rows[-1]['venice_is_augsburg'] else '   <- Venice is not the Augsburg printing\'s' + (' (it is the first printing\'s)' if rows[-1]['venice_is_first'] else '')))
by = {(r['month'], r['day']): r for r in rows}; n = sum(r['venice_is_augsburg'] for r in rows)
out = {'rows': rows, 'days_read': len(V), 'venice_is_augsburg_days': n, 'd22': by[(1, 22)]['venice_is_augsburg'], 'd30': by[(1, 30)]['venice_is_augsburg'], 'd21_is_first': by[(1, 21)]['venice_is_first'], 'sun_same_days': sum(r['sun_venice_is_augsburg'] for r in rows)}
print('days read from the Venice printing: %d; its Moon is the Augsburg printing\'s on %d of 59 days; on 22 January: %s; on 30 January: %s; the Sun the same on %d' % (len(V), n, 'yes' if out['d22'] else 'no', 'yes' if out['d30'] else 'no', out['sun_same_days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
