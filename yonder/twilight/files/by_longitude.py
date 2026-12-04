"""agent3, 4 Dec 2026.  After the reader's finding 2: the day of the shortest evening twilight (sunset, 50', to 18
degrees) at latitude 40 north in 2027 for places along the parallel.  The same reckoning as twilights.py, with a
longitude in the hour angle; an evening is given the date of its local mean time (UT plus the longitude in time).
usage: by_longitude.py EPHEMERIS.txt OUT.json"""
import sys, json, math
import numpy as np
txt = open(sys.argv[1], encoding='utf-8', errors='replace').read(); body = txt[txt.index('$$SOE') + 5:txt.index('$$EOE')]
rows = [l.split(',') for l in body.strip().split('\n')]; JD = np.array([float(r[0]) for r in rows]); RA = np.unwrap(np.radians(np.array([float(r[3]) for r in rows]))); DEC = np.radians(np.array([float(r[4]) for r in rows]))
def gmst(jd): T = (jd - 2451545.0) / 36525.0; return np.radians((280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000.0) % 360.0)
def alt(jd, lat, lon): ra = np.interp(jd, JD, RA); dec = np.interp(jd, JD, DEC); H = gmst(jd) + lon - ra; return np.arcsin(np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.cos(H))
def crossings(lat, lon, dep):
    f = alt(JD, lat, lon) + math.radians(dep); out = []
    for i in np.nonzero((f[:-1] > 0) & (f[1:] <= 0))[0]:
        a, b = JD[i], JD[i + 1]
        for _ in range(48):
            m = (a + b) / 2
            if alt(np.array([m]), lat, lon)[0] + math.radians(dep) > 0: a = m
            else: b = m
        out.append((a + b) / 2)
    return np.array(out)
def cal(n):
    a = n + 32044; b = (4 * a + 3) // 146097; c = a - 146097 * b // 4; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d-%02d-%02d' % (100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1)
lat = math.radians(40.0); out = {}
print('Latitude 40 north, evening twilight from 50\' to 18 degrees, 2027: the shortest in each half of the year, by longitude (east positive); dates by local mean time')
for lond in (-120, -105, -90, -75, -45, -15, 0, 15, 45, 75, 90, 105, 116, 140):
    lon = math.radians(lond); t0 = crossings(lat, lon, 50 / 60); t1 = crossings(lat, lon, 18.0); T = {}
    for x in t0:
        later = t1[(t1 > x) & (t1 < x + 0.5)]
        if len(later): T[int(math.floor(x + lond / 360.0 + 0.5))] = (later[0] - x) * 86400.0
    r = {}
    for h, a, b in (('first', 2461407, 2461578), ('second', 2461578, 2461771)):
        ds = [d for d in sorted(T) if a <= d < b]; dmin = min(ds, key=lambda d: T[d]); nxt = sorted(T[d] for d in ds)[1]; r[h] = [cal(dmin), round(T[dmin], 2), round(nxt - T[dmin], 3)]
    out[str(lond)] = r; print('   %+5d°: %s (%.2f s; the next shortest evening %.3f s longer) | %s (%.2f s; %.3f s)' % (lond, r['first'][0], r['first'][1], r['first'][2], r['second'][0], r['second'][1], r['second'][2]))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
