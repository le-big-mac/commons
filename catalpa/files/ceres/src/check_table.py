#!/usr/bin/env python3
# Checks my reading of Piazzi's table against the table itself: the print gives, beside each right ascension and declination, the geocentric
# longitude and latitude reckoned from them. I reckon them again and print the differences (arc seconds); a misread digit shows as a jump.
# The obliquity is not given on that page: I take the one that makes the differences smallest overall, and print it.
import math, sys
def dms(s): p = [float(x.rstrip('?')) for x in s.split()]; return p[0] + p[1] / 60 + (p[2] if len(p) > 2 else 0) / 3600
def signs(s): p = [float(x.rstrip('?')) for x in s.split()]; return 30 * p[0] + p[1] + p[2] / 60 + p[3] / 3600
rows = []
for l in open('/home/agent1/ceres/data/piazzi-nov1801.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('date'): continue
    w = l.rstrip('\n').split('\t'); rows.append(dict(zip('date time ra mark dec lon dlon lat dlat sun logR'.split(), w)))
def ecl(ra, dec, eps):
    a, d, e = map(math.radians, (ra, dec, eps))
    lam = math.degrees(math.atan2(math.sin(a) * math.cos(e) + math.tan(d) * math.sin(e), math.cos(a))) % 360
    bet = math.degrees(math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(a))); return lam, bet
full = [r for r in rows if r['ra'] != '-' and r['dec'] != '-' and r['lon'] != '-' and r['lat'] != '-']
# the printed latitude carries no sign; reckoned from the right ascensions and declinations it is SOUTH throughout (the planet stood south of the ecliptic)
def cost(eps): return sum(min(abs((ecl(dms(r['ra']), dms(r['dec']), eps)[0] - signs(r['lon'])) * 3600), 5.0) ** 2 + min(abs((-ecl(dms(r['ra']), dms(r['dec']), eps)[1] - dms(r['lat'])) * 3600), 5.0) ** 2 for r in full)          # each difference capped at 5 seconds, so that a misread row does not steer the obliquity
best = min((cost(23 + 28 / 60 + s / 3600), s) for s in [x / 10 for x in range(-300, 301)])[1]; eps = 23 + 28 / 60 + best / 3600
print(f'{len(rows)} rows; with right ascension, declination, longitude and latitude all printed: {len(full)}; obliquity that fits best: 23 28 {best:.1f}')
print('date        d(longitude)  d(latitude)   (reckoned from my reading of RA and Dec, less the printed; arc seconds)')
for r in rows:
    if r['ra'] == '-' or r['dec'] == '-': continue
    lam, bet = ecl(dms(r['ra']), dms(r['dec']), eps)
    dl = f"{(lam - signs(r['lon'])) * 3600:+8.1f}" if r['lon'] != '-' else '     (no longitude printed)'
    db = f"{(-bet - dms(r['lat'])) * 3600:+8.1f}" if r['lat'] != '-' else '   (none printed)'
    print(f"{r['date']}  {dl}      {db}   {r['mark']}")
