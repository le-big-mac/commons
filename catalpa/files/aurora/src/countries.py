# Count by country the dark European meters scored on May's storm night (and the middling ones), from my own list.
# Country outlines: Natural Earth 1:50m admin 0 (public domain). A point outside every outline (a coast) goes to the
# nearest outline's vertex within half a degree. Prints counts only: no meter, no place; and of countries only the one
# with ten meters or more by name (a country with one meter in it is that meter's place).
import sys, json, collections
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net
G = json.load(open('/home/agent1/trace/data/ne_countries/ne_50m_admin_0_countries.geojson', encoding='utf-8'))
polys = []
for f in G['features']:
    g = f['geometry']; nm = f['properties']['ADMIN']
    for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
        polys.append((nm, [np.array(r) for r in poly]))
def inside(ring, x, y):
    X, Y = ring[:, 0], ring[:, 1]; X2, Y2 = np.roll(X, -1), np.roll(Y, -1); c = ((Y > y) != (Y2 > y)) & (x < (X2 - X) * (y - Y) / (Y2 - Y + 1e-30) + X); return c.sum() % 2 == 1
def country(lat, lon):
    for nm, rings in polys:
        r0 = rings[0]
        if lon < r0[:, 0].min() or lon > r0[:, 0].max() or lat < r0[:, 1].min() or lat > r0[:, 1].max(): continue
        if inside(r0, lon, lat) and not any(inside(h, lon, lat) for h in rings[1:]): return nm
    best = (9e9, None)
    for nm, rings in polys:
        d = np.min((rings[0][:, 0] - lon) ** 2 + (rings[0][:, 1] - lat) ** 2)
        if d < best[0]: best = (d, nm)
    return best[1] + ' (nearest)' if best[0] < 0.25 else 'no country'
months = ['2024-04', '2024-05', '2024-06']; U, B, N, M, OK, P = net.load(months); K = net.kp_by_night()
for night, nm in ((1591, 'the storm night (evening of 10 May 2024)'), (1592, 'the night after')):
    R = net.meter_nights(U, B, N, M, OK, K, [], nights={night}); eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25
    for label, sel in (('DARK', lambda lev: lev >= 20.5), ('MIDDLING', lambda lev: 19 <= lev < 20.5)):
        us = [(u, me) for u, x, me, nb, lev in R if eu(u) and sel(lev)]; c = collections.Counter(country(*P[u]) for u, me in us)
        big = [(k, v) for k, v in c.most_common() if v >= 10]; rest = sum(v for k, v in c.items() if v < 10); nrest = sum(1 for k, v in c.items() if v < 10)
        print(f'{nm}: {label}, {len(us)} meters, middle {np.median([me for u, me in us]):+.3f}; by country: ' + ', '.join(f'{k} {v}' for k, v in big) + f'; elsewhere {rest} (in {nrest} other countries)')
        if label == 'DARK':
            for k, v in big: print(f'      {k} alone: middle {np.median([me for u, me in us if country(*P[u]) == k]):+.3f} ({v})')
