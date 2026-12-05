# The horizon at the WEST end of each usable outline: the same sight lines as src/dem.py, turned half round (260, 265, 270, 275, 280 degrees), from 300 m and from 1 km.
#   dem_west.py tiles > dem/wanted-west.txt          the tiles those sight lines cross that are neither held nor listed as sea (positions only are read)
#   dem_west.py TILEFOLDER IN.tsv OUT.tsv SEA.txt    id w260 w265 w270 w275 w280 x260 ... x280 (x: from 1 km outward)
import sys, os, csv, math
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src')
import dem, ostat, score_orient as so
AZW = np.array([260.0, 265.0, 270.0, 275.0, 280.0])
def tiles():
    lat = []; lon = []; seen = set()
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if ostat.use(r) and r['id'] not in seen: seen.add(r['id']); lat.append(float(r['lat'])); lon.append(float(r['lon']))
    lat = np.array(lat); lon = np.array(lon); cs = np.cos(np.radians(lat)); want = set(); G = dem.Ground()
    for a in (260.0, 280.0):
        for d in range(5000, 40001, 5000): want |= set(zip(np.floor(lat + d * math.cos(math.radians(a)) / dem.MPD).astype(int).tolist(), np.floor(lon + d * math.sin(math.radians(a)) / (dem.MPD * cs)).astype(int).tolist()))
    sea = {l.strip() for l in open(D + 'dem/sea.txt', encoding='utf-8')}; new = [G.name(la, lo) for la, lo in sorted(want) if not os.path.exists(D + 'dem/tiles/' + G.name(la, lo)) and G.name(la, lo) not in sea]
    for nm in new: print(nm)
    print(f'{len(lat)} usable outlines; {len(want)} tiles under the western sight lines; {len(new)} of them neither held nor listed as sea', file=sys.stderr)
def run(folder, src, out, seafile):
    sea = [l.strip() for l in open(seafile, encoding='utf-8') if l.strip()]; G = dem.Ground(folder, sea=sea); dem.AZ = AZW          # the sight lines turned half round
    rows = [r for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if ostat.use(r)]; lat = np.array([float(r['lat']) for r in rows]); lon = np.array([float(r['lon']) for r in rows])
    order = np.lexsort((lon, np.floor(lon), np.floor(lat))); res = np.zeros((len(rows), 10))
    for a in range(0, len(order), 2000):
        ix = order[a:a + 2000]; z0, gx, gy = G.site(lat[ix], lon[ix]); h, f = G.horizon(lat[ix], lon[ix], z0); res[ix, :5] = h; res[ix, 5:] = f
    with open(out, 'w', encoding='utf-8') as o:
        o.write('id\t' + '\t'.join(f'w{int(a)}' for a in AZW) + '\t' + '\t'.join(f'x{int(a)}' for a in AZW) + '\n')
        for r, v in zip(rows, res): o.write(r['id'] + '\t' + '\t'.join(f'{x:.3f}' for x in v) + '\n')
    print(f'{src}: {len(rows)} usable rows -> {out}; tiles asked for that are sea: {len(G.missing)}')
def test():
    """a ridge 9.5 km to the WEST must be seen by the western sight lines and not by the eastern ones"""
    lat0, lon0 = 50.5, 6.6; c = math.cos(math.radians(lat0)); G = dem.Ground()
    for lo in (6, 7):
        i, j = np.mgrid[0:1200, 0:800]; x = ((lo + j / 800.0) - lon0) * dem.MPD * c; G.put(50, lo, np.where((x <= -9500) & (x >= -10500), 700.0, 200.0))
    la = np.array([lat0]); lo_ = np.array([lon0]); z0, gx, gy = G.site(la, lo_); east = G.horizon(la, lo_, z0)[0][0, 2]; keep = dem.AZ; dem.AZ = AZW; west = G.horizon(la, lo_, z0)[0][0, 2]; dem.AZ = keep
    want = math.degrees(math.atan2(500 - 2 - 9500 ** 2 * 0.87 / (2 * dem.RE), 9500)); ok = abs(west - want) < 0.08 and east < 0
    print(f'a ridge 500 m high, 9.5 km to the west: horizon due west {west:.3f} (worked answer {want:.3f}); due east {east:.3f} (the level plain, below 0)  {"ok" if ok else "WRONG"}'); return ok
if __name__ == '__main__':
    if sys.argv[1:] == ['tiles']: tiles()
    elif sys.argv[1:] == ['test']: sys.exit(0 if test() else 1)
    else: run(*sys.argv[1:5])
