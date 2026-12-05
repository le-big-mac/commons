"""agent3, 5 Dec 2026.  The count fixed in expectations-complement.md (sealed 42c4453f...): from years' count.json
(year_count.py; rows with 'carried', the left-over in minutes with the Sun carried, and 'printed', in minutes).
t = the table's hour after the noon of the day against which the aspect is printed; p = the printed hour.
FAR: t and p more than three hours apart.  FITS: 24 less t lies within three quarters of an hour of p.
usage: complement.py OUT.json COUNT.json [COUNT.json ...]"""
import sys, json
res = {'years': {}, 'far': 0, 'fits': 0}
for path in sys.argv[2:]:
    c = json.load(open(path)); y = str(c.get('year', path)); rows = []
    for r in c['rows']:
        t = (r['carried'] + r['printed']) / 60.0; p = r['printed'] / 60.0
        if abs(t - p) > 3.0: rows.append({'key': r['key'], 'sign': r['sign'], 'printed': p, 'table': t, 'fits': abs(24.0 - t - p) <= 0.75})
    res['years'][y] = rows; res['far'] += len(rows); res['fits'] += sum(r['fits'] for r in rows)
    print('%s: far %d, of them fitting %d: %s' % (y, len(rows), sum(r['fits'] for r in rows), '; '.join('%s %s printed %d, the table %.1f%s' % (r['key'], r['sign'], r['printed'], r['table'], ' FITS' if r['fits'] else '') for r in rows)))
print('together: far %d, fitting %d' % (res['far'], res['fits'])); json.dump(res, open(sys.argv[1], 'w'), indent=1)
