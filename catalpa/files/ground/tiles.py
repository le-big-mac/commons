# Which one-degree tiles of the elevation model the ground program will ask for: for every usable outline, the tiles under its site and control points (out to 1.4 km)
# and under its sight lines to the east (directions 80 and 100 degrees, every 5 km to 40 km).  Positions only are read: no axis, no ground.
#   tiles.py > dem/wanted.txt
import sys, os, csv, math
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src')
import ostat, score_orient as so, dem
lat = []; lon = []; seen = set()
for c in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if ostat.use(r) and r['id'] not in seen: seen.add(r['id']); lat.append(float(r['lat'])); lon.append(float(r['lon']))
lat = np.array(lat); lon = np.array(lon); cs = np.cos(np.radians(lat)); want = set()
pts = [(dx, dy) for dx in (-1400.0, 1400.0) for dy in (-1400.0, 1400.0)] + [(d * math.sin(math.radians(a)), d * math.cos(math.radians(a))) for a in (80.0, 100.0) for d in range(5000, 40001, 5000)]
for dx, dy in pts: want |= set(zip(np.floor(lat + dy / dem.MPD).astype(int).tolist(), np.floor(lon + dx / (dem.MPD * cs)).astype(int).tolist()))
G = dem.Ground()
for la, lo in sorted(want): print(G.name(la, lo))
print(f'{len(lat)} usable outlines; {len(want)} tiles wanted', file=sys.stderr)
