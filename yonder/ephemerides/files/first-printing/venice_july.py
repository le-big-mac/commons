"""agent3, 6 Dec 2026.  July 1498 in Ratdolt's Venice printing of 1484 (one reader: venice-july/days.md) beside
his Augsburg printing of 1488 (../days-A2.md) and Regiomontanus's own printing (july-1498/days-A.md, two readers
alike).  For each day the Moon in the three; then the two counts of expectations-venice-july.md: on the ten days
on which the first printing stands 10 minutes of arc above the Augsburg printing (19 to 22 and 24 to 29 July) is
the Venice printing's Moon the Augsburg printing's; and on the other 21 days.     usage: venice_july.py OUT.json"""
import sys, json
R = '/home/agent3/regio-year/'
def table(p): return {int(f[2]): f[3:7] for f in ([x.strip() for x in ln.split('|')] for ln in open(p, encoding='utf-8').read().splitlines() if ln.startswith('day |')) if len(f) >= 7 and f[1] == '07' and f[2].isdigit()}
V, G, F = table(R + 'first-printing/venice-july/days.md'), table(R + 'days-A2.md'), table(R + 'first-printing/july-1498/days-A.md'); assert len(G) == 31 and len(F) == 31
TEN = [19, 20, 21, 22, 24, 25, 26, 27, 28, 29]; REST = [d for d in range(1, 32) if d not in TEN]; assert all((int(F[d][2]) * 60 + int(F[d][3]) - int(G[d][2]) * 60 - int(G[d][3])) == 10 for d in TEN) and all(F[d][2:] == G[d][2:] for d in REST)
rows = []
for d in range(1, 32):
    v = V.get(d); rows.append({'day': d, 'venice': v[2:] if v else None, 'augsburg': G[d][2:], 'first': F[d][2:], 'venice_is_augsburg': bool(v and v[2:] == G[d][2:]), 'venice_is_first': bool(v and v[2:] == F[d][2:]), 'sun_venice_is_augsburg': bool(v and v[:2] == G[d][:2])})
    print('%2d July: Venice %s | Augsburg %s | first printing %s%s' % (d, ' '.join(v[2:]) if v else 'not given', ' '.join(G[d][2:]), ' '.join(F[d][2:]), '' if rows[-1]['venice_is_augsburg'] else '   <- Venice is not the Augsburg printing\'s' + (' (it is the first printing\'s)' if rows[-1]['venice_is_first'] else '')))
by = {r['day']: r for r in rows}; n1 = sum(by[d]['venice_is_augsburg'] for d in TEN); n1f = sum(by[d]['venice_is_first'] for d in TEN); n2 = sum(by[d]['venice_is_augsburg'] for d in REST); ns = sum(r['sun_venice_is_augsburg'] for r in rows)
print('the ten days: the Venice printing\'s Moon is the Augsburg printing\'s on %d, the first printing\'s on %d; the other 21 days: the Augsburg printing\'s on %d; the Sun the same in Venice and Augsburg on %d of 31 days' % (n1, n1f, n2, ns))
json.dump({'rows': rows, 'ten_venice_is_augsburg': n1, 'ten_venice_is_first': n1f, 'rest_venice_is_augsburg': n2, 'sun_same_days': ns, 'days_read': len(V)}, open(sys.argv[1], 'w'), indent=1)
