#!/usr/bin/env python3
"""Hutton's pillars for Schiehallion (Phil. Trans. 1778, pp. 759-766) against today's elevation model.

usage: hutton.py count            what is typed: patches by table, how many carry a height; his sum of sines made again
                                  from his own heights by his own rule; NOTHING compared with the ground
       hutton.py rehearse SEED    a made-up set of tables: the heights read off today's model about two observatories
                                  put at places drawn from SEED (never at the published ones), turned a little, with
                                  an error added to every height, rounded and laid out by his rules; the same fit
                                  and sums as the real run; then held to what was put in
       hutton.py real             the real tables (refuses unless sheet/SEALED-AT exists)

His division (his pp. 750-758): about each observatory 20 rings 666 2/3 feet broad; each quadrant cut into 12 sectors
by lines whose angles with the meridian have sines 1/12, 2/12, ... 12/12; column j of a table is the sector j from the
meridian; the height of a pillar is the mean height of its patch above (or its depth below) the level of the
observatory, in feet; a patch cut by the level line stands in both tables, each part's mean lessened in the
proportion of the part to the whole patch (so altitude less depression is the mean height of the whole patch).
His rule: the sine of a pillar's elevation is a / sqrt(a^2 + r^2), r the radius to the middle of the ring; the
attraction along the meridian is (breadth of ring) x (1/12) x (sum of sines), northern altitudes and southern
depressions counted towards the hill for the southern observatory O, the contrary for the northern one P.

The ground: the Copernicus elevation model at 30 metres (one tile) where it reaches, at 90 metres beyond.
Places are reckoned on a flat sheet touching the Earth near the hill: x east and y north in metres from a fixed
origin, true north up (so the fitted turn of his meridian is against TRUE north, not grid north).
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, re, json, math, random
import numpy as np

HOME = os.path.expanduser('~/huttonmap/'); TYPED = os.path.expanduser('~/schehallien/data-mended/a1778/')
FT = 0.3048; B = 2000.0 / 3.0 * FT                      # breadth of a ring, metres
LAT0, LON0 = 56.6667, -4.1000                           # the origin of the flat sheet (near the summit; a round figure)
A_WGS, F_WGS = 6378137.0, 1 / 298.257223563; E2 = F_WGS * (2 - F_WGS)
_s = math.sin(math.radians(LAT0)); RM = A_WGS * (1 - E2) / (1 - E2 * _s * _s) ** 1.5; RN = A_WGS / math.sqrt(1 - E2 * _s * _s)
MX = RN * math.cos(math.radians(LAT0)) * math.pi / 180.0; MY = RM * math.pi / 180.0       # metres in a degree of longitude and of latitude at the origin
REARTH = 6371000.0
QUADS = ('NW', 'NE', 'SW', 'SE'); OBS = ('O', 'P')
L = []


def pr(s=''):
    print(s); L.append(s)


# ---------- places ----------
def to_xy(lat, lon):
    return (np.asarray(lon, float) - LON0) * MX, (np.asarray(lat, float) - LAT0) * MY


def to_latlon(x, y):
    return LAT0 + np.asarray(y, float) / MY, LON0 + np.asarray(x, float) / MX


def osgb_to_wgs(E, N):
    """a British national grid place (metres) to WGS84 latitude and longitude: the transverse Mercator of the Ordnance
    Survey (Airy 1830) inverted, then the seven-parameter shift to WGS84 (good to some five metres)"""
    a, b = 6377563.396, 6356256.909; F0 = 0.9996012717; la0, lo0 = math.radians(49.0), math.radians(-2.0); N0, E0 = -100000.0, 400000.0
    e2 = 1 - b * b / (a * a); n = (a - b) / (a + b); la = la0; M = 0.0
    def merid(la):
        return b * F0 * ((1 + n + 1.25 * n * n + 1.25 * n ** 3) * (la - la0) - (3 * n + 3 * n * n + 21 / 8 * n ** 3) * math.sin(la - la0) * math.cos(la + la0)
                         + (15 / 8 * n * n + 15 / 8 * n ** 3) * math.sin(2 * (la - la0)) * math.cos(2 * (la + la0)) - 35 / 24 * n ** 3 * math.sin(3 * (la - la0)) * math.cos(3 * (la + la0)))
    while True:
        la = (N - N0 - M) / (a * F0) + la; M = merid(la)
        if abs(N - N0 - M) < 1e-5:
            break
    s, c, t = math.sin(la), math.cos(la), math.tan(la)
    nu = a * F0 / math.sqrt(1 - e2 * s * s); rho = a * F0 * (1 - e2) / (1 - e2 * s * s) ** 1.5; eta2 = nu / rho - 1
    VII = t / (2 * rho * nu); VIII = t / (24 * rho * nu ** 3) * (5 + 3 * t * t + eta2 - 9 * t * t * eta2); IX = t / (720 * rho * nu ** 5) * (61 + 90 * t * t + 45 * t ** 4)
    X = 1 / (c * nu); XI = 1 / (c * 6 * nu ** 3) * (nu / rho + 2 * t * t); XII = 1 / (c * 120 * nu ** 5) * (5 + 28 * t * t + 24 * t ** 4); XIIA = 1 / (c * 5040 * nu ** 7) * (61 + 662 * t * t + 1320 * t ** 4 + 720 * t ** 6)
    dE = E - E0; la_o = la - VII * dE ** 2 + VIII * dE ** 4 - IX * dE ** 6; lo_o = lo0 + X * dE - XI * dE ** 3 + XII * dE ** 5 - XIIA * dE ** 7
    # to Cartesian on Airy, shifted, back to WGS84
    nu = a / math.sqrt(1 - e2 * math.sin(la_o) ** 2); x = nu * math.cos(la_o) * math.cos(lo_o); y = nu * math.cos(la_o) * math.sin(lo_o); z = (1 - e2) * nu * math.sin(la_o)
    tx, ty, tz, sc = 446.448, -125.157, 542.060, -20.4894e-6; rx, ry, rz = (math.radians(v / 3600.0) for v in (0.1502, 0.2470, 0.8421))
    x2 = tx + (1 + sc) * x - rz * y + ry * z; y2 = ty + rz * x + (1 + sc) * y - rx * z; z2 = tz - ry * x + rx * y + (1 + sc) * z
    p = math.hypot(x2, y2); la = math.atan2(z2, p * (1 - E2))
    for _ in range(10):
        nu = A_WGS / math.sqrt(1 - E2 * math.sin(la) ** 2); la = math.atan2(z2 + E2 * nu * math.sin(la), p)
    return math.degrees(la), math.degrees(math.atan2(y2, x2))


SGT = {'O': (272000.0, 754120.0), 'P': (272100.0, 755450.0)}       # the Scottish Geology Trust's page: NN72005412 (725 m) and NN72105545 (635 m)


def sgt_xy(o):
    la, lo = osgb_to_wgs(*SGT[o]); x, y = to_xy(la, lo)
    return float(x), float(y)


# ---------- the ground ----------
class Ground:
    def __init__(self):
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(HOME + 'dem/N56W005-30m.tif'); tp = im.tag_v2[33922]; gk = im.tag_v2[34735]
        assert tuple(tp[:2]) == (0.0, 0.0) and abs(tp[3] + 5.0) < 1e-12 and abs(tp[4] - 57.0) < 1e-12 and 1025 in gk[4::4] and gk[4 + 4 * list(gk[4::4]).index(1025) + 3] == 2, 'the tile is not laid as the reader takes it'
        self.fine = np.array(im, dtype=np.float32); self.t = {}; self.Image = Image

    def smoothed(self, metres):
        """a copy whose 30 m tile is averaged over a square of that many metres (the big shape of the ground only)"""
        import copy
        g = copy.copy(self); a = self.fine.astype(np.float64); nr = max(1, int(round(metres / 30.9 / 2))); nc = max(1, int(round(metres / 25.6 / 2)))
        c = np.cumsum(np.cumsum(np.pad(a, ((nr + 1, nr), (nc + 1, nc)), mode='edge'), axis=0), axis=1)
        H, W = a.shape; g.fine = ((c[2 * nr + 1:2 * nr + 1 + H, 2 * nc + 1:2 * nc + 1 + W] - c[:H, 2 * nc + 1:2 * nc + 1 + W] - c[2 * nr + 1:2 * nr + 1 + H, :W] + c[:H, :W]) / ((2 * nr + 1) * (2 * nc + 1))).astype(np.float32)
        return g

    def tile90(self, la, lo):
        k = (la, lo)
        if k not in self.t:
            p = os.path.expanduser('~/orient/dem/tiles/Copernicus_DSM_COG_30_%s%02d_00_%s%03d_00_DEM.tif' % ('N' if la >= 0 else 'S', abs(la), 'E' if lo >= 0 else 'W', abs(lo)))
            if not os.path.exists(p):
                raise SystemExit('STOPPED: no 90 m tile ' + p)
            self.t[k] = np.array(self.Image.open(p), dtype=np.float32)
        return self.t[k]

    @staticmethod
    def _bil(a, fi, fj):
        # the tiles' own tags say "a pixel is a point" with the first centre on the whole degree: the centre of cell (i, j) is at row i, column j
        H, W = a.shape; i0 = np.clip(np.floor(fi).astype(int), 0, H - 2); j0 = np.clip(np.floor(fj).astype(int), 0, W - 2)
        wi = np.clip(fi - i0, 0, 1); wj = np.clip(fj - j0, 0, 1)
        return a[i0, j0] * (1 - wi) * (1 - wj) + a[i0, j0 + 1] * (1 - wi) * wj + a[i0 + 1, j0] * wi * (1 - wj) + a[i0 + 1, j0 + 1] * wi * wj

    def height(self, x, y):
        """heights in metres at places of the flat sheet (cell centres weighed four at a time)"""
        lat, lon = to_latlon(x, y); out = np.zeros(lat.shape); la = np.floor(lat).astype(int); lo = np.floor(lon).astype(int)
        fine = (la == 56) & (lo == -5)
        if fine.any():
            H, W = self.fine.shape; out[fine] = self._bil(self.fine, (57 - lat[fine]) * H, (lon[fine] + 5) * W)
        rest = ~fine
        if rest.any():
            key = la * 1000 + lo
            for k in np.unique(key[rest]):
                m = rest & (key == k); a = self.tile90(int(la[m].flat[0]), int(lo[m].flat[0])); H, W = a.shape
                out[m] = self._bil(a, (la[m] + 1 - lat[m]) * H, (lon[m] - lo[m]) * W)
        return out


# ---------- his tables ----------
def read_tables(folder=TYPED):
    """-> alt[o][q] and dep[o][q]: arrays 20 x 12 of feet (nan where the cell is empty), and the printed radii"""
    alt = {o: {q: np.full((20, 12), np.nan) for q in QUADS} for o in OBS}; dep = {o: {q: np.full((20, 12), np.nan) for q in QUADS} for o in OBS}; seen = []
    for n in range(1, 17):
        lines = open(folder + 'alt-%02d.txt' % n, encoding='utf-8').read().split('\n'); title = [l for l in lines if l.startswith('TITLE')][0]
        m = re.match(r'TITLE (Altitudes above|Depressions below) ([OoPp0]) in the ([NS])\.([WE])\. (?:quarter|quadrant)', title); assert m, title
        o = 'P' if m.group(2) in 'Pp' else 'O'; q = m.group(3) + m.group(4); T = alt if m.group(1).startswith('Alt') else dep; seen.append((n, o, q, m.group(1)[:3]))
        for l in lines:
            if l.startswith('R '):
                w = [x.strip() for x in l.split('|')]; k = int(w[0].split()[1]); cells = w[1].split(); assert len(cells) == 12, (n, l)
                for j, c in enumerate(cells):
                    if c != '-':
                        c = c.split('*')[0] if '*' in c else c
                        T[o][q][k - 1, j] = float(c)
    assert sorted((o, q, a) for _, o, q, a in seen) == sorted((o, q, a) for o in OBS for q in QUADS for a in ('Alt', 'Dep')), seen
    return alt, dep, seen


def his_sum(alt, dep):
    """the sum of sines by his rule from the heights of his tables, signed as his gathering signs them"""
    r = (np.arange(20) + 0.5)[:, None] * 2000.0 / 3.0; tot = {}
    for o in OBS:
        t = 0.0
        for q in QUADS:
            a = np.nan_to_num(alt[o][q]); d = np.nan_to_num(dep[o][q]); sa = (a / np.sqrt(a * a + r * r)).sum(); sd = (d / np.sqrt(d * d + r * r)).sum()
            north = q[0] == 'N'; toward = (north if o == 'O' else not north)       # altitudes on the hill's side pull towards it
            t += (sa if toward else -sa) + (-sd if toward else sd)
        tot[o] = t
    return tot


# ---------- his patches laid on the ground ----------
def patch_points(nr=4, arc=60.0):
    """sample points of every patch about an observatory at the origin, his meridian up: arrays (quad, ring, sector, x, y, weight)"""
    Q = []; K = []; J = []; X = []; Y = []; Wt = []
    for qi, q in enumerate(QUADS):
        sy = 1.0 if q[0] == 'N' else -1.0; sx = -1.0 if q[1] == 'W' else 1.0
        for k in range(20):
            rr = (k + (np.arange(nr) + 0.5) / nr) * B
            for j in range(12):
                a0, a1 = math.asin(j / 12.0), math.asin((j + 1) / 12.0); na = max(3, int(math.ceil((a1 - a0) * (k + 0.5) * B / arc)))
                aa = a0 + (np.arange(na) + 0.5) / na * (a1 - a0)
                R_, A_ = np.meshgrid(rr, aa, indexing='ij'); w = R_ / R_.sum()
                Q.append(np.full(R_.size, qi)); K.append(np.full(R_.size, k)); J.append(np.full(R_.size, j))
                X.append((sx * R_ * np.sin(A_)).ravel()); Y.append((sy * R_ * np.cos(A_)).ravel()); Wt.append(w.ravel())
    return tuple(np.concatenate(v) for v in (Q, K, J, X, Y, Wt))


def patch_means(G, P, x0, y0, turn_deg):
    """the model's mean height (metres) of each patch, and the mean of the parts above and below a level to be given later:
    returns the heights at the sample points and the index of each point's patch"""
    Q, K, J, X, Y, Wt = P; t = math.radians(turn_deg); c, s = math.cos(t), math.sin(t)
    x = x0 + X * c + Y * s; y = y0 - X * s + Y * c          # his meridian turned clockwise by turn_deg from true north
    return G.height(x, y), (Q * 20 + K) * 12 + J


def means_from(h, idx, Wt, level):
    """for a level (metres): each patch's mean height above the level, and the altitude and depression parts by his rule"""
    d = h - level; m = np.bincount(idx, weights=Wt * d, minlength=960); up = np.bincount(idx, weights=Wt * np.maximum(d, 0), minlength=960); dn = np.bincount(idx, weights=Wt * np.maximum(-d, 0), minlength=960)
    return m.reshape(4, 20, 12), up.reshape(4, 20, 12), dn.reshape(4, 20, 12)


def his_signed(alt, dep, o):
    """his mean height of each patch in metres (altitude less depression), nan where neither table has the patch"""
    out = np.full((4, 20, 12), np.nan)
    for qi, q in enumerate(QUADS):
        a, d = alt[o][q], dep[o][q]; has = ~np.isnan(a) | ~np.isnan(d)
        v = np.nan_to_num(a) - np.nan_to_num(d); v[~has] = np.nan; out[qi] = v * FT
    return out


CAP = 300.0 * FT


def loss(G, P, hs, x0, y0, turn):
    """how ill his heights fit the ground about a place: the mean of |his - the model's| over his patches, each capped at 300 feet,
    with the level set at the middle value of the differences"""
    h, idx = patch_means(G, P, x0, y0, turn); m = np.bincount(idx, weights=P[5] * h, minlength=960).reshape(4, 20, 12)
    ok = ~np.isnan(hs); d = m[ok] - hs[ok]; lev = float(np.median(d))
    return float(np.minimum(np.abs(d - lev), CAP).mean()), lev


def fit(G, hs, centre, quiet=False):
    """the place, the turn and the level about which his heights fit the ground best. A search fixed beforehand:
    every 50 m over a square of 3 km about the centre with no turn; then every 10 m within 100 m of the best with turns of
    -4 to +4 degrees by quarter degrees; then every 2 m within 20 m with turns by tenths within half a degree.
    A fit that ends within 100 m of the square's border, or with the turn at 4 degrees or beyond, is NOT FOUND."""
    Pc = patch_points(nr=2, arc=150.0); Pf = patch_points(nr=4, arc=60.0)
    best = (1e9, None)
    grid = {}
    for dx in np.arange(-1500, 1501, 50.0):
        for dy in np.arange(-1500, 1501, 50.0):
            l, lev = loss(G, Pc, hs, centre[0] + dx, centre[1] + dy, 0.0); grid[(dx, dy)] = l
            if l < best[0]:
                best = (l, (centre[0] + dx, centre[1] + dy, 0.0, lev))
    coarse = best
    second = sorted(v for (dx, dy), v in grid.items() if math.hypot(centre[0] + dx - best[1][0], centre[1] + dy - best[1][1]) > 300.0)[0]
    for step, span, turns in ((10.0, 100.0, np.arange(-4, 4.01, 0.25)), (2.0, 20.0, None)):
        bx, by, bt = best[1][0], best[1][1], best[1][2]
        if turns is None:
            turns = bt + np.arange(-0.5, 0.501, 0.1)
        for dx in np.arange(-span, span + 0.01, step):
            for dy in np.arange(-span, span + 0.01, step):
                for t in turns:
                    l, lev = loss(G, Pf if step < 5 else Pc, hs, bx + dx, by + dy, float(t))
                    if l < best[0] or best[1] is None:
                        best = (l, (bx + dx, by + dy, float(t), lev))
        if step >= 5:                                   # the fine sampling's own figure at the best place so far
            best = (loss(G, Pf, hs, *best[1][:3])[0], best[1])
    x0, y0, turn, _ = best[1]; l, lev = loss(G, Pf, hs, x0, y0, turn)
    # the sharpness, with the fitted turn: the least misfit of the first search's places more than 300 m from the fitted place, over the misfit at the fitted place (the same coarse samples)
    base = loss(G, Pc, hs, x0, y0, turn)[0]; far = 1e9
    for dx in np.arange(-1500, 1501, 50.0):
        for dy in np.arange(-1500, 1501, 50.0):
            if math.hypot(centre[0] + dx - x0, centre[1] + dy - y0) > 300.0:
                far = min(far, loss(G, Pc, hs, centre[0] + dx, centre[1] + dy, turn)[0])
    edge = max(abs(x0 - centre[0]), abs(y0 - centre[1])) > 1400.0; limit = abs(turn) >= 4.0
    return dict(x=x0, y=y0, turn=turn, level=lev, loss=l, coarse_loss=coarse[0], coarse_xy=coarse[1][:2], second=second, sharp=far / base, edge=bool(edge), limit=bool(limit), found=not (edge or limit))


def refit_near(G, hs, x0, y0, turn):
    """the fit's last two stages again from a given place (every 10 m within 60 m, turns by half degrees within 2; then every 2 m within 12 m, turns by tenths)"""
    Pc = patch_points(nr=2, arc=150.0); Pf = patch_points(nr=4, arc=60.0); best = (1e9, (x0, y0, turn, 0.0))
    for step, span, tt, P in ((10.0, 60.0, turn + np.arange(-2, 2.01, 0.25), Pc), (2.0, 20.0, None, Pf)):
        bx, by, bt = best[1][0], best[1][1], best[1][2]; tt = bt + np.arange(-0.5, 0.501, 0.1) if tt is None else tt; best = (1e9, best[1])
        for dx in np.arange(-span, span + 0.01, step):
            for dy in np.arange(-span, span + 0.01, step):
                for t in tt:
                    l, lev = loss(G, P, hs, bx + dx, by + dy, float(t))
                    if l < best[0]:
                        best = (l, (bx + dx, by + dy, float(t), lev))
    return best[1]


# ---------- the attraction ----------
def sines_from_ground(G, x0, y0, turn, level, o, filled):
    """his rule laid on the model's heights in his patches: the signed sum of sines for one observatory over the patches his
    tables fill (filled: 4 x 20 x 12 of true and false), and over the patches they leave blank"""
    P = patch_points(nr=4, arc=60.0); h, idx = patch_means(G, P, x0, y0, turn); m, up, dn = means_from(h, idx, P[5], level)
    r = ((np.arange(20) + 0.5) * B)[:, None]; tot = [0.0, 0.0]
    for qi, q in enumerate(QUADS):
        sg = (up[qi] / np.sqrt(up[qi] ** 2 + r ** 2)) - (dn[qi] / np.sqrt(dn[qi] ** 2 + r ** 2))
        north = q[0] == 'N'; toward = (north if o == 'O' else not north); sg = sg if toward else -sg
        tot[0] += float(sg[filled[qi]].sum()); tot[1] += float(sg[~filled[qi]].sum())
    return tot


def fine_sum(G, x0, y0, turn, level, o, rmax):
    """the same quantity by fine steps and no pillars: the integral over distance and bearing of cos(bearing) x sine of
    elevation, in his unit (divided by the breadth of a ring over 12), out to rmax metres; the Earth's curve allowed for"""
    edges = [0.0]
    while edges[-1] < rmax:
        d = edges[-1]; edges.append(min(rmax, d + (5.0 if d < 100 else 10.0 if d < 500 else 25.0 if d < 2000 else 50.0 if d < 5000 else 150.0 if d < 15000 else 400.0)))
    edges = np.array(edges); dm = 0.5 * (edges[1:] + edges[:-1]); dd = edges[1:] - edges[:-1]
    nb = 720; be = (np.arange(nb) + 0.5) * 2 * math.pi / nb; t = math.radians(turn)
    D, Bq = np.meshgrid(dm, be, indexing='ij'); x = x0 + D * np.sin(Bq + t); y = y0 + D * np.cos(Bq + t)
    h = G.height(x, y) - level - D * D / (2 * REARTH); s = h / np.sqrt(h * h + D * D)
    towards = np.cos(Bq) * (1.0 if o == 'O' else -1.0)
    return float((s * towards * dd[:, None]).sum() * (2 * math.pi / nb) / (B / 12.0))


RHO = 2700.0; GNEWT = 6.674e-11; GRAV = 9.816; RHO_EARTH_TRUE = 5514.0


def seconds_for(total, rho=RHO):
    """the sum of the two deflections in seconds of arc that a sum of sines (his unit, both observatories) gives for rock of density rho"""
    return GNEWT * rho / GRAV * total * (B / 12.0) * 206264.806


def earth_density(total, observed, rho=RHO):
    """the Earth's mean density that makes a hill of density rho pull the plumb lines by the observed seconds"""
    hill_if_earth = total * (B / 12.0) / (4.0 / 3.0 * math.pi * REARTH)       # the hill's pull over the Earth's, were both of one density (radians)
    return rho * hill_if_earth * 206264.806 / observed


# ---------- modes ----------
def count(alt, dep, seen):
    pr('tables read: %d' % len(seen)); n_alt = n_dep = both = neither = 0
    for o in OBS:
        for q in QUADS:
            a, d = ~np.isnan(alt[o][q]), ~np.isnan(dep[o][q]); n_alt += int(a.sum()); n_dep += int(d.sum()); both += int((a & d).sum()); neither += int((~a & ~d).sum())
            pr('   %s %s: altitudes %3d, depressions %3d, in both %2d, in neither %3d; outermost ring with a height %d' % (o, q, a.sum(), d.sum(), (a & d).sum(), (~a & ~d).sum(), int(np.max(np.where((a | d).any(axis=1))[0]) + 1)))
    pr('heights printed: %d altitudes and %d depressions, %d in all; patches with a height in both tables %d; patches with none %d of %d' % (n_alt, n_dep, n_alt + n_dep, both, neither, 2 * 960))
    t = his_sum(alt, dep); pr('his sum of sines made again from his heights by his rule: O %.3f, P %.3f, both %.3f (his gathering prints 69.967, 88.644 and 158.611; my replay of his tables gave 158.036)' % (t['O'], t['P'], t['O'] + t['P']))
    return dict(n_alt=n_alt, n_dep=n_dep, both=both, neither=neither, sum=t)


def study(G, alt, dep, tag, truth=None):
    J = {}; centre = (0.5 * (sgt_xy('O')[0] + sgt_xy('P')[0]), 0.5 * (sgt_xy('O')[1] + sgt_xy('P')[1]))
    pr('the square searched: 3 km on a side about the point midway between the two published places (x %.0f, y %.0f on the flat sheet)' % centre)
    F = {}
    for o in OBS:
        hs = his_signed(alt, dep, o); f = fit(G, hs, centre); F[o] = f
        la, lo = to_latlon(f['x'], f['y']); sx, sy = sgt_xy(o)
        h, idx = patch_means(G, patch_points(), f['x'], f['y'], f['turn']); m, up, dn = means_from(h, idx, patch_points()[5], f['level'])
        ok = ~np.isnan(hs); d = (hs[ok] - m[ok]) / FT; a_ = np.abs(d); mine = m[ok] / FT; his = hs[ok] / FT
        corr = float(np.corrcoef(his, mine)[0, 1]); slope = float(np.polyfit(mine, his, 1)[0])
        gh = float(G.height(np.array([f['x']]), np.array([f['y']]))[0])
        pr(''); pr('== observatory %s (%s)' % (o, 'southern' if o == 'O' else 'northern'))
        pr('fitted place: x %.0f m, y %.0f m on the flat sheet = latitude %.5f, longitude %.5f; from the published place %.0f m east and %.0f m north (%.0f m away)' % (f['x'], f['y'], la, lo, f['x'] - sx, f['y'] - sy, math.hypot(f['x'] - sx, f['y'] - sy)))
        pr('his meridian turned %+.1f degrees (clockwise) from true north; the level of the observatory %.0f m by the fit, the ground there %.0f m by the model' % (f['turn'], f['level'], gh))
        pr('misfit at the best place %.1f feet (mean of |his - the model|, capped at 300); the best of the first search %.1f; the best of the first search more than 300 m away %.1f' % (f['loss'] / FT, f['coarse_loss'] / FT, f['second'] / FT))
        pr('sharpness (the least misfit more than 300 m from the fitted place, over the misfit there, both at the fitted turn): %.2f' % f['sharp'])
        pr('the fitted level less the model\'s ground at the fitted place: %+.0f m' % (f['level'] - gh))
        if not f['found']:
            pr('NOT FOUND: the fit ended %s; no line of this observatory is judged by it' % ('within 100 m of the border of the square' if f['edge'] else 'with the turn at its limit'))
        pr('his heights against the model\'s over %d patches: middle |difference| %.0f feet; within 10 feet %d, within 50 feet %d; mean difference (his less the model) %+.0f feet; root mean square %.0f; correlation %.3f; his rise for each foot of the model\'s %.2f'
           % (int(ok.sum()), float(np.median(a_)), int((a_ <= 10).sum()), int((a_ <= 50).sum()), float(d.mean()), float(np.sqrt((d * d).mean())), corr, slope))
        # the span of the fitted place: each quarter of his tables left out in turn, and each half of the rings
        spans = []
        for name, mask in [('without the %s quarter' % q, np.array([i != qi for i in range(4)])[:, None, None] & np.ones((4, 20, 12), bool)) for qi, q in enumerate(QUADS)] + [('rings 1 to 10 only', (np.arange(20) < 10)[None, :, None] & np.ones((4, 20, 12), bool)), ('rings 11 to 20 only', (np.arange(20) >= 10)[None, :, None] & np.ones((4, 20, 12), bool))]:
            h2 = np.where(mask, hs, np.nan)
            if (~np.isnan(h2)).sum() < 100:
                continue
            x2, y2, t2, l2 = refit_near(G, h2, f['x'], f['y'], f['turn']); spans.append((name, x2 - f['x'], y2 - f['y'], t2))
        pr('   the fitted place with part of his tables left out (metres east and north of the full fit; turn): ' + '; '.join('%s %+.0f %+.0f (%+.1f)' % sp for sp in spans))
        pr('   so the place holds within %.0f m whichever part is left out' % max(math.hypot(sp[1], sp[2]) for sp in spans))
        # the published place with no fit of place or turn (the level alone set)
        lp, levp = loss(G, patch_points(), hs, sx, sy, 0.0); hp, idxp = patch_means(G, patch_points(), sx, sy, 0.0); mp = np.bincount(idxp, weights=patch_points()[5] * hp, minlength=960).reshape(4, 20, 12)
        dpub = (hs[ok] - (mp[ok] - levp)) / FT
        pr('   at the published place, no turn, the level alone fitted (%.0f m; the ground there %.0f m by the model): misfit %.1f feet; middle |difference| %.0f feet' % (levp, float(G.height(np.array([sx]), np.array([sy]))[0]), lp / FT, float(np.median(np.abs(dpub)))))
        byring = [(k + 1, int(ok[:, k, :].sum()), float(np.median(np.abs((hs[:, k, :][ok[:, k, :]] - m[:, k, :][ok[:, k, :]]) / FT))) if ok[:, k, :].any() else float('nan')) for k in range(20)]
        pr('   middle |difference| by ring (feet): ' + ' '.join('%d:%.0f' % (k, v) for k, n, v in byring if n))
        J[o] = dict(fit=f, lat=float(la), lon=float(lo), east_of_sgt=f['x'] - sx, north_of_sgt=f['y'] - sy, away=math.hypot(f['x'] - sx, f['y'] - sy), ground=gh, n=int(ok.sum()), med=float(np.median(a_)), within10=int((a_ <= 10).sum()), within50=int((a_ <= 50).sum()),
                    mean=float(d.mean()), rms=float(np.sqrt((d * d).mean())), corr=corr, slope=slope, byring=byring, spans=spans, span=max(math.hypot(sp[1], sp[2]) for sp in spans), pub=dict(level=levp, loss=lp, med=float(np.median(np.abs(dpub)))),
                    sharp=f['sharp'], found=f['found'], level_less_ground=f['level'] - gh, med_in=float(np.median(np.abs((hs[:, :10, :][ok[:, :10, :]] - m[:, :10, :][ok[:, :10, :]]) / FT))), med_out=float(np.median(np.abs((hs[:, 10:, :][ok[:, 10:, :]] - m[:, 10:, :][ok[:, 10:, :]]) / FT))), absd=[float(v) for v in a_])
    allabs = sorted(J['O']['absd'] + J['P']['absd']); J['pooled_med'] = allabs[len(allabs) // 2]
    dy = F['P']['y'] - F['O']['y']
    pr(''); pr('== the two together')
    pr('all his %d patches together: middle |difference| %.0f feet; within 10 feet %d; within 5 feet %d' % (len(allabs), J['pooled_med'], sum(v <= 10 for v in allabs), sum(v <= 5 for v in allabs)))
    pr('the fitted northern observatory lies %.0f m north of the fitted southern one (Maskelyne: 4364.4 feet = %.1f m between the parallels) and %.0f m east of it' % (dy, 4364.4 * FT, F['P']['x'] - F['O']['x']))
    J['parallels'] = dy
    hs_tot = his_sum(alt, dep); S = {}
    filled = {o: ~np.isnan(his_signed(alt, dep, o)) for o in OBS}
    ground = lambda x, y: float(G.height(np.array([x]), np.array([y]))[0])
    # at the fitted places: his rule in his own patches takes HIS meridian (the fitted turn) and HIS level (the fitted one);
    # the fine sums take the TRUE meridian and the model's ground at the place, as the plumb line would
    for name, place in (('at the fitted places', lambda o: (F[o]['x'], F[o]['y'], F[o]['turn'], F[o]['level'])), ('at the published places', lambda o: (sgt_xy(o)[0], sgt_xy(o)[1], 0.0, ground(*sgt_xy(o))))):
        S[name] = {}
        for o in OBS:
            x0, y0, tn, lev = place(o); g0 = ground(x0, y0); rl = sines_from_ground(G, x0, y0, tn, lev, o, filled[o])
            S[name][o] = dict(rule=rl[0], rule_blank=rl[1], fine20=fine_sum(G, x0, y0, 0.0, g0, o, 20 * B), fine10km=fine_sum(G, x0, y0, 0.0, g0, o, 10000.0), fine25km=fine_sum(G, x0, y0, 0.0, g0, o, 25000.0), fine50km=fine_sum(G, x0, y0, 0.0, g0, o, 50000.0))
    s = S['at the fitted places']; tot = lambda k, s_=None: (s_ or s)['O'][k] + (s_ or s)['P'][k]; his = hs_tot['O'] + hs_tot['P']
    pr('the sum of sines (his unit; southern + northern observatory), at the fitted places:')
    pr('   from his heights by his rule (the %d patches his tables fill):        %.3f + %.3f = %.3f' % (int(filled['O'].sum() + filled['P'].sum()), hs_tot['O'], hs_tot['P'], his))
    pr('   the model\'s heights in the same patches, his rule, his meridian and level: %.3f + %.3f = %.3f   (%+.1f in a hundred against his)' % (s['O']['rule'], s['P']['rule'], tot('rule'), 100 * (tot('rule') / his - 1)))
    pr('   the model in the %d patches he left blank, his rule:                       %.3f + %.3f = %.3f' % (int((~filled['O']).sum() + (~filled['P']).sum()), s['O']['rule_blank'], s['P']['rule_blank'], tot('rule_blank')))
    pr('   the model by fine steps, true meridian, the ground\'s level, to his 20 rings: %.3f + %.3f = %.3f   (%+.1f in a hundred against his rule on the model over all his rings)' % (s['O']['fine20'], s['P']['fine20'], tot('fine20'), 100 * (tot('fine20') / (tot('rule') + tot('rule_blank')) - 1)))
    for k, nm in (('fine10km', 'out to 10 km'), ('fine25km', 'out to 25 km'), ('fine50km', 'out to 50 km')):
        pr('   the model by fine steps, %s:              %.3f + %.3f = %.3f   (%+.1f in a hundred against his 20 rings)' % (nm, s['O'][k], s['P'][k], tot(k), 100 * (tot(k) / tot('fine20') - 1)))
    sp_ = S['at the published places']
    pr('   beside, at the published places (true meridian; the level of each the model\'s ground there): his rule in the patches he filled %.3f, in his blank ones %.3f; fine steps to his 20 rings %.3f; to 50 km %.3f'
       % (tot('rule', sp_), tot('rule_blank', sp_), tot('fine20', sp_), tot('fine50km', sp_)))
    J['sums'] = dict(his=hs_tot, model=s, published=sp_)
    pr('for rock of %.0f kg to the cubic metre the two plumb lines would be drawn together by: his heights %.2f"; the model in his rings %.2f"; the model out to 50 km %.2f"; at the published places out to 50 km %.2f" (Maskelyne observed 11.6")'
       % (RHO, seconds_for(his), seconds_for(tot('fine20')), seconds_for(tot('fine50km')), seconds_for(tot('fine50km', sp_))))
    pr('the Earth\'s mean density that 11.6" then asks for: by his heights %.2f; by the model in his rings %.2f; by the model out to 50 km %.2f; at the published places out to 50 km %.2f times water (today\'s figure 5.51)'
       % (earth_density(his, 11.6) / 1000, earth_density(tot('fine20'), 11.6) / 1000, earth_density(tot('fine50km'), 11.6) / 1000, earth_density(tot('fine50km', sp_), 11.6) / 1000))
    J['seconds'] = dict(his=seconds_for(his), fine20=seconds_for(tot('fine20')), fine50=seconds_for(tot('fine50km')), pub50=seconds_for(tot('fine50km', sp_)))
    J['density'] = dict(his=earth_density(his, 11.6), fine20=earth_density(tot('fine20'), 11.6), fine50=earth_density(tot('fine50km'), 11.6), pub50=earth_density(tot('fine50km', sp_), 11.6))
    if truth is not None:
        J['truth'] = truth
    json.dump(J, open(HOME + 'out/' + tag + '.json', 'w'), indent=1, default=float)
    open(HOME + 'out/' + tag + '.out', 'w').write('\n'.join(L) + '\n')
    return J


def made_up(G, seed, noise_ft=40.0, scale=1.0, flat=1.0, scramble=False, far=0.0, tilt=0.0, smooth=0.0):
    """tables read off the model about two places drawn from the seed (150 to 600 m from the published ones), his meridian turned
    by up to 2 degrees, every height in error by a draw of noise_ft, rounded to 5 feet, and laid out by his rule for patches cut by the level.
    scale: his plan stretched (a patch he calls r feet out lies r x scale out on the ground); flat: every height multiplied by it;
    scramble: the rings of every table shuffled among themselves and the sectors too (tables that belong to no ground: nothing there);
    far: both places put that many metres further west (other ground, or a place outside the square); tilt: his plan tilted, so many feet too
    high for each kilometre north; smooth: the tables read off the model averaged over a square of so many metres (the big shape only)"""
    rnd = random.Random(seed); alt = {o: {} for o in OBS}; dep = {o: {} for o in OBS}; truth = {}; P = patch_points()
    if scale != 1.0:
        P = P[:3] + (P[3] * scale, P[4] * scale, P[5])
    for o in OBS:
        sx, sy = sgt_xy(o); r = rnd.uniform(150, 600); a = rnd.uniform(0, 2 * math.pi); x0, y0 = sx + r * math.cos(a) - far, sy + r * math.sin(a); turn = rnd.uniform(-2, 2); Gm = G.smoothed(smooth) if smooth else G
        lev = float(G.height(np.array([x0]), np.array([y0]))[0]) + rnd.uniform(-5, 5)
        h, idx = patch_means(Gm, P, x0, y0, turn)
        if tilt:
            h = h + tilt * FT * (P[4] / 1000.0)
        m, up, dn = means_from(h, idx, P[5], lev)
        truth[o] = dict(far=far, tilt=tilt, smooth=smooth, x=x0, y=y0, turn=turn, level=lev, noise=noise_ft, scale=scale, flat=flat, scramble=scramble); up = up * flat; dn = dn * flat
        for qi, q in enumerate(QUADS):
            A = np.full((20, 12), np.nan); D = np.full((20, 12), np.nan)
            for k in range(20):
                for j in range(12):
                    if rnd.random() < 0.08 and k > 8:
                        continue                         # a patch he could not reach
                    e = rnd.gauss(0, noise_ft) * FT; u, d = up[qi, k, j], dn[qi, k, j]
                    if u > 0 and d > 0 and min(u, d) > 2.0:
                        A[k, j] = max(5.0, 5 * round((u + e) / FT / 5)); D[k, j] = max(5.0, 5 * round((d + rnd.gauss(0, noise_ft) * FT) / FT / 5))
                    else:
                        v = (u - d) + e
                        if v >= 0:
                            A[k, j] = 5 * round(v / FT / 5)
                        else:
                            D[k, j] = 5 * round(-v / FT / 5)
            if scramble:
                pk = list(range(20)); pj = list(range(12)); rnd.shuffle(pk); rnd.shuffle(pj); A = A[pk][:, pj]; D = D[pk][:, pj]
            alt[o][q] = A; dep[o][q] = D
    return alt, dep, truth


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'count'
    if mode == 'count':
        alt, dep, seen = read_tables(); J = count(alt, dep, seen); open(HOME + 'out/count.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(HOME + 'out/count.json', 'w'), indent=1, default=float); return
    G = Ground()
    if mode == 'rehearse':
        seed = int(sys.argv[2]); noise = float(sys.argv[3]) if len(sys.argv) > 3 else 40.0; kw = dict(a.split('=') for a in sys.argv[4:]); scale = float(kw.get('scale', 1)); flat = float(kw.get('flat', 1)); scr = kw.get('scramble', '0') == '1'; far = float(kw.get('far', 0)); tilt = float(kw.get('tilt', 0)); smooth = float(kw.get('smooth', 0))
        alt, dep, truth = made_up(G, seed, noise, scale, flat, scr, far, tilt, smooth); pr('MADE-UP TABLES, seed %d, an error of %.0f feet in every height; plan stretched by %.2f; heights multiplied by %.2f; scrambled: %s; put %.0f m further west; tilted %.0f ft a km; smoothed over %.0f m' % (seed, noise, scale, flat, scr, far, tilt, smooth))
        plain = scale == 1 and flat == 1 and not scr and not far and not tilt and not smooth
        J = study(G, alt, dep, 'rehearse-%d' % seed, truth)
        ok = True
        for o in OBS:
            t = truth[o]; f = J[o]['fit']; d = math.hypot(f['x'] - t['x'], f['y'] - t['y']); g = (d <= max(15.0, 0.3 * noise) and abs(f['turn'] - t['turn']) <= 0.4 and abs(f['level'] - t['level']) <= max(3.0, 0.05 * noise)) or not plain; ok = ok and g
            pr('%s %s: put at x %.0f y %.0f, turned %+.2f, level %.1f; found %.0f m away, turn %+.1f, level %.1f' % ('   ok  ' if g else '   FAIL', o, t['x'], t['y'], t['turn'], t['level'], d, f['turn'], f['level']))
        s = J['sums']; hs = s['his']['O'] + s['his']['P']; md = s['model']['O']['rule'] + s['model']['P']['rule']; g = abs(hs / md - 1) < 0.03 or not plain; ok = ok and g and all(J[o]['found'] for o in OBS) if plain else ok
        for o in OBS:
            pr('        %s: sharpness %.2f; found: %s; level less ground %+.0f m' % (o, J[o]['sharp'], J[o]['found'], J[o]['level_less_ground']))
        pr('%s the sum from the made-up heights %.2f against the model\'s in the same patches %.2f' % ('   ok  ' if g else '   FAIL', hs, md))
        pr(('PASS' if ok else 'FAIL') if plain else 'NOT JUDGED (a distorted or scrambled world: read the figures)'); open(HOME + 'out/rehearse-%d.out' % seed, 'w').write('\n'.join(L) + '\n')
    elif mode == 'real':
        if not os.path.exists(HOME + 'sheet/SEALED-AT'):
            raise SystemExit('not sealed: sheet/SEALED-AT is wanting')
        alt, dep, seen = read_tables(); count(alt, dep, seen); pr(''); study(G, alt, dep, 'real')
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
