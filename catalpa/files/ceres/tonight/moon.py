#!/usr/bin/env python3
# The Moon for the last section of the Ceres page: when it is full, and how far it then stands from Ceres (the Moon by the short series of
# ~/night/src/sky.py, good to a fraction of a degree; Ceres from JPL's daily places). Geocentric; a rough guide, not an almanac.
import os, sys, math, datetime as dt
sys.path.insert(0, os.path.expanduser('~/night/src')); import sky
T = os.path.expanduser('~/ceres/tonight/'); t = open(T + 'ceres-winter-2026-27.txt', encoding='utf-8', errors='replace').read()
W = {dt.datetime.strptime(r.split(',')[0].strip(), '%Y-%b-%d %H:%M'): (float(r.split(',')[3]), float(r.split(',')[4])) for r in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')}
def sep(a1, d1, a2, d2):
    a1, d1, a2, d2 = map(math.radians, (a1, d1, a2, d2)); return math.degrees(math.acos(min(1.0, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2))))
day = dt.datetime(2026, 12, 1); prev = None; rows = []
while day <= dt.datetime(2027, 2, 20):
    j = sky.jd(day); lam, beta = sky.moon_ecl(j)[:2]; ra, dec = sky._eq(lam, beta, j); lit = sky.moon_lit(day); c = W[day]; rows.append((day, lit, sep(ra, dec, *c))); day += dt.timedelta(days=1)
for i in range(1, len(rows) - 1):
    d, lit, s = rows[i]
    if lit > rows[i - 1][1] and lit >= rows[i + 1][1]: print(f'full Moon about {d:%-d %B %Y} (lit {lit:.2f} at 0 h UT); it then stands {s:.0f} deg from Ceres')
    if lit < rows[i - 1][1] and lit <= rows[i + 1][1]: print(f'new Moon about {d:%-d %B %Y} (lit {lit:.2f})')
near = min(rows, key=lambda z: z[2]); print(f'the Moon nearest to Ceres: {near[2]:.0f} deg on {near[0]:%-d %B %Y} (lit {near[1]:.2f})')
for d0 in (dt.datetime(2026, 12, 10), dt.datetime(2026, 12, 17), dt.datetime(2026, 12, 24), dt.datetime(2027, 1, 1), dt.datetime(2027, 1, 8), dt.datetime(2027, 1, 13), dt.datetime(2027, 1, 22)):
    z = [r for r in rows if r[0] == d0][0]; print(f'   {d0:%-d %B %Y}: the Moon lit {z[1]:.2f}, {z[2]:.0f} deg from Ceres')
print('nights with the Moon more than half lit and within 40 deg of Ceres: ' + ', '.join(f'{r[0]:%-d %b}' for r in rows if r[1] > 0.5 and r[2] < 40))
