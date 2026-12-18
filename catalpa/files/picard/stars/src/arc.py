#!/usr/bin/env python3
"""A LOOK, NOT A FORECAST (16 December 2026): Picard's three zenith distances of delta Cassiopeiae (his print, pp.
21-22: held-to-scan.md) beside (a) today's latitudes of his three observing places and (b) the star's apparent
declination on each day of September and October 1670. What I had reckoned in my head before this program was
written is in SCOUT.md; nothing here was forecast.
Fixed before the first run:
- the star: delta Cas in the Bright Star Catalogue, by ~/maskelyne/src/stars.py (proper motion from 2000, IAU 1976
  precession, the largest terms of nutation, annual aberration); the hour of the day does not matter at this grain:
  22 h UT;
- the places: Amiens' spire and Sourdon's steeple from the French survey (data/today.tsv); Malvoisine's pavilion
  from his own network (all his angles) laid on the four southern marks that stand (Brie, Montlhery, Notre-Dame,
  the Observatoire) by a fit of shift, turn and size; his offsets (18 toises south, 65 north, 75 south) at 1.9471 m
  to his toise; these are geodetic latitudes, the stars give astronomical ones (the two may differ by a second or
  two between such places);
- refraction, which he left out: 58.2'' x tan(zenith distance), added to his observed distances;
- "left over" = his observed distance + refraction - (the star's apparent declination that day - the latitude):
  with a sound and steady instrument it is ONE figure (the sector's constant error) at all three places."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
P0 = os.path.expanduser('~/picard/')
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import selfcheck as SC, net, picard, geo, stars
AS = math.pi / 648000.0
# ---- the places
T = picard.read_today(P0 + 'data/today.tsv'); XY = picard.plane(T)
blocks, _ = SC.read(P0 + 'data/p1671'); obs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); base = net.printed_base(blocks)
P = net.solve(obs, net.start_from(R0), base)[0]
ks = ['C', 'D', 'S', 'Z']; sc, turn, lf, al, pc, mc = picard.helmert([(P[k], tuple(XY[k])) for k in ks])
print('his network (all his angles) laid on Brie, Montlhery, Notre-Dame and the Observatoire: %.5f m to his toise, leftovers %s m' % (sc, ', '.join('%.1f' % abs(x) for x in lf)))
def lat_of_northing(nm):
    lo, hi = 40.0, 60.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if geo.meridian(mid) < nm: lo = mid
        else: hi = mid
    return (lo + hi) / 2
zE = mc + al * (complex(*P['E']) - pc)
# the meridian arc of a point's latitude is its northing less a small term for its distance from the central meridian
def lat_plane(e, n):
    la = lat_of_northing(n)
    for _ in range(4):
        e2, n2 = geo.tm(la, picard.LON0 + math.degrees(e / (6378137.0 * math.cos(math.radians(la)))), picard.LON0); la += (n - n2) / 111220.0
    return la
latE = lat_plane(zE.real, zE.imag)
chk = lat_plane(*XY['D']); print('check of the way back from the plane: Montlhery %.6f against the survey\'s %.6f' % (chk, T['D']['lat']))
TOISE = 1.9471; SEC = 111220.0 / 3600.0       # metres to a second of latitude here
PLACES = [('Malvoisine', latE - 18 * TOISE / SEC / 3600, 9 + 59 / 60 + 5 / 3600, 'September 1670', (9, 1, 9, 30)),
          ('Sourdon', T['N']['lat'] + 65 * TOISE / SEC / 3600, 8 + 47 / 60 + 8 / 3600, 'September and October', (9, 1, 10, 31)),
          ('Amiens', T['V']['lat'] - 75 * TOISE / SEC / 3600, 8 + 36 / 60 + 10 / 3600, 'October', (10, 1, 10, 31))]
def dms(x): d = int(x); m = int((x - d) * 60); return '%d d %02d\' %05.2f\'\'' % (d, m, ((x - d) * 60 - m) * 60)
print('\n1. THE PLACES (geodetic latitudes of today, with his offsets)')
print('   the pavilion of Malvoisine by his network: %s' % dms(latE))
for nm, la, z, when, _ in PLACES: print('   %-11s where he observed: %s; his zenith distance %s (%s)' % (nm, dms(la), dms(z), when))
print('\n2. HIS DIFFERENCES OF LATITUDE AGAINST TODAY\'S (seconds)')
ARC = {}
for (a, b) in ((0, 1), (0, 2), (1, 2)):
    his = (PLACES[a][2] - PLACES[b][2]) * 3600; tod = (PLACES[b][1] - PLACES[a][1]) * 3600
    R = lambda z: 58.2 * math.tan(math.radians(z)); refr = R(PLACES[a][2]) - R(PLACES[b][2]); ARC[(a, b)] = (his, tod, refr)
    print('   %-10s to %-7s his %8.1f; today %8.1f; his less today %+5.1f; refraction, which he left out, would add %+.1f to his: then %+5.1f' % (PLACES[a][0], PLACES[b][0], his, tod, his - tod, refr, his + refr - tod))
# ---- the star
S = stars.load_bsc(); st = stars.find(S, 'delta', 'Cas'); assert len(st) == 1, len(st); st = st[0]
print('\n3. THE STAR: HR %d, J2000 %.5f deg, %+.5f deg; proper motion in declination %+.3f seconds a year' % (st['hr'], st['ra'], st['de'], st['pmde']))
def dec(m, d):
    jd = stars.jd_of(1670, m, d) + 22 / 24.0; p = stars.apparent(st, jd, parts=True)
    return p['mean_dec'] / AS, p['nut'] / AS, p['aber'] / AS
print('   day          mean of date     nutation  aberration   apparent        since 1 September')
d0 = sum(dec(9, 1)); DAYS = [(9, d) for d in range(1, 31)] + [(10, d) for d in range(1, 32)]
for (m, d) in DAYS:
    if d in (1, 10, 20) or (m, d) in ((9, 30), (10, 31)):
        a, b, c = dec(m, d); print('   %2d %-9s %s   %+6.2f   %+6.2f    %s   %+6.2f' % (d, 'September' if m == 9 else 'October', dms(a / 3600), b, c, dms((a + b + c) / 3600), a + b + c - d0))
print('   his own figure for the yearly growth of the declination: about 20 seconds; the mean place here grows %.1f a year' % ((dec(10, 31)[0] - dec(9, 1)[0]) * 365.25 / 60))
print('\n4. WHAT IS LEFT OVER at each place, day by day (his distance + refraction - (apparent declination - latitude); seconds)')
LEFT = {}
for nm, la, z, when, (m1, d1, m2, d2) in PLACES:
    row = []
    for (m, d) in DAYS:
        if (m, d) < (m1, d1) or (m, d) > (m2, d2): continue
        r = z * 3600 + 58.2 * math.tan(math.radians(z)) - (sum(dec(m, d)) - la * 3600); LEFT[(nm, m, d)] = r
        if d in (1, 10, 20) or (m, d) in ((9, 30), (10, 31)): row.append('%d %s %+.1f' % (d, 'Sept' if m == 9 else 'Oct', r))
    print('   %-11s (%s): %s' % (nm, when, '; '.join(row)))
print('\n5. THE TWO ORDERS. With a steady instrument the three left-overs are one figure.')
print('   (a) the months as printed: Malvoisine on a day of September, Amiens on a day of October:')
dm = [LEFT[('Malvoisine', 9, d)] for d in range(1, 31)]; da = [LEFT[('Amiens', 10, d)] for d in range(1, 32)]
diffs = [a - m for m in dm for a in da]
print('       Amiens\' left-over less Malvoisine\'s lies between %+.1f and %+.1f seconds over every pair of days (15 September and 15 October: %+.1f)' % (min(diffs), max(diffs), LEFT[('Amiens', 10, 15)] - LEFT[('Malvoisine', 9, 15)]))
ds = [LEFT[('Sourdon', m, d)] for (m, d) in DAYS]
print('       Sourdon\'s less Malvoisine\'s: between %+.1f and %+.1f (15 September and 1 October: %+.1f)' % (min(s - m for s in ds for m in dm), max(s - m for s in ds for m in dm), LEFT[('Sourdon', 10, 1)] - LEFT[('Malvoisine', 9, 15)]))
print('   (b) what the three distances ask of the star, whatever the dates: its apparent declination when he was at Malvoisine stood')
for (a, b), (his, tod, refr) in ARC.items():
    if a == 0: print('       %+.1f seconds above what it was when he was at %s; at the star\'s rate that autumn (%.2f seconds a day) that is %.0f days LATER' % (his + refr - tod, PLACES[b][0], (sum(dec(10, 15)) - sum(dec(9, 15))) / 30.0, (his + refr - tod) / ((sum(dec(10, 15)) - sum(dec(9, 15))) / 30.0)))
print('   his own remark: the elapsed time asks for 1 second to be taken off the first difference and 1 and a half off the second:')
print('       at his 20 seconds a year that is %.0f and %.0f days, and "taken off" is the sign of a Malvoisine observed AFTER the others' % (1 / 20 * 365.25, 1.5 / 20 * 365.25))
