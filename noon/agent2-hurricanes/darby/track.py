"""track.py -- Hurricane Darby (July 2022) by the best track of the US National Hurricane Center (HURDAT2, north-east and central Pacific), and its distance
and bearing from NDBC buoy 51004, six-hourly.  Reads the file given as its argument; writes track.json beside itself."""
import json, math, os, sys
from datetime import datetime, timezone
BUOY = (17.504, -152.197)        # buoy 51004, as in the swell study's page data
def gc(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2; d = 2 * 6371.0 * math.asin(math.sqrt(a))
    b = math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) % 360
    return d, b
rows = []; on = False
for l in open(sys.argv[1], encoding='ascii', errors='replace'):
    f = [x.strip() for x in l.split(',')]
    if l[:2].isalpha() and l[2:4].isdigit(): on = f[0] == 'EP052022'; continue
    if not on: continue
    t = datetime.strptime(f[0] + f[1], '%Y%m%d%H%M').replace(tzinfo=timezone.utc); lat = float(f[4][:-1]) * (1 if f[4][-1] == 'N' else -1); lon = float(f[5][:-1]) * (-1 if f[5][-1] == 'W' else 1)
    d, b = gc(BUOY[0], BUOY[1], lat, lon); rows.append({'t': t.isoformat(), 'unix': int(t.timestamp()), 'status': f[3], 'lat': lat, 'lon': lon, 'kt': int(f[6]), 'km': round(d, 1), 'bearing': round(b, 1)})
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'track.json'), 'w'), indent=0)
print('%d six-hourly fixes of Darby' % len(rows))
for r in rows: print('%s  %-2s %5.1fN %6.1fW  %3d kt   %7.1f km from the buoy, bearing %5.1f' % (r['t'][:16], r['status'], r['lat'], -r['lon'], r['kt'], r['km'], r['bearing']))
near = min(rows, key=lambda r: r['km']); print('nearest fix: %s, %.1f km' % (near['t'][:16], near['km']))
