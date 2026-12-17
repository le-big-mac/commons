#!/usr/bin/env python3
"""horizon.py: al-Biruni's mountain at Nandana held to the Copernicus elevation model.

   horizon.py count              the tiles' tags and shapes, the fort's point, nothing of the ground's heights
   horizon.py rehearse NAME      a made-up world (see world()): everything the real mode prints, on made-up ground
   horizon.py real               the real ground (refuses until sheet/SEALED-AT exists)

   The ground is read from the tiles as their own tags lay them (a cell's centre on the whole second).
   Angles are reckoned on the WGS84 ellipsoid from the places themselves; the model's heights (above the geoid) are
   taken as heights above the ellipsoid, i.e. the geoid's own slope against the ellipsoid is left out (my checker
   sizes what that leaves out at 0.07 to 0.22 minute of dip, the true dip the smaller).
   The places along a bearing are laid on a sphere of the local mean radius, so a ray called 150 or 210 lies some
   0.12 degree off that bearing on the ellipsoid; each place's angle is reckoned from the place itself.

   As mended after my checker's read of the design (check-self-84), before any real height was read:
   tops by how far they stand clear; THE SUMMIT the nearest fit top; the eye moved off a top that hides its own
   plain; steps of 10 m for the first kilometre and 30 m beyond; six refractions; the foot only from windows that
   are half level; the plain at the horizon taken as the foot is taken.
"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import json, math, hashlib
import numpy as np

HOME = os.path.expanduser('~/biruni/')
A_, F_ = 6378137.0, 1 / 298.257223563
E2 = F_ * (2 - F_)
FORT = (32 + 43 / 60 + 34.1764 / 3600, 73 + 13 / 60 + 42.0334 / 3600)          # AFTER-LOOK: Wikidata's coordinate for the fort (item Q6963180, 32 43 34.1764 N, 73 13 42.0334 E, 'imported from English Wikipedia'), 736 m from the encyclopedia's present point
EYE = 1.6
KS = (-0.05, 0.0, 0.07, 0.13, 0.20, 0.35)
KSTD = 0.13
HIS_H = 652 + 3 / 60 + 18 / 3600        # 652;3,18 cubits
HIS_R = 12803337 + 2 / 60 + 9 / 3600    # 12,803,337;2,9 cubits
EARTH = 6371.0
TILES = [(32, 73), (32, 72), (32, 74), (31, 72), (31, 73), (31, 74)]
CLEAR = 30.0          # a top counts for THE SUMMIT only if it stands this far clear before any higher ground
OVER = 50.0           # and this far above the fort's top
kk = lambda k: 'dip%+.2f' % k
ka = lambda k: 'all%+.2f' % k


def radii(lat):
    s = math.sin(math.radians(lat)); w = math.sqrt(1 - E2 * s * s)
    return A_ * (1 - E2) / w ** 3, A_ / w          # M (along the meridian), N (across it)


def radius_along(lat, az):
    M, N = radii(lat); a = math.radians(az)
    return 1 / (math.cos(a) ** 2 / M + math.sin(a) ** 2 / N)


def ecef(lat, lon, h):
    la, lo = np.radians(lat), np.radians(lon); N = A_ / np.sqrt(1 - E2 * np.sin(la) ** 2)
    return np.stack([(N + h) * np.cos(la) * np.cos(lo), (N + h) * np.cos(la) * np.sin(lo), (N * (1 - E2) + h) * np.sin(la)], axis=-1)


def up_at(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


def along(lat0, lon0, az, d):
    """places at distances d (metres) on bearing az (degrees east of north) from a place, on a sphere of the local mean radius;
       the angle of each place is afterwards reckoned from the place itself, so the sphere only says where to look"""
    M, N = radii(lat0); R = math.sqrt(M * N); la0, lo0, a = math.radians(lat0), math.radians(lon0), math.radians(az); s = np.asarray(d) / R
    la = np.arcsin(np.sin(la0) * np.cos(s) + np.cos(la0) * np.sin(s) * math.cos(a))
    lo = lo0 + np.arctan2(math.sin(a) * np.sin(s) * math.cos(la0), np.cos(s) - math.sin(la0) * np.sin(la))
    return np.degrees(la), np.degrees(lo)


def offset(lat0, lon0, lat, lon):
    """metres east and north of a place (near by: flat)"""
    M, N = radii(lat0)
    return np.radians(np.asarray(lon) - lon0) * N * math.cos(math.radians(lat0)), np.radians(np.asarray(lat) - lat0) * M


def cellsize(lat0):
    M, N = radii(lat0)
    return M * math.radians(1 / 3600), N * math.cos(math.radians(lat0)) * math.radians(1 / 3600)          # metres north to south, east to west


class Tiles:
    """the model's tiles, each asserted by its own tags; a made-up world may put its own heights into the same arrays"""
    def __init__(self, fill=None):
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        self.t = {}
        for la, lo in TILES:
            p = HOME + 'dem/Copernicus_DSM_COG_10_N%02d_00_E%03d_00_DEM.tif' % (la, lo)
            im = Image.open(p); tp = im.tag_v2[33922]; gk = im.tag_v2[34735]; sc = im.tag_v2[33550]
            assert tuple(tp[:2]) == (0.0, 0.0) and abs(tp[3] - lo) < 1e-12 and abs(tp[4] - (la + 1)) < 1e-12, ('tie point', p, tp)
            assert 1025 in gk[4::4] and gk[4 + 4 * list(gk[4::4]).index(1025) + 3] == 2, ('not pixel-is-point', p)
            assert im.size == (3600, 3600) and abs(sc[0] - 1 / 3600) < 1e-12 and abs(sc[1] - 1 / 3600) < 1e-12, ('size or scale', p, im.size, sc)
            if fill is None:
                self.t[(la, lo)] = np.array(im, dtype=np.float32)
            else:
                i, j = np.meshgrid(np.arange(3600), np.arange(3600), indexing='ij')
                self.t[(la, lo)] = fill(la + 1 - i / 3600.0, lo + j / 3600.0).astype(np.float32)

    def height(self, lat, lon):
        lat = np.asarray(lat, dtype=np.float64); lon = np.asarray(lon, dtype=np.float64); out = np.full(lat.shape, np.nan)
        la = np.floor(lat).astype(int); lo = np.floor(lon).astype(int)
        # A tile's rows run from its northern whole degree down to one cell above its southern one. In the last cell before a
        # whole degree (south of the last row, east of the last column) the last row or column is held, not joined to the
        # next tile's first. A place on a whole degree of latitude exactly is read from the tile to the north (not met here).
        for (ta, to), a in self.t.items():
            m = (la == ta) & (lo == to)
            if m.any():
                fi = (ta + 1 - lat[m]) * 3600.0; fj = (lon[m] - to) * 3600.0
                i0 = np.clip(np.floor(fi).astype(int), 0, 3598); j0 = np.clip(np.floor(fj).astype(int), 0, 3598)
                wi = np.clip(fi - i0, 0, 1); wj = np.clip(fj - j0, 0, 1)
                out[m] = a[i0, j0] * (1 - wi) * (1 - wj) + a[i0, j0 + 1] * (1 - wi) * wj + a[i0 + 1, j0] * wi * (1 - wj) + a[i0 + 1, j0 + 1] * wi * wj
        return out

    def cells_near(self, lat0, lon0, metres):
        """the cells of the tile that holds a place, within a square about it: their places and heights"""
        ta, to = int(math.floor(lat0)), int(math.floor(lon0)); a = self.t[(ta, to)]; dy, dx = cellsize(lat0)
        di = int(math.ceil(metres / dy)); dj = int(math.ceil(metres / dx)); ic = int(round((ta + 1 - lat0) * 3600)); jc = int(round((lon0 - to) * 3600))
        i0, i1, j0, j1 = ic - di, ic + di + 1, jc - dj, jc + dj + 1
        assert i0 >= 0 and j0 >= 0 and i1 <= 3600 and j1 <= 3600, 'the square leaves the tile'
        ii, jj = np.meshgrid(np.arange(i0, i1), np.arange(j0, j1), indexing='ij')
        return ta + 1 - ii / 3600.0, to + jj / 3600.0, a[i0:i1, j0:j1].astype(np.float64)


class Smooth:
    """made-up ground given by a function of place (not through the tiles)"""
    def __init__(self, f): self.f = f
    def height(self, lat, lon): return self.f(np.asarray(lat, dtype=np.float64), np.asarray(lon, dtype=np.float64))
    def cells_near(self, lat0, lon0, metres):
        ta, to = int(math.floor(lat0)), int(math.floor(lon0)); dy, dx = cellsize(lat0)
        di = int(math.ceil(metres / dy)); dj = int(math.ceil(metres / dx)); ic = int(round((ta + 1 - lat0) * 3600)); jc = int(round((lon0 - to) * 3600))
        ii, jj = np.meshgrid(np.arange(ic - di, ic + di + 1), np.arange(jc - dj, jc + dj + 1), indexing='ij')
        la, lo = ta + 1 - ii / 3600.0, to + jj / 3600.0
        return la, lo, self.f(la, lo)


DIST = np.concatenate([np.arange(10.0, 1000.0, 10.0), np.arange(1000.0, 150000.1, 30.0)])          # 10 m for the first kilometre, 30 m beyond
BEAR = np.arange(90.0, 270.01, 0.25)
SOUTH = BEAR[(BEAR >= 150.0) & (BEAR <= 210.0)]


def med21(z):
    """each height replaced by the middle of the 21 samples about it (the ends by what there is): one tree or roof on the ray is taken out"""
    p = np.pad(z, 10, mode='edge'); w = np.lib.stride_tricks.sliding_window_view(p, 21)
    return np.median(w, axis=1)


def horizon(G, lat0, lon0, h0, bearings=BEAR, smooth=False):
    """for each bearing: for each k the dip of the horizon in minutes, and (for the standard k) how far the horizon is and how high its ground"""
    out = []; P0 = ecef(lat0, lon0, h0); up = up_at(lat0, lon0)
    for az in bearings:
        la, lo = along(lat0, lon0, az, DIST); z = G.height(la, lo); n = len(DIST)
        if np.isnan(z).any(): n = int(np.argmax(np.isnan(z)))          # beyond the tiles: the ray ends there
        la, lo, z = la[:n], lo[:n], z[:n]
        if smooth: z = med21(z)
        v = ecef(la, lo, z) - P0; d = np.linalg.norm(v, axis=1); e = np.degrees(np.arcsin((v @ up) / d)) * 60
        R = radius_along(lat0, az); row = {'az': float(az), 'reach': float(DIST[n - 1])}
        for k in KS:
            ea = e + np.degrees(k * d / (2 * R)) * 60; i = int(np.argmax(ea)); row[kk(k)] = float(-ea[i])
            if k == KSTD:
                row['far'] = float(d[i]); row['ground'] = float(z[i])
                row['own'] = bool(d[i] <= 1000.0)          # the horizon is made by ground within a kilometre of the eye
        out.append(row)
    return out


def southern(rows):
    """the bearings 150 to 210: which have a plain horizon (by the standard refraction), and the middle dips over those"""
    S = [r for r in rows if 150.0 <= r['az'] <= 210.0]; P = [r for r in S if r['far'] > 30000.0 and r['ground'] < 260.0]
    res = {'bearings': len(S), 'plain': len(P), 'plain_degrees': 60.0 * len(P) / len(S), 'own': int(sum(r['own'] for r in S))}
    for k in KS:
        res[kk(k)] = float(np.median([r[kk(k)] for r in P])) if P else None
        res[ka(k)] = float(np.median([r[kk(k)] for r in S]))
        if P: res['lo%+.2f' % k], res['hi%+.2f' % k] = float(min(r[kk(k)] for r in P)), float(max(r[kk(k)] for r in P))
    res['far'] = float(np.median([r['far'] for r in P])) if P else None
    res['ground'] = float(np.median([r['ground'] for r in P])) if P else None
    return res


def tops(G):
    """Every top within 3 km of the fort's point with how far it stands CLEAR: its height less the height of the highest pass by
       which higher ground can be reached (the edge of the window, 3.3 km out, counts as higher ground). Of equal cells the first
       is the top. Returns (height, metres from the fort, bearing, lat, lon, clear) highest first; the fort's top; the model at the point."""
    la, lo, z = G.cells_near(FORT[0], FORT[1], 3300.0); H, W = z.shape; zf = z.ravel(); n = H * W
    order = np.argsort(-zf, kind='stable'); rank = np.empty(n, dtype=np.int64); rank[order] = np.arange(n)
    parent = np.full(n, -1, dtype=np.int64); peak = np.zeros(n, dtype=np.int64); clear = {}; edged = {}
    def find(a):
        r = a
        while parent[r] != r: r = parent[r]
        while parent[a] != r: parent[a], a = r, parent[a]
        return r
    for idx in order:
        idx = int(idx); i, j = divmod(idx, W); parent[idx] = idx; peak[idx] = idx
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if (di or dj) and 0 <= i + di < H and 0 <= j + dj < W:
                    nb = (i + di) * W + (j + dj)
                    if parent[nb] >= 0:
                        ra, rb = find(idx), find(nb)
                        if ra != rb:
                            hi, lw = (ra, rb) if rank[peak[ra]] < rank[peak[rb]] else (rb, ra)
                            if int(peak[lw]) != idx: clear.setdefault(int(peak[lw]), float(zf[peak[lw]] - zf[idx]))          # the lower top's pass is this cell
                            parent[lw] = hi
        if i in (0, H - 1) or j in (0, W - 1):
            p = int(peak[find(idx)]); edged.setdefault(p, float(zf[p] - zf[idx]))          # the top's ground reaches the window's edge here
    x, y = offset(FORT[0], FORT[1], la, lo); r = np.hypot(x, y).ravel(); bear = (np.degrees(np.arctan2(x, y)) % 360).ravel(); laf, lof = la.ravel(), lo.ravel()
    out = []
    for p in set(list(clear) + list(edged)):
        c = min(clear.get(p, np.inf), edged.get(p, np.inf))
        if c >= 10.0 and r[p] <= 3000.0: out.append((float(zf[p]), float(r[p]), float(bear[p]), float(laf[p]), float(lof[p]), float(c)))
    out.sort(key=lambda s: (-s[0], s[1]))
    near = r <= 300.0; k = int(np.argmax(np.where(near, zf, -np.inf)))
    fort = (float(zf[k]), float(r[k]), float(bear[k]), float(laf[k]), float(lof[k]))
    at = float(G.height(np.array([FORT[0]]), np.array([FORT[1]]))[0])
    return out, fort, at


def lowest_between(G, a, b):
    """the lowest ground on the straight line between two places (every 10 m): the gorge"""
    x, y = offset(a[0], a[1], b[0], b[1]); L = float(np.hypot(x, y)); t = np.arange(0.0, 1.0001, 10.0 / max(L, 10.0))
    z = G.height(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    return float(np.min(z)), L


def eye_place(G, T):
    """Where the eye stands: on the top, unless from there ground within a kilometre makes the southern horizon in some bearing
       (a table top, a level shoulder). Then: the highest cell within 300 m of the top and not more than 20 m under it from which
       no ground within a kilometre makes the horizon in any bearing from 150 to 210; if there is none, the top."""
    def own(lat, lon, h):
        return int(sum(r['own'] for r in horizon(G, lat, lon, h + EYE, bearings=SOUTH)))
    n0 = own(T[3], T[4], T[0])
    if n0 == 0: return (T[0], T[3], T[4]), 0.0, n0, 0
    la, lo, z = G.cells_near(T[3], T[4], 330.0); x, y = offset(T[3], T[4], la, lo); r = np.hypot(x, y)
    c = [(float(z[i, j]), float(la[i, j]), float(lo[i, j]), float(r[i, j])) for i, j in zip(*np.nonzero((r <= 300.0) & (z >= T[0] - 20.0) & (r > 1.0)))]
    c.sort(key=lambda s: (-s[0], s[3])); tried = 0
    for h, a, b, rr in c:
        tried += 1
        if own(a, b, h) == 0: return (h, a, b), rr, n0, tried
    return (T[0], T[3], T[4]), 0.0, n0, tried


def foot(G, lat0, lon0, r0, r1):
    """the middle height of the cells between r0 and r1 metres from a place, in bearings 135 to 225, where the ground slopes under 2 in 100;
       how many such cells, how many cells the sector holds, and the lowest of them"""
    la, lo, z = G.cells_near(lat0 - (r0 + r1) / 2 / 111000.0, lon0, r1)          # a square about a point to the south that holds the whole sector
    x, y = offset(lat0, lon0, la, lo); r = np.hypot(x, y); bear = np.degrees(np.arctan2(x, y)) % 360; dy, dx = cellsize(lat0)
    gy = np.zeros(z.shape); gx = np.zeros(z.shape)
    gy[3:-3, :] = (z[:-6, :] - z[6:, :]) / (6 * dy); gx[:, 3:-3] = (z[:, 6:] - z[:, :-6]) / (6 * dx)
    sl = np.hypot(gx, gy); inner = np.zeros(z.shape, bool); inner[3:-3, 3:-3] = True
    m = inner & (r >= r0) & (r <= r1) & (bear >= 135.0) & (bear <= 225.0); flat = m & (sl < 0.02)
    return (float(np.median(z[flat])) if flat.any() else None), int(flat.sum()), int(m.sum()), (float(np.min(z[m])) if m.any() else None)


def lowest_south(G, lat0, lon0, r1):
    """the lowest ground within r1 metres of a place in bearings 135 to 225 (the bottom of the face, the gorge's floor)"""
    la, lo, z = G.cells_near(lat0, lon0, r1); x, y = offset(lat0, lon0, la, lo); r = np.hypot(x, y); bear = np.degrees(np.arctan2(x, y)) % 360
    m = (r <= r1) & (r > 1.0) & (bear >= 135.0) & (bear <= 225.0)
    return float(np.min(z[m]))


def plain_at_horizon(G, lat0, lon0, rows, far):
    """the plain where the horizon is, taken as the foot is taken (a middle, not the bump that makes the horizon): the middle height of the
       ground along the southern plain bearings within 5 km either side of the horizon's middle distance, every 100 m"""
    d = np.arange(max(far - 5000.0, 1000.0), far + 5000.1, 100.0); zs = []
    for r in rows:
        if 150.0 <= r['az'] <= 210.0 and r['far'] > 30000.0 and r['ground'] < 260.0:
            la, lo = along(lat0, lon0, r['az'], d); z = G.height(la, lo); zs.append(z[~np.isnan(z)])
    return float(np.median(np.concatenate(zs))) if zs else None


def study(G, label, out):
    P = lambda *a: print(*a, file=out)
    P('== ' + label)
    S, fort, at = tops(G)
    P('the fort: WIKIDATA\'s point %.6f N, %.6f E; the model at the point %.1f m; the highest ground within 300 m of it (the fort\'s top) %.1f m (%.0f m away, bearing %.0f)' % (FORT[0], FORT[1], at, fort[0], fort[1], fort[2]))
    okfort = 400.0 <= fort[0] <= 500.0
    P('CHECK on the fort\'s point (highest ground within 300 m between 400 and 500 m): ' + ('passes' if okfort else 'FAILS: nothing is judged'))
    P('tops within 3 km of the fort\'s point that stand at least 10 m clear: %d' % len(S))
    P('  height  clear  metres from fort  bearing   lat        lon        west?  over the fort\'s top')
    west = lambda s: 225.0 <= s[2] <= 315.0
    for s in S[:60]: P('  %6.1f  %5.1f   %6.0f          %5.1f   %.5f  %.5f   %s   %+6.1f' % (s[0], s[5], s[1], s[2], s[3], s[4], 'west' if west(s) else '    ', s[0] - fort[0]))
    res = {'label': label, 'fort': {'at_point': at, 'top': fort, 'check': okfort}, 'tops': S[:80]}
    fit = sorted([s for s in S if west(s) and s[1] > 300.0 and s[5] >= CLEAR and s[0] - fort[0] >= OVER and s[1] <= 2000.0], key=lambda s: s[1])
    P('tops fit to be THE SUMMIT (between south-west and north-west of the fort, over 300 m and within 2 km of its point, at least %.0f m clear, at least %.0f m over the fort\'s top), nearest first: %d' % (CLEAR, OVER, len(fit)))
    for s in fit: P('  %6.1f m, %5.1f m clear, %5.0f m from the fort, bearing %5.1f' % (s[0], s[5], s[1], s[2]))
    res['fit'] = fit
    if not okfort or not fit:
        P('THE SUMMIT: ' + ('not judged: the check on the fort\'s point failed' if not okfort else 'none within 2 km: N1 FAILS and no other line is judged'))
        res['lines'] = {'N1': False} if okfort else {}
        return res
    T = fit[0]
    P('THE SUMMIT (the nearest of them): %.1f m above the sea, %.0f m from the fort\'s point on bearing %.0f (%.5f N, %.5f E), %.1f m clear' % T)
    g, Lg = lowest_between(G, (fort[3], fort[4]), (T[3], T[4]))
    P('the lowest ground on the straight line from the fort\'s top to THE SUMMIT (%.0f m long): %.1f m, that is %.1f m under the fort\'s top and %.1f m under THE SUMMIT' % (Lg, g, fort[0] - g, T[0] - g))
    E, moved, own0, tried = eye_place(G, T)
    if own0 == 0: P('the eye: on the top (from it no ground within a kilometre makes the horizon in any bearing from 150 to 210), %.1f m above the cell' % EYE)
    elif moved > 0: P('the eye: MOVED. From the top, ground within a kilometre makes the horizon in %d of the %d southern bearings. The eye stands %.0f m from the top on a cell of %.1f m (%.1f m under the top), the highest of %d tried from which none does' % (own0, len(SOUTH), moved, E[0], T[0] - E[0], tried))
    else: P('the eye: on the top, though from it ground within a kilometre makes the horizon in %d of the %d southern bearings: no cell within 300 m and 20 m of the top is free of that (%d tried)' % (own0, len(SOUTH), tried))
    rows = horizon(G, E[1], E[2], E[0] + EYE); so = southern(rows)
    P('the horizon from the eye, every 10 degrees: bearing; the dip in minutes with k = ' + ', '.join('%+.2f' % k for k in KS) + '; the horizon\'s distance in km and its ground in m (k = %+.2f)' % KSTD)
    for r in rows:
        if abs(r['az'] / 10 - round(r['az'] / 10)) < 1e-9:
            P('  %5.1f   ' % r['az'] + ' '.join('%6.2f' % r[kk(k)] for k in KS) + '   %6.1f km   %6.1f m%s' % (r['far'] / 1000, r['ground'], '' if r['reach'] >= DIST[-1] - 1 else '   (the tiles end at %.0f km)' % (r['reach'] / 1000)))
    P('the southern horizon (bearings 150 to 210, %d of them): a plain horizon (by k = %+.2f: over 30 km off, its ground under 260 m) in %d, that is %.1f of the 60 degrees' % (so['bearings'], KSTD, so['plain'], so['plain_degrees']))
    if so['plain']:
        P('  the middle distance of the plain horizon %.1f km; the middle height of the surface that makes it %.1f m' % (so['far'] / 1000, so['ground']))
        for k in KS: P('  k = %+.2f: the middle dip over the plain bearings %.2f minutes (least %.2f, most %.2f); over all the southern bearings %.2f' % (k, so[kk(k)], so['lo%+.2f' % k], so['hi%+.2f' % k], so[ka(k)]))
        sm = southern(horizon(G, E[1], E[2], E[0] + EYE, bearings=SOUTH, smooth=True))
        P('  beside, not judged: with each height on a ray replaced by the middle of the 21 about it (single trees and roofs taken out): plain in %.1f degrees; the middle dip %s with k = 0, %s with k = %+.2f' % (sm['plain_degrees'], 'none' if sm[kk(0.0)] is None else '%.2f' % sm[kk(0.0)], 'none' if sm[kk(KSTD)] is None else '%.2f' % sm[kk(KSTD)], KSTD))
        res['smoothed'] = sm
    else:
        for k in KS: P('  k = %+.2f: no plain bearing; the middle dip over all the southern bearings %.2f' % (k, so[ka(k)]))
    ft = {}
    for r0, r1 in ((3000.0, 8000.0), (2000.0, 4000.0), (5000.0, 10000.0)):
        f = foot(G, T[3], T[4], r0, r1); ft[(r0, r1)] = f; share = f[1] / f[2] if f[2] else 0.0
        P('the plain at the foot, %d to %d km south of THE SUMMIT: middle height of the level cells %s m; level (under 2 in 100) %d of %d cells, %.0f in 100%s; the lowest cell %.1f m' % (r0 / 1000, r1 / 1000, 'none' if f[0] is None else '%.1f' % f[0], f[1], f[2], 100 * share, '' if share >= 0.5 else ': NOT HALF LEVEL, the window does not count', f[3]))
    counts = lambda w: ft[w][0] is not None and ft[w][2] and ft[w][1] / ft[w][2] >= 0.5
    for r1 in (500.0, 1000.0, 2000.0):
        lw = lowest_south(G, T[3], T[4], r1); P('the lowest ground within %.1f km of THE SUMMIT between south-east and south-west (the bottom of its face): %.1f m, %.1f m under the top' % (r1 / 1000, lw, T[0] - lw))
    soF = southern(horizon(G, fort[3], fort[4], fort[0] + EYE, bearings=SOUTH))
    P('from the fort\'s top (eye %.1f m above it): plain horizon in %.1f of the 60 degrees; the middle dip over all the southern bearings with k = %+.2f: %.2f (from THE SUMMIT\'s eye, the same: %.2f)' % (EYE, soF['plain_degrees'], KSTD, soF[ka(KSTD)], so[ka(KSTD)]))
    L = {}
    L['N1'] = T[1] <= 1000.0
    L['N2'] = 520.0 <= T[0] <= 580.0
    L['N3'] = so['plain_degrees'] >= 40.0
    L['N4'] = so[kk(0.0)] is not None and 33.0 <= so[kk(0.0)] <= 38.0
    L['N5'] = so[kk(KSTD)] is not None and 32.0 <= so[kk(KSTD)] <= 36.0
    use = (3000.0, 8000.0) if counts((3000.0, 8000.0)) else ((5000.0, 10000.0) if counts((5000.0, 10000.0)) else None)
    if use is not None:
        f0 = ft[use][0]; Hf = T[0] - f0; cubit = Hf / HIS_H; Rkm = HIS_R * cubit / 1000
        P('THE SUMMIT above the plain at its foot (the window %d to %d km): %.1f m; the cubit %.4f m; his radius by that cubit %.0f km (%.1f in 100 %s 6,371)' % (use[0] / 1000, use[1] / 1000, Hf, cubit, Rkm, abs(Rkm / EARTH - 1) * 100, 'over' if Rkm > EARTH else 'under'))
        for w in ft:
            if counts(w): P('  by the window %d to %d km: %.1f m above the foot, the cubit %.4f m, his radius %.0f km' % (w[0] / 1000, w[1] / 1000, T[0] - ft[w][0], (T[0] - ft[w][0]) / HIS_H, HIS_R * (T[0] - ft[w][0]) / HIS_H / 1000))
        L['N6'] = 300.0 <= Hf <= 360.0; L['N7'] = abs(Rkm / EARTH - 1) <= 0.05
        ph = plain_at_horizon(G, E[1], E[2], rows, so['far']) if so['far'] else None
        if ph is not None:
            P('the plain where the horizon is (the middle height of the ground along the southern plain bearings within 5 km of %.1f km): %.1f m; less the plain at the foot: %+.1f m' % (so['far'] / 1000, ph, ph - f0))
            L['N8'] = abs(ph - f0) <= 15.0
        else:
            L['N8'] = False
        M = radii(E[1])[0]
        for k in KS:
            d = so[kk(k)]
            if d is not None:
                th = math.radians(d / 60); P('  what his method gives with the model\'s own figures (the eye above the foot, %.1f m, and the dip with k = %+.2f): %.0f km (a level globe of 6,354 km seen through such air would give %.0f)' % (E[0] + EYE - f0, k, (E[0] + EYE - f0) * math.cos(th) / (1 - math.cos(th)) / 1000, M / 1000 / (1 - k)))
        res['foot'] = {'window': use, 'height': f0, 'above': Hf, 'cubit': cubit, 'his_radius_km': Rkm, 'plain_at_horizon': ph}
    else:
        P('NO window of the foot is half level: N6, N7 and N8 are NOT JUDGED (the plain does not begin within 10 km by the rule)')
    L['N9'] = (so[ka(KSTD)] - soF[ka(KSTD)]) >= 3.0          # like with like: the middle dip over ALL the southern bearings at both places
    P('lines: ' + ', '.join('%s %s' % (k, 'holds' if v else 'FAILS') for k, v in L.items()) + ('' if use is not None else '; N6, N7, N8 not judged'))
    res.update({'summit': T, 'eye': E, 'eye_moved': moved, 'gorge': g, 'southern': so, 'fort_southern': soF, 'lines': L, 'feet': {'%d-%d' % (a / 1000, b / 1000): v for (a, b), v in ft.items()},
                'rows': [r for r in rows if abs(r['az'] - round(r['az'])) < 1e-9]})
    return res


# ---------------------------------------------------------------- made-up worlds
def cone(lat, lon, lat0, lon0, rise, base):
    """how far a cone lifts the ground: rise at its middle, nothing beyond base metres"""
    x, y = offset(lat0, lon0, lat, lon); r = np.hypot(x, y)
    return np.clip(1 - r / base, 0, None) * rise


def place(dist, bearing):
    """a place so many metres from the fort's point on a bearing"""
    M, N = radii(FORT[0]); b = math.radians(bearing)
    return FORT[0] + math.degrees(dist * math.cos(b) / M), FORT[1] + math.degrees(dist * math.sin(b) / (N * math.cos(math.radians(FORT[0]))))


def world(name):
    """made-up ground. Unless said the mountain stands 700 m from the fort on bearing 280, 550 m high, on a level plain at 210 m; the fort on a knoll of 455 m."""
    mlat, mlon = place(700.0, 280.0); snap = (round(mlat * 3600) / 3600.0, round(mlon * 3600) / 3600.0)
    def base(lat, lon, top=550.0, plain=210.0, tilt=0.0, ridge=0.0, mount=True, mplace=None, mbase=600.0, extra=None, fan=0.0, table=0.0, rough=None):
        x, y = offset(FORT[0], FORT[1], lat, lon)
        z = np.full(np.shape(lat), plain, dtype=np.float64) + tilt * (y / 1000.0)          # tilt: metres of fall for each kilometre to the south
        if fan: z = z + fan * np.clip(y + 7500.0, 0, 6000.0)                                  # a fan under the range: the ground rises to the north by `fan` from 7.5 km south of the fort to 1.5 km south of it
        if ridge: z = np.maximum(z, ridge * np.exp(-((y + 30000.0) / 1500.0) ** 2))         # a ridge 30 km south of the fort, running east and west
        lift = cone(lat, lon, FORT[0], FORT[1], 455.0 - plain, 400.0)                       # the cones stand ON the plain
        ml = mplace or (mlat, mlon)
        if mount:
            c = cone(lat, lon, ml[0], ml[1], top - plain, mbase)
            if table:                                                                       # a table: level across `table` metres, 6 m under the cone's point, its north rim 1 m higher
                xm, ym = offset(ml[0], ml[1], lat, lon); rm = np.hypot(xm, ym); lev = top - plain - 6.0
                c = np.where(rm <= table / 2, lev + 1.0 * (ym > table / 2 - 45.0), np.minimum(c, lev))
            lift = np.maximum(lift, c)
        if extra:
            for (d, b, t, bs) in extra: lift = np.maximum(lift, cone(lat, lon, *place(d, b), t - plain, bs))
        z = z + lift
        if rough is not None:
            far = np.hypot(x, y) > 3000.0; h = np.abs(np.sin(lat * 7919.0 * 3600) * 43758.5453 + np.cos(lon * 104729.0 * 3600) * 12543.31) % 1.0          # a made-up scatter, the same wherever asked
            z = z + far * (3.0 * h - 1.5) + far * (h > 0.98) * rough
        return z
    W = {
        'function': dict(f=lambda la, lo: base(la, lo, mplace=snap), tiles=False, say='a level plain at 210 m, a cone of 550 m west of the fort with its point on a cell\'s centre, the fort on a knoll of 455 m; the ground a function of place, NOT through the tiles'),
        'cone': dict(f=lambda la, lo: base(la, lo), tiles=True, say='a level plain at 210 m, a cone of 550 m west of the fort, the fort on a knoll of 455 m; through the tile reader (the made-up heights set at the cells\' centres), as are all the worlds below'),
        'tilt': dict(f=lambda la, lo: base(la, lo, tilt=0.4), tiles=True, say='the same, the plain falling 0.4 m in each kilometre to the south'),
        'ridge': dict(f=lambda la, lo: base(la, lo, ridge=420.0), tiles=True, say='the same level plain with a ridge of 420 m across the south, 30 km off'),
        'nothing': dict(f=lambda la, lo: base(la, lo, mount=False), tiles=True, say='no mountain west of the fort: the plain and the fort\'s knoll only'),
        'high': dict(f=lambda la, lo: base(la, lo, top=680.0), tiles=True, say='the mountain 680 m high'),
        # after the checker's read
        'spur': dict(f=lambda la, lo: base(la, lo, top=545.0, mplace=place(460.0, 275.0), mbase=260.0, extra=[(950.0, 300.0, 556.0, 420.0), (1500.0, 310.0, 640.0, 800.0), (700.0, 290.0, 500.0, 500.0)]), tiles=True,
                     say='a peak of 545 m 460 m west of the fort, and behind it a spur climbing north-west: a higher top of 556 m 950 m off, and higher ground still beyond'),
        'longridge': dict(f=lambda la, lo: base(la, lo, mplace=place(1160.0, 263.0), top=540.0, extra=[(390.0, 305.0, 449.0, 300.0)]), tiles=True,
                          say='the fort\'s ridge with a shoulder of 449 m 390 m off on bearing 305; the mountain 540 m high but 1,160 m off'),
        'table': dict(f=lambda la, lo: base(la, lo, table=300.0, mbase=700.0), tiles=True, say='the mountain a table 300 m across at 544 m with its highest ground (545 m) on the north rim'),
        'fan': dict(f=lambda la, lo: base(la, lo, fan=0.006), tiles=True, say='a fan under the range: the ground rises 0.6 in 100 to the north for 6 km (36 m), the mountain and the fort standing on it'),
        'rough': dict(f=lambda la, lo: base(la, lo, rough=12.0), tiles=True, say='the level world with every place beyond 3 km moved by up to 1.5 m and 2 in 100 of them lifted 12 m (trees, roofs)'),
        'low': dict(f=lambda la, lo: base(la, lo, top=485.0), tiles=True, say='the mountain only 30 m over the fort\'s top: no top is fit'),
    }
    return W[name], (mlat, mlon)


def expected_dip(H, k, az, lat):
    """a level globe: the dip from height H above it, by the closed form, on a sphere of the radius of curvature along the bearing"""
    R = radius_along(lat, az) / (1 - k)
    return math.degrees(math.acos(R / (R + H))) * 60


def two_d(eye, plain, tilt, k, lat):
    """the same horizon reckoned another way, in the plane of the meridian on a circle (no ellipsoid, no vectors): due south from an eye at height `eye`"""
    R = radius_along(lat, 180.0); s = DIST; z = plain - tilt * s / 1000.0          # falling to the south by tilt metres for each kilometre
    th = s / R; e = np.degrees(np.arctan2((R + z) * np.cos(th) - (R + eye), (R + z) * np.sin(th))) * 60
    d = np.sqrt(((R + z) * np.sin(th)) ** 2 + ((R + z) * np.cos(th) - (R + eye)) ** 2)
    return float(-(e + np.degrees(k * d / (2 * R)) * 60).max())


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'count':
        T = Tiles(fill=lambda la, lo: np.zeros(la.shape)); M, N = radii(FORT[0]); dy, dx = cellsize(FORT[0])
        print('tiles: %d, each 3600 by 3600, a cell\'s centre on the whole second (asserted from each tile\'s own tags)' % len(T.t))
        print('the fort\'s point %.6f N %.6f E; a cell there is %.1f m north to south and %.1f m east to west' % (FORT[0], FORT[1], dy, dx))
        print('radius of curvature there: along the meridian %.1f km, across it %.1f km' % (M / 1000, N / 1000))
        print('bearings %d (90 to 270 by quarters), %d of them southern; distances %d (10 m to 1 km by 10 m, then by 30 m to 150 km)' % (len(BEAR), len(SOUTH), len(DIST)))
        print('his figures: height %.6f cubits, radius %.4f cubits; exact trigonometry on his two figures %.0f cubits' % (HIS_H, HIS_R, HIS_H * math.cos(math.radians(34 / 60)) / (1 - math.cos(math.radians(34 / 60)))))
        return
    if mode == 'rehearse':
        name = sys.argv[2]; w, (mlat, mlon) = world(name)
        G = Tiles(fill=w['f']) if w['tiles'] else Smooth(w['f'])
        os.makedirs(HOME + 'scratch', exist_ok=True); out = open(HOME + 'scratch/rehearse-%s.out' % name, 'w')
        print('MADE-UP WORLD %s: %s' % (name, w['say']), file=out)
        res = study(G, 'made-up world ' + name, out)
        P = lambda *a: print(*a, file=out)
        P('-- what this world should give')
        E = res.get('eye'); due = lambda k: [r[kk(k)] for r in res['rows'] if r['az'] == 180.0][0]
        if name in ('function', 'cone', 'high', 'table', 'longridge') and E:
            P('  the eye stands at %.1f m (a cell\'s centre does not fall on a sharp top)' % (E[0] + EYE))
            for k in KS: P('  closed form on a level globe for the eye at %.1f m over a plain of 210: k = %+.2f dip %.2f; the other reckoning (a circle in the meridian) %.2f; the program, due south, %.2f' % (E[0] + EYE, k, expected_dip(E[0] + EYE - 210.0, k, 180.0, E[1]), two_d(E[0] + EYE, 210.0, 0.0, k, E[1]), due(k)))
        if name == 'tilt' and E:
            under = 210.0 + 0.4 * offset(FORT[0], FORT[1], E[1], E[2])[1] / 1000.0
            for k in KS: P('  the other reckoning (a circle in the meridian, due south, the plain %.2f m under the mountain and falling 0.4 m a kilometre): k = %+.2f dip %.2f; the program, due south, %.2f' % (under, k, two_d(E[0] + EYE, under, 0.4, k, E[1]), due(k)))
            P('  the plain 3 to 8 km south of the mountain should be near %.1f m; the plain at the horizon some 28 m under the mountain\'s' % (under - 0.4 * 5.5))
        if name == 'ridge': P('  the horizon due south is the ridge 30 km off, 420 m high: no plain horizon; N3, N4, N5 must fail')
        if name == 'nothing': P('  no top is fit: N1 must fail and no other line be judged')
        if name == 'low': P('  the mountain is 30 m over the fort\'s top: no top is fit, N1 fails, nothing else judged')
        if name == 'spur': P('  THE SUMMIT must be the peak 460 m off (its highest cell some 531 m), not the higher top 950 m off nor the ground beyond: the NEAREST fit top, as his word "adjacent" has it')
        if name == 'longridge': P('  the shoulder is not fit (under 50 m over the fort\'s top); THE SUMMIT is the mountain 1,160 m off; N1 FAILS (not within 1 km) and the other lines are judged')
        if name == 'table': P('  from the highest cell (north rim) the table hides the plain; the eye must move to the south rim, about a metre lower, and the lines hold')
        if name == 'fan': P('  the plain under the fan differs by window: the three windows should stand some 10 to 25 m apart; the plain beyond 7.5 km south is 210 m')
        if name == 'rough': P('  the horizon is made by the lifted places: the dip some 0.4 minute under the level world\'s 32.99 (k = +0.13); the figure beside, with single bumps taken out, should come back near it; the plain at the horizon near 210')
        out.close(); json.dump(res, open(HOME + 'scratch/rehearse-%s.json' % name, 'w'), indent=1)
        print(open(HOME + 'scratch/rehearse-%s.out' % name).read())
        return
    if mode == 'real':
        if not os.path.exists(HOME + 'sheet/SEALED-AT'): raise SystemExit('REFUSED: the sheet is not sealed')
        G = Tiles(); os.makedirs(HOME + 'after/out', exist_ok=True); out = open(HOME + 'after/out/wd.out', 'w')
        res = study(G, 'AFTER-LOOK: the real ground (Copernicus 30 m), the sealed rules unchanged, the fort at Wikidata\'s point', out); out.close()
        json.dump(res, open(HOME + 'after/out/wd.json', 'w'), indent=1)
        h = hashlib.sha256(open(HOME + 'after/out/wd.out', 'rb').read()).hexdigest()
        open(HOME + 'after/out/wd.log', 'w').write('wd.out sha256 %s\n' % h)
        print('written after/out/wd.out (fingerprint begins %s)' % h[:8])
        return
    raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
