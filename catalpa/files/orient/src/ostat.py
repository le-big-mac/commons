# Statistics for the orientation of churches: the selection of rows, a mixture of one peak and a flat floor, plain shares that need no model,
# and the test of the patron saint's sunrise.     ostat.py test    self-test on made-up axes
import sys, os, csv, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sun, saints
AREA, ELONG, SHARE = 150.0, 1.3, 0.5          # a row is used if its outline has 150 square metres or more, elongation 1.3 or more, and half its perimeter or more in walls along or across the axis
KIND = {'church', 'cathedral', 'basilica', 'chapel'}
def use(r):
    """is this row a Christian church building with a usable long axis?"""
    if r['religion'] not in ('christian', ''): return False
    if not (r['building'] in KIND or (r['amenity'] == 'place_of_worship' and r['building'] not in ('', 'no'))): return False
    return float(r['area']) >= AREA and float(r['elong']) >= ELONG and float(r['share']) >= SHARE
def load(path, country):
    out = []
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        if not use(r): continue
        f = saints.feast(r['name']); lat = float(r['lat']); p = sun.feast_azimuth(lat, *saints.date(f)) if f else None
        out.append(dict(country=country, id=r['id'], lat=lat, lon=float(r['lon']), az=float(r['az_w']), feast=f, p=p, name=r['name'], building=r['building'], denomination=r['denomination'], start_date=r['start_date'], wikidata=r['wikidata']))
    return out
# ---- a peak on a flat floor
CENTRES = np.arange(180) + 0.5
def hist(az): return np.bincount(np.floor(np.asarray(az, float) % 180.0).astype(int), minlength=180).astype(float)
def mixture_h(h, iters=300):
    """h: counts of axes in 180 one-degree bins.  A share w in a normal peak (mean mu, s.d. sigma, wrapped at 180) on a flat floor, by EM from a start at the fullest
    10-degree stretch, to convergence.  (Bins of one degree against a peak of ten or more: the fit is the same as on the axes themselves to a few hundredths of a degree.)"""
    n = float(h.sum())
    if n < 30: return dict(n=int(n), w=float('nan'), mu=float('nan'), sigma=float('nan'))
    mu = 10.0 * int(h.reshape(18, 10).sum(1).argmax()) + 5.0; sigma = 15.0; w = 0.5
    for _ in range(iters):
        d = ((CENTRES - mu + 90.0) % 180.0) - 90.0; pk = w * np.exp(-0.5 * (d / sigma) ** 2) / (sigma * math.sqrt(2 * math.pi)); g = h * pk / (pk + (1 - w) / 180.0); sg = g.sum()
        if sg < 1e-9: break
        mu2 = (mu + (g * d).sum() / sg) % 180.0; d = ((CENTRES - mu2 + 90.0) % 180.0) - 90.0; sigma2 = max(2.0, math.sqrt(max(0.0, (g * d * d).sum() / sg - 1.0 / 12.0))); w2 = sg / n          # less a twelfth: the bins are a degree wide
        done = abs(((mu2 - mu + 90) % 180) - 90) < 1e-4 and abs(sigma2 - sigma) < 1e-4 and abs(w2 - w) < 1e-6; mu, sigma, w = mu2, sigma2, w2
        if done: break
    return dict(n=int(n), w=float(w), mu=float(mu), sigma=float(sigma))
def mixture(az): return mixture_h(hist(az))
def plain(az):
    """shares that need no model: within 30 degrees of east (a flat spread gives 1/3); and, of the axes between 45 and 135, the share north of east"""
    a = np.asarray(az, float); e = (a >= 60) & (a < 120); m = (a >= 45) & (a < 135)
    return dict(n=len(a), east=float(e.mean()) if len(a) else float('nan'), north=float((a[m] < 90).mean()) if m.sum() else float('nan'), nmid=int(m.sum()))
# ---- the patron saint's sunrise
def cells(rows, band=2.5, lonband=None):
    keys = [(r['country'], math.floor(r['lat'] / band)) + ((math.floor(r['lon'] / lonband),) if lonband else ()) for r in rows]; num = {k: i for i, k in enumerate(sorted(set(keys)))}; return np.array([num[k] for k in keys])          # numbered in sorted order, the same in every run
FEASTS = list(saints.F); FDEC = np.array([sun.declination(sun.jd_julian(1200, saints.F[f][0], saints.F[f][1]) + 0.25) for f in FEASTS])          # the Sun's declination on each feast, Julian calendar, 1200
FMD = np.array([saints.F[f][0] * 100 + saints.F[f][1] for f in FEASTS]); FSEASON = np.where((FMD >= 624) & (FMD <= 824), 1, np.where(FMD >= 1101, -1, 0))          # summer feasts +1, winter feasts -1
def rise(lat, dec, h0=-0.833):
    """sunrise azimuth for arrays of latitude and declination (as sun.rise_azimuth)"""
    c = (np.sin(np.radians(dec)) - np.sin(np.radians(lat)) * math.sin(math.radians(h0))) / (np.cos(np.radians(lat)) * math.cos(math.radians(h0))); return np.degrees(np.arccos(np.clip(c, -1, 1)))
def saint_test(rows, nperm=999, seed=20261205, band=2.5, lonband=None):
    """rows with a feast.  Within cells (a country and a band of latitude) the saints are dealt again among the churches; a church keeps its place and gets another church's feast.
    C = the mean of cos 2(axis - sunrise): 1 if every axis lies on its saint's sunrise.  slope = the pooled slope, within cells, of the axis on the sunrise direction, over the axes
    within 60 degrees of east.  gap = mean axis of the summer feasts (24 June to 24 August) less that of the winter feasts (1 November to 26 December), within cells, same axes.
    p: two-sided, the share of dealings whose statistic lies as far from the dealings' mean as the true one.
    With lonband the cells are finer: a country, a band of latitude and a band of longitude (for saints that go by region inside a country)."""
    R = [r for r in rows if r['feast']]
    if len(R) < 50: return None
    a = np.array([r['az'] for r in R]); lat = np.array([r['lat'] for r in R]); c = cells(R, band, lonband); fi = np.array([FEASTS.index(r['feast']) for r in R])
    order = np.argsort(c, kind='stable'); a, lat, c, fi = a[order], lat[order], c[order], fi[order]; ncell = int(c.max()) + 1
    east = np.abs(a - 90.0) <= 60.0; ce = c[east]; y = a[east]; nc = np.bincount(ce, minlength=ncell).astype(float); sy = np.bincount(ce, y, minlength=ncell); ok2 = nc >= 2; nz = np.where(nc > 0, nc, 1.0)
    def stats(f_):
        p_ = rise(lat, FDEC[f_]); C = float(np.cos(np.radians(2 * (a - p_))).mean()); x = p_[east]; se = FSEASON[f_][east]
        sx = np.bincount(ce, x, minlength=ncell); num = (np.bincount(ce, x * y, minlength=ncell) - sx * sy / nz)[ok2].sum(); den = (np.bincount(ce, x * x, minlength=ncell) - sx * sx / nz)[ok2].sum()
        S = se == 1; W = se == -1; nS = np.bincount(ce, S, minlength=ncell).astype(float); nW = np.bincount(ce, W, minlength=ncell).astype(float); both = (nS > 0) & (nW > 0) & ok2
        if both.any():
            yS = np.bincount(ce, y * S, minlength=ncell)[both] / nS[both]; yW = np.bincount(ce, y * W, minlength=ncell)[both] / nW[both]; wt = nS[both] * nW[both] / (nS[both] + nW[both]); gap = float((wt * (yS - yW)).sum() / wt.sum())
        else: gap = float('nan')
        return C, (float(num / den) if den > 0 else float('nan')), gap
    obs = stats(fi); rng = np.random.default_rng(seed); sims = np.array([stats(fi[np.lexsort((rng.random(len(c)), c))]) for _ in range(nperm)])          # sorted by cell, then by lot: a dealing inside each cell
    pv = [(1 + int((np.abs(sims[:, k] - sims[:, k].mean()) >= abs(obs[k] - sims[:, k].mean()) - 1e-12).sum())) / (nperm + 1) for k in range(3)]
    return dict(n=len(a), neast=int(east.sum()), ncell=int((np.bincount(c) > 0).sum()), C=obs[0], C0=float(sims[:, 0].mean()), pC=pv[0], slope=obs[1], slope_sd=float(sims[:, 1].std()), pslope=pv[1], gap=obs[2], gap_sd=float(sims[:, 2].std()), pgap=pv[2])
# ---- where the peak sits
def offset_plain(az):
    """the peak's offset north of east with no model: the floor per degree is taken from the axes within 30 degrees of north-south, and removed from the 90 degrees about east;
    what is left there is the peak, and its mean is taken.  Returns (offset, the peak's count)."""
    a = np.asarray(az, float); out = (a < 30) | (a >= 150); win = (a >= 45) & (a < 135); peak = win.sum() - 90.0 * out.sum() / 60.0
    return (float(-(a[win] - 90.0).sum() / peak), float(peak)) if peak > 20 else (float('nan'), float(peak))
def north_excess(az):
    """the peak's shape: of the axes between 45 and 135, the share north of east, less what a normal peak with the fitted share, centre and s.d. on a flat floor would give"""
    h = hist(az); m = mixture_h(h); tot = h[45:135].sum()
    if tot < 50 or not (m['w'] > 0.05): return float('nan'), 0.0
    d = ((CENTRES - m['mu'] + 90.0) % 180.0) - 90.0; dens = (1 - m['w']) / 180.0 + m['w'] * np.exp(-0.5 * (d / m['sigma']) ** 2) / (m['sigma'] * math.sqrt(2 * math.pi))
    return float(h[45:90].sum() / tot - dens[45:90].sum() / dens[45:135].sum()), float(tot)
def offset_plain_h(h):
    """offset_plain on a histogram of one-degree bins (bin centres stand for the axes)"""
    out = h[:30].sum() + h[150:].sum(); peak = h[45:135].sum() - 90.0 * out / 60.0
    return float(-(h[45:135] * (CENTRES[45:135] - 90.0)).sum() / peak) if peak > 20 else float('nan')
def boot(lat, lon, az, fn_h, ndraw=400, seed=20261205, cell=1.0):
    """the spread of fn_h(histogram) when whole one-degree squares of the map are drawn again: (value, low, high), the middle 95 in 100 of the draws"""
    key = (np.floor(np.asarray(lat) / cell) * 1000 + np.floor(np.asarray(lon) / cell)).astype(int); u, inv = np.unique(key, return_inverse=True)
    H = np.zeros((len(u), 180)); np.add.at(H, (inv, np.floor(np.asarray(az) % 180.0).astype(int)), 1.0); v = fn_h(H.sum(0)); rng = np.random.default_rng(seed); d = []
    for _ in range(ndraw):
        x = fn_h(H[rng.integers(0, len(u), len(u))].sum(0))
        if not math.isnan(x): d.append(x)
    lo, hi = (np.percentile(d, [2.5, 97.5]) if len(d) > 20 else (float('nan'), float('nan'))); return v, float(lo), float(hi)
def easter_julian(y):
    """month and day of Easter Sunday in the Julian calendar (Meeus)"""
    a, b, c = y % 4, y % 7, y % 19; d = (19 * c + 15) % 30; e = (2 * a + 4 * b - d + 34) % 7; return (d + e + 114) // 31, (d + e + 114) % 31 + 1
EASTER_DEC = np.array([sun.declination(sun.jd_julian(y, *easter_julian(y)) + 0.25) for y in range(1000, 1500)])          # the Sun's declination on every Easter Sunday of 1000 to 1499
def easter_offset(lat):
    """the mean offset north of east of sunrise on Easter Sunday, over the Easters of 1000 to 1499 (Julian), at a latitude"""
    return float(90.0 - rise(np.full(len(EASTER_DEC), lat), EASTER_DEC).mean())
def equinox_offset(lat, year=1200):
    """the offset north of east of sunrise on 21 March of the Julian calendar in a year"""
    return 90.0 - sun.feast_azimuth(lat, 3, 21, year)
def test():
    rng = np.random.default_rng(1); ok = True
    for w, mu, sg in ((0.6, 84.0, 14.0), (0.3, 78.0, 20.0), (0.0, 0, 0)):
        n = 4000; k = rng.random(n) < w; a = np.where(k, rng.normal(mu, sg if sg else 1, n), rng.uniform(0, 180, n)) % 180.0; m = mixture(a); pl = plain(a)
        good = (abs(m['w'] - w) < 0.05 and abs(m['mu'] - mu) < 2 and abs(m['sigma'] - sg) < 2.5) if w else m['w'] < 0.12; ok &= good
        print(f'   made-up axes: peak share {w}, mean {mu}, s.d. {sg} -> fitted {m["w"]:.2f}, {m["mu"]:.1f}, {m["sigma"]:.1f}; within 30 of east {pl["east"]:.2f}; north of east {pl["north"]:.2f}  {"ok" if good else "WRONG"}')
    # the saint test on made-up churches: nothing planted, then a quarter of the churches set on their saint's sunrise with 8 degrees of error
    feasts = list(saints.F); rows = []
    for i in range(3000):
        lat = rng.uniform(44, 58); f = feasts[rng.integers(len(feasts))]; az = rng.normal(84, 15) % 180 if rng.random() < 0.6 else rng.uniform(0, 180)
        rows.append(dict(country='X' if lat < 51 else 'Y', lat=lat, lon=rng.uniform(0, 10), az=az, feast=f, p=sun.feast_azimuth(lat, *saints.date(f))))
    r0 = saint_test(rows, nperm=199); planted = [dict(r, az=(r['p'] + rng.normal(0, 8)) % 180) if rng.random() < 0.25 else r for r in rows]; r1 = saint_test(planted, nperm=199)
    for nm, r in (('nothing planted', r0), ('a quarter on the sunrise', r1)): print(f'   {nm}: {r["n"]} churches in {r["ncell"]} cells; C {r["C"]:+.3f} (dealt again {r["C0"]:+.3f}; p {r["pC"]:.3f}); slope {r["slope"]:+.3f} (s.d. dealt again {r["slope_sd"]:.3f}; p {r["pslope"]:.3f}); summer less winter {r["gap"]:+.1f} degrees (s.d. {r["gap_sd"]:.1f}; p {r["pgap"]:.3f})')
    good = r0['pslope'] > 0.01 and r1['pslope'] <= 0.01 and r1['slope'] > 0.1 and r1['gap'] < -5; ok &= good
    assert easter_julian(1200) == (4, 9) and easter_julian(1066) == (4, 16) and easter_julian(1492) == (4, 22), (easter_julian(1200), easter_julian(1066), easter_julian(1492))          # Easters known from tables
    o, n = offset_plain(np.r_[rng.normal(84, 12, 3000), rng.uniform(0, 180, 3000)] % 180); good2 = abs(o - 6) < 1.0; ok &= good2
    print(f'   the offset with no model, for a peak 6 degrees north of east on an equal floor: {o:+.2f} (peak count {n:.0f} of 3000)  {"ok" if good2 else "WRONG"}')
    print(f'   sunrise offsets north of east: Easter mean at 40, 52, 60 degrees: {easter_offset(40):.1f}, {easter_offset(52):.1f}, {easter_offset(60):.1f}; 21 March 1200 Julian: {equinox_offset(40):.1f}, {equinox_offset(52):.1f}, {equinox_offset(60):.1f}')
    print('self-test', 'passed' if ok else 'FAILED'); return ok
if __name__ == '__main__':
    sys.exit(0 if test() else 1) if sys.argv[1:] == ['test'] else None
