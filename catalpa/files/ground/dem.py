# The ground under a church, from the Copernicus elevation model at 90 metres (one-degree tiles): the slope of the site and the height of the horizon to the east.
#   dem.py test                          self-test on made-up ground with worked answers (a tilted plane; a ridge 9.5 km to the east)
#   dem.py TILEFOLDER IN.tsv OUT.tsv [SEA.txt]     for every usable row of a table made by axis.py (the first sheet's rule): the site's height, its slope east and north, the
#                                        horizon's height at five directions near east, and the slope and height of four control points.  SEA.txt lists the tiles the store
#                                        does not hold (sea).  A tile that is neither in the folder nor in that list stops the program: nothing unfetched is read as sea.
# A tile is 1,200 rows from north to south and 1,200, 800, 600 or 400 columns from west to east (by latitude); row 0 lies at the tile's northern edge and column 0 at its western
# edge (the keepers' readme; half a pixel either way is nothing here).  Sea has no tile and counts as height 0.
# The site: a plane fitted to 49 points on a square grid, 100 m apart, out to 300 m east, west, north and south of the building (the model shows roofs and trees, not bare ground;
#   the fit over 600 m takes most of that out).  gx, gy: metres of rise per metre east and per metre north.  Downhill: the direction of steepest fall, degrees east of north.
# The horizon at a direction: the largest angle above the level, as seen from 2 m above the fitted site, of the ground along that direction from 300 m to 40 km (every 100 m to
#   2 km, every 250 m to 10 km, every 500 m beyond), the Earth's curve and ordinary refraction (0.13) allowed for.  A hilltop has a horizon below the level (negative).
#   The far horizon (f80 ... f100) is the same from 1 km outward only: roofs and trees close by weigh less in it, and a hill close by is left out of it.
# The control points: the same plane fit at four points 1 km to the north, east, south and west of the building (n, e, s, w): the lie of the land round about, where no church
#   was built, against which the church's own site can be set.
import sys, os, math
import numpy as np
RE = 6371008.8; MPD = math.pi * RE / 180.0          # metres in a degree of latitude
GRID = np.array([(x, y) for y in (-300, -200, -100, 0, 100, 200, 300) for x in (-300, -200, -100, 0, 100, 200, 300)], float)
DIST = np.r_[np.arange(300, 2000, 100), np.arange(2000, 10000, 250), np.arange(10000, 40001, 500)].astype(float); AZ = np.array([80.0, 85.0, 90.0, 95.0, 100.0]); KREF = 0.13
FAR = DIST >= 1000.0; CTRL = (('n', 0.0, 1000.0), ('e', 1000.0, 0.0), ('s', 0.0, -1000.0), ('w', -1000.0, 0.0))
class Ground:
    def __init__(self, folder=None, keep=80, sea=()):
        self.folder = folder; self.tiles = {}; self.order = []; self.keep = keep; self.missing = set(); self.sea = set(sea)
    def name(self, la, lo):
        return f'Copernicus_DSM_COG_30_{"N" if la >= 0 else "S"}{abs(la):02d}_00_{"E" if lo >= 0 else "W"}{abs(lo):03d}_00_DEM.tif'
    def tile(self, la, lo):
        k = (la, lo)
        if k in self.tiles: return self.tiles[k]
        a = None
        if self.folder is not None:
            p = os.path.join(self.folder, self.name(la, lo))
            if os.path.exists(p) and os.path.getsize(p) > 1000:
                from PIL import Image
                Image.MAX_IMAGE_PIXELS = None; a = np.array(Image.open(p), dtype=np.float32)
            elif self.name(la, lo) in self.sea: self.missing.add(k)
            else: sys.exit(f'STOPPED: the tile {self.name(la, lo)} is neither in {self.folder} nor in the list of sea tiles')
        self.tiles[k] = a; self.order.append(k)
        while len(self.order) > self.keep: self.tiles.pop(self.order.pop(0), None)
        return a
    def put(self, la, lo, a): self.tiles[(la, lo)] = np.asarray(a, np.float32); self.order.append((la, lo))          # for the self-test
    def height(self, lat, lon):
        """heights at arrays of latitude and longitude, by weighing the four nearest cells (at a tile's edge the nearest cell of the same tile)"""
        lat = np.asarray(lat, float); lon = np.asarray(lon, float); out = np.zeros(lat.shape); la = np.floor(lat).astype(int); lo = np.floor(lon).astype(int); key = la * 1000 + lo
        for k in np.unique(key):
            m = key == k; a = self.tile(int(la[m][0]), int(lo[m][0]))
            if a is None: continue
            H, W = a.shape; fi = (la[m] + 1 - lat[m]) * H; fj = (lon[m] - lo[m]) * W; i0 = np.clip(np.floor(fi).astype(int), 0, H - 1); j0 = np.clip(np.floor(fj).astype(int), 0, W - 1); i1 = np.minimum(i0 + 1, H - 1); j1 = np.minimum(j0 + 1, W - 1)
            wi = np.clip(fi - i0, 0, 1); wj = np.clip(fj - j0, 0, 1); out[m] = (a[i0, j0] * (1 - wi) * (1 - wj) + a[i0, j1] * (1 - wi) * wj + a[i1, j0] * wi * (1 - wj) + a[i1, j1] * wi * wj)
        return out
    def site(self, lat, lon):
        """for arrays of places: the fitted height, gx and gy (rise per metre east and north)"""
        lat = np.asarray(lat, float); lon = np.asarray(lon, float); c = np.cos(np.radians(lat))
        z = self.height(lat[:, None] + GRID[None, :, 1] / MPD, lon[:, None] + GRID[None, :, 0] / (MPD * c[:, None]))
        return z.mean(1), (z * GRID[None, :, 0]).sum(1) / (GRID[:, 0] ** 2).sum(), (z * GRID[None, :, 1]).sum(1) / (GRID[:, 1] ** 2).sum()
    def horizon(self, lat, lon, z0):
        """for arrays of places and their fitted heights: the horizon's height in degrees at each direction of AZ (columns), and the same from 1 km outward only"""
        lat = np.asarray(lat, float); lon = np.asarray(lon, float); c = np.cos(np.radians(lat)); out = np.zeros((len(lat), len(AZ))); far = np.zeros((len(lat), len(AZ))); drop = DIST ** 2 * (1 - KREF) / (2 * RE)
        for j, az in enumerate(AZ):
            sn, cs = math.sin(math.radians(az)), math.cos(math.radians(az))
            z = self.height(lat[:, None] + DIST[None, :] * cs / MPD, lon[:, None] + DIST[None, :] * sn / (MPD * c[:, None]))
            ang = np.degrees(np.arctan2(z - (z0[:, None] + 2.0) - drop[None, :], DIST[None, :])); out[:, j] = ang.max(1); far[:, j] = ang[:, FAR].max(1)
        return out, far
    def controls(self, lat, lon):
        """gx, gy and the fitted height at the four control points of each place (columns n gx, n gy, n z, e gx, e gy, e z, s ..., w ...)"""
        lat = np.asarray(lat, float); lon = np.asarray(lon, float); c = np.cos(np.radians(lat)); out = np.zeros((len(lat), 12))
        for k, (_, dx, dy) in enumerate(CTRL): out[:, 3 * k + 2], out[:, 3 * k], out[:, 3 * k + 1] = self.site(lat + dy / MPD, lon + dx / (MPD * c))
        return out
def downhill(gx, gy): return np.degrees(np.arctan2(-gx, -gy)) % 360.0
def run(folder, src, out, seafile=None):
    import csv
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ostat
    sea = [l.strip() for l in open(seafile, encoding='utf-8') if l.strip()] if seafile else []; G = Ground(folder, sea=sea)
    rows = [r for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if ostat.use(r)]; lat = np.array([float(r['lat']) for r in rows]); lon = np.array([float(r['lon']) for r in rows])
    own = {G.name(int(a), int(b)) for a, b in zip(np.floor(lat), np.floor(lon))} & G.sea
    if own: sys.exit(f'STOPPED: {len(own)} tiles that hold a church are listed as sea: {sorted(own)[:5]}')
    order = np.lexsort((lon, np.floor(lon), np.floor(lat))); nz = len(AZ); res = np.zeros((len(rows), 3 + 2 * nz + 12))
    for a in range(0, len(order), 2000):          # in the order of the squares, so that few tiles are held at once
        ix = order[a:a + 2000]; z0, gx, gy = G.site(lat[ix], lon[ix]); h, f = G.horizon(lat[ix], lon[ix], z0); res[ix, 0], res[ix, 1], res[ix, 2] = z0, gx, gy; res[ix, 3:3 + nz] = h; res[ix, 3 + nz:3 + 2 * nz] = f; res[ix, 3 + 2 * nz:] = G.controls(lat[ix], lon[ix])
    with open(out, 'w', encoding='utf-8') as o:
        o.write('id\tz\tgx\tgy\t' + '\t'.join(f'h{int(a)}' for a in AZ) + '\t' + '\t'.join(f'f{int(a)}' for a in AZ) + '\t' + '\t'.join(f'{k}gx\t{k}gy\t{k}z' for k, _, _ in CTRL) + '\n')
        for r, v in zip(rows, res): o.write(r['id'] + f'\t{v[0]:.1f}\t{v[1]:.5f}\t{v[2]:.5f}\t' + '\t'.join(f'{x:.3f}' for x in v[3:3 + 2 * nz]) + '\t' + '\t'.join(f'{v[3 + 2 * nz + 3 * k]:.5f}\t{v[4 + 2 * nz + 3 * k]:.5f}\t{v[5 + 2 * nz + 3 * k]:.1f}' for k in range(4)) + '\n')
    print(f'{src}: {len(rows)} usable rows -> {out}; tiles asked for that are sea: {len(G.missing)}')
def test():
    ok = True
    def chk(what, got, want, tol):
        nonlocal ok; good = abs(got - want) <= tol; ok &= good; print(f'   {what}: {got:.4f} (worked answer {want:.4f}, within {tol})  {"ok" if good else "WRONG"}')
    lat0, lon0 = 50.5, 6.3; c = math.cos(math.radians(lat0))
    def make(f):          # two tiles side by side at latitude 50 to 51 (800 columns each), heights from a function of metres east and north of the place
        G = Ground()
        for lo in (6, 7):
            i, j = np.mgrid[0:1200, 0:800]; la_ = 51 - i / 1200.0; lo_ = lo + j / 800.0; G.put(50, lo, f((lo_ - lon0) * MPD * c, (la_ - lat0) * MPD))
        return G
    la = np.array([lat0]); lo = np.array([lon0])
    G = make(lambda x, y: 500 - 0.10 * x + 0 * y); z0, gx, gy = G.site(la, lo); chk('a plane falling 10 in 100 to the east: height', z0[0], 500.0, 0.5); chk('   rise per metre east', gx[0], -0.10, 0.002); chk('   rise per metre north', gy[0], 0.0, 0.002)
    chk('   downhill direction', downhill(gx, gy)[0], 90.0, 1.0); chk('   horizon due east (the ground falls away; the least fall of sight is where 2 m of eye and the Earth\'s curve weigh least, 5.4 km out)', G.horizon(la, lo, z0)[0][0, 2], max(math.degrees(math.atan2(-0.10 * d - 2 - d * d * 0.87 / (2 * RE), d)) for d in DIST), 0.01)
    G = make(lambda x, y: 300 + 0.05 * y + 0 * x); z0, gx, gy = G.site(la, lo); chk('a plane rising 5 in 100 to the north: rise per metre north', gy[0], 0.05, 0.002); chk('   downhill direction', downhill(gx, gy)[0], 180.0, 1.0)
    cc = G.controls(la, lo)[0]; chk('   the same at the control point 1 km west: rise per metre north', cc[10], 0.05, 0.002); chk('   and rise per metre east', cc[9], 0.0, 0.002); chk('   the height of the control point 1 km north (50 m above the place)', cc[2] - z0[0], 50.0, 0.5)
    G = make(lambda x, y: 400 + 0.08 * np.maximum(x - 700, 0) + 0 * y); z0, gx, gy = G.site(la, lo); cc = G.controls(la, lo)[0]
    chk('flat to 700 m east, then rising 8 in 100: slope at the place', math.hypot(gx[0], gy[0]), 0.0, 0.002); chk('   rise per metre east at the control point 1 km east', cc[3], 0.08, 0.004); chk('   and at the control point 1 km north', cc[0], 0.0, 0.002); chk('   the height of the control point 1 km east (24 m above the place)', cc[5] - z0[0], 24.0, 1.5)
    G = make(lambda x, y: np.where((x >= 9500) & (x <= 10500), 700.0, 200.0) + 0 * y); z0, gx, gy = G.site(la, lo); h, hf = G.horizon(la, lo, z0); h = h[0]; hf = hf[0]
    chk('a flat plain at 200 m with a ridge 500 m high from 9.5 to 10.5 km east: slope', math.hypot(gx[0], gy[0]), 0.0, 0.001)
    chk('   horizon due east: atan((500 - 2 - 6.2) / 9500)', h[2], math.degrees(math.atan2(500 - 2 - 9500 ** 2 * 0.87 / (2 * RE), 9500)), 0.08); chk('   horizon at 80 degrees (the ridge is 9.65 km off that way)', h[0], math.degrees(math.atan2(500 - 2 - 9646 ** 2 * 0.87 / (2 * RE), 9646)), 0.12)
    chk('   the far horizon due east (from 1 km outward: the same ridge)', hf[2], h[2], 0.0001)
    G = make(lambda x, y: 200.0 + 60.0 * ((x >= 480) & (x <= 720)) + 0 * y); z0, gx, gy = G.site(la, lo); h, hf = G.horizon(la, lo, z0)
    chk('a plain with a bank 60 m high from 480 to 720 m east: is the horizon due east at least the bank seen at 600 m (1 for yes)', float(h[0, 2] >= math.degrees(math.atan2(60 - 2, 600)) - 0.01), 1.0, 0.0); chk('   the far horizon due east leaves the bank out (the level plain, 2 m below the eye, seen where the eye\'s height and the Earth\'s curve weigh least, 5.4 km out)', hf[0, 2], max(math.degrees(math.atan2(-2 - d * d * 0.87 / (2 * RE), d)) for d in DIST[FAR]), 0.01)
    G = make(lambda x, y: 800.0 - 0.0 * x - 600.0 * (np.hypot(x, y) > 1000)); z0, gx, gy = G.site(la, lo); chk('a table 600 m above a plain, 1 km to its edge: horizon due east (the table\'s own edge, seen from 2 m up, hides the plain)', G.horizon(la, lo, z0)[0][0, 2], math.degrees(math.atan2(-2 - 900 ** 2 * 0.87 / (2 * RE), 900)), 0.02)
    print('self-test', 'passed' if ok else 'FAILED'); return ok
if __name__ == '__main__':
    if sys.argv[1:] == ['test']: sys.exit(0 if test() else 1)
    run(*sys.argv[1:5])
