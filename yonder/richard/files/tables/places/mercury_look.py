"""agent3, 5 Dec 2026.  A look at the almanac's Mercury column (not sealed; a search for what made it).  For each of
its 72 cells: Street's mean anomaly of Mercury (from the aphelion), the printed degree less Street's geocentric
place, how much the geocentric place moves for one degree of Mercury's heliocentric longitude, and so the error of
heliocentric longitude that the printed degree would imply (the rounding alone is worth half a degree divided by
that factor).     usage: mercury_look.py"""
import os, json, math, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(H + 'places.py', encoding='utf-8').read(); cut = src.index("out = {'elements'"); ns = {'__file__': H + 'places.py'}; exec(compile(src[:cut], 'places.py', 'exec'), ns)
cells, SUN, MON, STREET, wrap, helio, geo, JD0 = ns['cells'], ns['SUN'], ns['MON'], ns['STREET'], ns['wrap'], ns['helio'], ns['geo'], ns['JD0']; r_ = math.radians
s = STREET['mercury']; rows = []
def place(M, sun, jd, dlon=0.0):
    lon, lat, r = helio(s['a'] / 1e5, s['ecc'] / s['a'], M, s['aph'], s['node'], s['inc']); lon = (lon + ns['PREC0'] + ns['PREC_DAY'] * (jd - ns['JD1590']) + dlon) % 360.0; return geo((lon, lat, r), sun), lon
print(' day      anomaly  elong.  printed-Street  factor  implied heliocentric error')
for m, day, b, p in cells:
    if b != 'mercury': continue
    sun = SUN['1753-%s-%02d 17:00' % (MON[m - 1], day)]; jd = sun['jd']; M = (s['m1741'] + s['m12'] + s['day'] * (jd - JD0)) % 360.0
    g0, hl = place(M, sun, jd); g1, _ = place(M, sun, jd, 1.0); f = wrap(g1 - g0); res = wrap(p - g0); el = wrap(g0 - sun['lon']); imp = res / f
    rows.append({'month': m, 'day': day, 'anomaly': M, 'elongation': el, 'printed_less_street': res, 'factor': f, 'implied': imp, 'helio': hl})
    print(' %2d %s  %7.1f  %+6.1f  %+6.2f          %+5.2f   %+6.1f %s' % (day, MON[m - 1], M, el, res, f, imp, '*' if abs(res) >= 1 else ''))
json.dump(rows, open(H + 'mercury-look.json', 'w'), indent=1)
# does the implied error go with the anomaly (an equation of centre of another size or an aphelion elsewhere) or stay one way (an epoch)?
import math
good = [r for r in rows if abs(r['factor']) > 0.3]; x = [math.sin(r_(r['anomaly'])) for r in good]; y = [math.cos(r_(r['anomaly'])) for r in good]; z = [r['implied'] for r in good]
n = len(good); mx, my, mz = statistics.mean(x), statistics.mean(y), statistics.mean(z)
print('cells with a factor over 0.3: %d; mean implied error %+.2f; its correlation with the sine of the anomaly %+.2f, with the cosine %+.2f' % (n, mz, statistics.correlation(x, z), statistics.correlation(y, z)))
