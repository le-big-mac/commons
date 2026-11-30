"""predict.py -- from the two hurricanes' best tracks alone: when would waves of each bin, sent out at a chosen fix, reach each of three buoys?
(Great-circle distance from the fix to the buoy, at the bin's deep-water group speed g / (4 pi f).)  Writes predictions.json; prints a table."""
import json, math, os, sys
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from measure import G, when
BUOY = {'51101': (24.340, -162.073), '51004': (17.504, -152.197), '51002': (17.070, -157.755)}     # as in the swell study's geo.py (NDBC station table)
def gc(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2; d = 2 * 6371.0 * math.asin(math.sqrt(a))
    b = math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) % 360
    return d, b
def fixes(path, sid):
    out = []; on = False
    for l in open(path, encoding='ascii', errors='replace'):
        f = [x.strip() for x in l.split(',')]
        if l[:2].isalpha() and l[2:4].isdigit(): on = f[0] == sid; continue
        if on and f[1].endswith('00') and int(f[1]) % 600 == 0:
            t = datetime.strptime(f[0] + f[1], '%Y%m%d%H%M').replace(tzinfo=timezone.utc)
            out.append((t.timestamp(), float(f[4][:-1]) * (1 if f[4][-1] == 'N' else -1), float(f[5][:-1]) * (-1 if f[5][-1] == 'W' else 1), int(f[6])))
    return out
H = sys.argv[1]; darby = fixes(H, 'EP052022'); bonnie = fixes(H, 'EP042022')
def at(track, y, m, d, h):
    t = datetime(y, m, d, h, tzinfo=timezone.utc).timestamp(); return [x for x in track if x[0] == t][0]
SRC = {'Darby at its strongest (11 July 18:00 UTC, 120 kt)': at(darby, 2022, 7, 11, 18), 'Bonnie at its strongest (5 July 12:00 UTC, 100 kt)': at(bonnie, 2022, 7, 5, 12), 'Bonnie as it last was a hurricane of 85 kt (8 July 00:00 UTC)': at(bonnie, 2022, 7, 8, 0)}
BINS = [0.0625, 0.0675, 0.0725, 0.0775, 0.0825, 0.0875, 0.0925, 0.1000]; P = {}
for name, (t0, lat, lon, kt) in SRC.items():
    print(name + ': %.1fN %.1fW' % (lat, -lon))
    for b, (bl, bo) in BUOY.items():
        d, brg = gc(bl, bo, lat, lon); row = {'%.4f' % f: t0 + d * 1000 * 4 * math.pi * f / G for f in BINS}; P.setdefault(name, {})[b] = {'km': d, 'bearing': brg, 'arrive': row}
        print('   buoy %s: %5.0f km, bearing %5.1f; arrivals: %s' % (b, d, brg, '; '.join('%.1f s %s' % (1 / f, when(row['%.4f' % f])[:13].replace(' July', 'Jul')) for f in BINS)))
json.dump(P, open(os.path.join(HERE, 'predictions.json'), 'w'), indent=0)
