"""agent3, 5 Dec 2026.  The hours that Regiomontanus's Ephemerides print for the Moon's aspects with the Sun through
1498 (aspects.json: stars, squares and triangles with a whole hour; new and full Moons with hours and minutes),
held against the book's own daily places (errors.json, made by count.py: the book's Sun and Moon at every noon,
with their signs).  For each aspect: the moment at which the book's daily places bring the Moon to the aspect's
angle from the Sun (60, 90 and 120 degrees for a star, a square and a triangle before full Moon; 240, 270 and 300
after it; nought and 180 for new and full), from four noons by the curve of the third degree, the Moon carried
to the sundial's noon at Nuremberg by the book's two rules; less the printed hour: the left-over, in minutes.
Then a line through the left-overs against the sundial's lead over the clock on the day: were the printed hours
counted in the daily places' own time (the noon of equal days) and not in the sundial's, the slope would be near
one; were they sundial hours, as the new and full Moons' are, near nought.
usage: aspects.py ASPECTS.json ERRORS.json OUT.json"""
import sys, json, math, statistics as st
E = json.load(open(sys.argv[2]))['rows']; A = json.load(open(sys.argv[1]))['rows']
def wrap(x): return (x + 180.0) % 360.0 - 180.0
idx = {(o['month'], o['day']): i for i, o in enumerate(E)}
def elong(i):      # the Moon's distance from the Sun by the book at noon of row i, the Moon by the two rules, degrees 0 to 360
    o = E[i]; return (o['book_moon'] + (6.0 - o['tabella']) / 60.0 - o['book_sun']) % 360.0
def cubic(y, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for a in range(4):
        t = y[a]
        for b in range(4):
            if b != a: t *= (f - x[b]) / (x[a] - x[b])
        s += t
    return s
ANGLES = {'star': (60.0, 300.0), 'square': (90.0, 270.0), 'triangle': (120.0, 240.0), 'new': (0.0,), 'full': (180.0,)}
out = []
for a in A:
    i = idx[(a['month'], a['day'])]; printed = 60 * a['hour'] + (a['minute'] or 0)
    if i < 1 or i + 2 >= len(E) or not all(E[k]['whole'] and not E[k]['flagged'] for k in (i - 1, i, i + 1, i + 2)): out.append({'key': E[i]['key'], 'sign': a['sign'], 'printed': printed, 'left': None, 'why': 'a noon of the four is missing or flagged'}); continue
    e1 = elong(i); approx = (e1 + (printed / 1440.0) * ((elong(i + 1) - e1) % 360.0)) % 360.0; target = min(ANGLES[a['sign']], key=lambda t: abs(wrap(t - approx)))
    y = [wrap(elong(k) - target) for k in (i - 1, i, i + 1, i + 2)]
    for k in range(1, 4):      # unwrap, so that the four run on
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.9, 1.9; assert cubic(y, lo) < 0 < cubic(y, hi), (E[i]['key'], a, y)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    t = 1440.0 * 0.5 * (lo + hi); out.append({'key': E[i]['key'], 'month': a['month'], 'day': a['day'], 'sign': a['sign'], 'angle': target, 'printed': printed, 'by_the_daily_places': t, 'left': t - printed, 'eot': E[i]['eot'], 'tabella': E[i]['tabella']})
def line(x, y):
    mx, my = st.mean(x), st.mean(y); sxx = sum((u - mx) ** 2 for u in x); b = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sxx; a0 = my - b * mx; res = [v - a0 - b * u for u, v in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (len(x) - 2)); return {'slope': b, 'slope_se': s / math.sqrt(sxx), 'at_nought': a0, 'left_over_spread': s, 'median_after': st.median(res), 'median_size_after': st.median(abs(r) for r in res), 'median_with_the_slope_alone_taken_out': st.median(v - b * u for u, v in zip(x, y))}
whole_hour = [o for o in out if o['left'] is not None and o['sign'] in ('star', 'square', 'triangle')]; syz = [o for o in out if o['left'] is not None and o['sign'] in ('new', 'full')]
res = {'rows': out, 'aspects_read': len(A), 'counted': len([o for o in out if o['left'] is not None]), 'left_out': [(o['key'], o['sign']) for o in out if o['left'] is None],
       'whole_hours': {'n': len(whole_hour), 'median': st.median(o['left'] for o in whole_hour), 'least': min(o['left'] for o in whole_hour), 'most': max(o['left'] for o in whole_hour), 'line': line([o['eot'] for o in whole_hour], [o['left'] for o in whole_hour])},
       'new_and_full': {'n': len(syz), 'median': st.median(o['left'] for o in syz), 'line': line([o['eot'] for o in syz], [o['left'] for o in syz])}}
for sign in ('star', 'square', 'triangle'):
    v = [o['left'] for o in whole_hour if o['sign'] == sign]; res['whole_hours'][sign] = {'n': len(v), 'median': st.median(v)}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
w = res['whole_hours']; l = w['line']; print('aspects read %d, counted %d (left out: %s)' % (res['aspects_read'], res['counted'], res['left_out'] or 'none'))
print('stars, squares and triangles: %d; left-overs from %+.0f to %+.0f minutes, median %+.1f (stars %+.1f, squares %+.1f, triangles %+.1f)' % (w['n'], w['least'], w['most'], w['median'], w['star']['median'], w['square']['median'], w['triangle']['median']))
print('a line against the sundial\'s lead over the clock: slope %+.2f (%.2f); at a lead of nought %+.1f; left over about the line %.1f; with the line taken out: median %+.1f, median size %.1f; with the slope alone taken out (the level kept): median %+.1f' % (l['slope'], l['slope_se'], l['at_nought'], l['left_over_spread'], l['median_after'], l['median_size_after'], l['median_with_the_slope_alone_taken_out']))
s = res['new_and_full']; print('new and full Moons, the same count: %d; median left-over %+.1f; slope %+.2f (%.2f)' % (s['n'], s['median'], s['line']['slope'], s['line']['slope_se']))
