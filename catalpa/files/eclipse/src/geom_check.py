# The geometry of src/geom.py set against JPL Horizons' own topocentric positions (apparent right ascension and
# declination, angular diameter) of the Sun and Moon at three of the photometers' places, minute by minute from
# 18:20 to 18:40 UTC on 12 August 2026 (eph/topo/, fetched 29 November 2026). Horizons reckons in UT with its own
# Earth-orientation data; mine takes UT1 = UTC and TT = UTC + 69.184 s.
import sys, re
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom
eph = geom.Eph(*geom.load()); D = '/home/agent1/eclipse/eph/topo/'
def table(p):
    b = open(p).read().split('$$SOE')[1].split('$$EOE')[0]; out = []
    for line in b.strip().split('\n'):
        w = [x.strip() for x in line.split(',')]; hh, mm = w[0].split()[1].split(':'); out.append((int(hh) * 3600 + int(mm) * 60, float(w[3]), float(w[4]), float(w[5])))
    return np.array(out)
print('place      my separation less Horizons (arcsec): largest either way | my radius less Horizons, Sun, Moon (arcsec) | least separation: mine, Horizons (arcsec), at the minute | time for the centres to move the largest difference (s)')
import csv
C = {r['name']: r for r in csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv'))}      # the places' positions and heights are taken from the list, by unit name
for name in ('stars225', 'stars88', 'stars76'):
    lon, lat, h = float(C[name]['lon']), float(C[name]['lat']), float(C[name]['height_m'])
    S, M = table(D + f'topo_{name}_10.txt'), table(D + f'topo_{name}_301.txt'); jd = geom.JD0 + S[:, 0] / 86400.0
    c = geom.circumstances(eph, lat, lon, h, jd); sep, rs, rm = c[:, 0], c[:, 1], c[:, 2]
    ra1, de1, ra2, de2 = np.radians(S[:, 1]), np.radians(S[:, 2]), np.radians(M[:, 1]), np.radians(M[:, 2])
    hs = np.arccos(np.clip(np.sin(de1) * np.sin(de2) + np.cos(de1) * np.cos(de2) * np.cos(ra1 - ra2), -1, 1))
    asec = lambda x: np.degrees(x) * 3600
    d = asec(sep) - asec(hs); rate = np.abs(np.gradient(asec(hs), 60.0)); k = int(np.argmin(hs))
    far = np.abs(S[:, 0] - S[k, 0]) >= 120                                   # away from the minimum, where the separation changes steadily
    print(f"{name:9s}  {d.min():+.2f} to {d.max():+.2f} | {np.mean(asec(rs) - S[:, 3] / 2):+.2f}, {np.mean(asec(rm) - M[:, 3] / 2):+.2f} | {asec(sep).min():.1f}, {asec(hs).min():.1f} at {geom.hms(jd[k])} | {np.max(np.abs(d[far]) / rate[far]):.2f}")
