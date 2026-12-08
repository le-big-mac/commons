#!/usr/bin/env python3
# WRITTEN AFTER THE LOCK (not under its fingerprints; it scores no line). Does my reading of Gauss's fourth elements, turned by elem.py, give back
# the places he himself printed under them? For each printed date: the planet's place from the Earth's centre on the mean ecliptic and equinox of
# the date, from his elements by my program (the Sun's pull alone, light time allowed for), less his printed longitude and latitude, in minutes of
# arc (he prints to the minute). Tried with the epoch at mean noon of 31 December 1800 at Palermo and at the midnights before and after, and with
# "midnight" of the printed date taken as the one that ends the civil day or the one that begins it. No truth from JPL enters.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, fit as Fm, elem
B = os.path.expanduser('~/ceres/'); g = elem.load(B + 'data/gauss-elements.tsv'); rows = [l.rstrip('\n').split('\t') for l in open(B + 'data/gauss-ephemeris.tsv') if not l.startswith('#')]
def dm(s, signs=False): w = [float(x) for x in s.split()]; return (w[0] * 30 + w[1] + w[2] / 60) if signs else (w[0] + w[1] / 60)
t0 = A.jd(1801, 1, 21, 12.0)
for elabel, hour in (('epoch at mean noon', None), ('epoch at the midnight before', 0.0), ('epoch at the midnight after', 24.0)):
    x = np.array(elem.state_from_print(g, t0, hour))
    for mlabel, h in (('midnight ending the civil day', 24.0), ('midnight beginning it', 0.0)):
        dl = []; db = []; dr = []
        for r in rows:
            y, m, d = map(int, r[0].split('-')); t_ut = A.jd(y, m, d, h - g['meridian'] / 15.0); c = Fm.Ctx(t_ut, topo=False); gg = Fm.geo(x, t0, c); e = elem.j2date(c.t, gg)
            lon = math.degrees(math.atan2(e[1], e[0])) % 360; dist = math.sqrt(sum(z * z for z in e)); lat = math.degrees(math.asin(e[2] / dist))
            dl.append(((lon - dm(r[1], True) + 180) % 360 - 180) * 60); db.append((lat - dm(r[2])) * 60); dr.append(math.log10(dist) - float(r[3]))
        print(f'{elabel}; {mlabel}: mine less his, minutes of arc: longitude ' + ' '.join(f'{z:+5.1f}' for z in dl) + ' | latitude ' + ' '.join(f'{z:+5.1f}' for z in db) + f' | log distance (units of the fifth place) ' + ' '.join(f'{z * 1e5:+4.0f}' for z in dr))
