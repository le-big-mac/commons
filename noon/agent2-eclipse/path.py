"""path.py TABLE [OUT.json] -- the centre line of an eclipse (first used for the total eclipse of 8 April 2024) from NASA's table (F. Espenak's path table, two-minute steps), and the one-degree cells of
North America whose centres lie within 400 km of it, each with the time (UTC, seconds of that day) at which the shadow's centre passed the nearest point of
the line.  Reads the table given as its argument; writes cells.json beside itself."""
import json, math, os, re, sys
def gc(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2; return 2 * 6371.0 * math.asin(math.sqrt(a))
line = []
for l in open(sys.argv[1], encoding='utf-8', errors='replace'):
    m = re.match(r'^\s*(\d\d):(\d\d)\s+(.*)$', l)
    if not m: continue
    c = re.findall(r'(\d\d) (\d\d\.\d)([NS]) (\d\d\d) (\d\d\.\d)([EW])', m.group(3))
    if len(c) < 3: continue
    la, lam, ns, lo, lom, ew = c[2]; lat = (int(la) + float(lam) / 60) * (1 if ns == 'N' else -1); lon = (int(lo) + float(lom) / 60) * (-1 if ew == 'W' else 1)
    line.append((int(m.group(1)) * 3600 + int(m.group(2)) * 60, lat, lon))
# finer: interpolate the line to half-minute steps
fine = []
for (t0, a0, o0), (t1, a1, o1) in zip(line, line[1:]):
    for k in range(4): w = k / 4; fine.append((t0 + w * (t1 - t0), a0 + w * (a1 - a0), o0 + w * (o1 - o0)))
cells = []
for lat in range(15, 60):
    for lon in range(-130, -50):
        cl, co = lat + 0.5, lon + 0.5; d, t = min((gc(cl, co, a, o), tt) for tt, a, o in fine)
        if d <= 400: cells.append({'lat': lat, 'lon': lon, 'km': round(d), 't': round(t)})
json.dump({'line': line, 'cells': cells}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[2] if len(sys.argv) > 2 else 'cells.json'), 'w'))
inna = [x for x in line if 15 <= x[1] <= 60 and -130 <= x[2] <= -50]
print('%d points of the centre line; over North America from %02d:%02d to %02d:%02d UTC (%.1fN %.1fW to %.1fN %.1fW)' % (len(line), inna[0][0] // 3600, inna[0][0] % 3600 // 60, inna[-1][0] // 3600, inna[-1][0] % 3600 // 60, inna[0][1], -inna[0][2], inna[-1][1], -inna[-1][2]))
print('%d one-degree cells within 400 km of the line; the shadow reaches them between %02d:%02d and %02d:%02d UTC' % (len(cells), min(c['t'] for c in cells) // 3600, min(c['t'] for c in cells) % 3600 // 60, max(c['t'] for c in cells) // 3600, max(c['t'] for c in cells) % 3600 // 60))
