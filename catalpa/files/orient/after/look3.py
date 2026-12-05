# After the checker's second report (check-orient-2.md): its main figures reckoned again with my own program.  Made after the sealed scoring; nothing here is sealed; no date is read.
#   look3.py > look3.out
import sys, os, csv, math, collections
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/src')); import ostat, saints, sun, score_orient as so
D = os.path.expanduser('~/orient/')
def read_all():
    """as score_orient.read_all, but a name that opens with a quote mark no longer swallows the lines after it (the checker's minor 1)"""
    rows = []; seen = set(); meas = collections.Counter()
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            meas[c] += 1
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); f = saints.feast(r['name']); la = float(r['lat'])
            rows.append(dict(country=c, id=r['id'], lat=la, lon=float(r['lon']), az=float(r['az_w']), area=float(r['area']), building=r['building'], feast=f, nvert=int(r['nvert'])))
    return rows, meas
rows, meas = read_all(); az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); ctry = np.array([r['country'] for r in rows]); n = len(rows)
by = collections.Counter(ctry.tolist()); print(f'usable outlines with the reader mended: {n} of {sum(meas.values())} measured ({100 * n / sum(meas.values()):.0f} in 100); by country, in 100: ' + ', '.join(f'{c} {100 * by[c] / meas[c]:.0f}' for c in so.COUNTRIES))
# ---- 1. the top of the peak, the lean, the spike
def top(a, width):
    h = ostat.hist(a); hs = np.convolve(np.r_[h[-width:], h, h[:width]], np.ones(width) / width, mode='same')[width:-width]; i = int(hs[45:135].argmax()) + 45
    y0, y1, y2 = hs[i - 1], hs[i], hs[i + 1]; dx = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2) if (y0 - 2 * y1 + y2) != 0 else 0.0; return 90.0 - (i + 0.5 + dx)
def lean(a): return int(((a >= 50) & (a < 80)).sum()), int(((a >= 100) & (a < 130)).sum())
h = ostat.hist(az); print('\n1. THE TOP, THE LEAN AND THE SPIKE')
print('   one-degree bins from 84 to 96: ' + ' '.join(f'{k}:{int(h[k])}' for k in range(84, 96)))
print(f'   the top of the histogram, degrees north of east, smoothed over 3, 5 and 8 degrees: {top(az, 3):+.2f}, {top(az, 5):+.2f}, {top(az, 8):+.2f}; the fitted centre {90 - ostat.mixture_h(h)["mu"]:+.2f}')
ln, ls = lean(az); print(f'   outlines 10 to 40 degrees north of east: {ln}; as far south: {ls}; ratio {ln / ls:.2f}')
near = int((np.abs(az - 90) < 1).sum()); ring = int(((np.abs(az - 90) >= 1) & (np.abs(az - 90) < 3)).sum()); print(f'   within one degree of due east: {near}; at one to three degrees: {ring} (half of it {ring / 2:.0f}); at 90.00 as the table has it: {int((az == 90.0).sum())}')
m5 = ostat.mixture_h(h); d = ((ostat.CENTRES - m5['mu'] + 90) % 180) - 90; fit = n * ((1 - m5['w']) / 180 + m5['w'] * np.exp(-0.5 * (d / m5['sigma']) ** 2) / (m5['sigma'] * math.sqrt(2 * math.pi)))
print('   counted less fitted, five-degree bins from 60 to 120: ' + ' '.join(f'{(h[k:k + 5] - fit[k:k + 5]).sum():+.0f}' for k in range(60, 120, 5)))
print('   by country: top (smoothed over 5 degrees), fitted centre, ratio north to south at 10 to 40 degrees')
for c in so.COUNTRIES:
    k = ctry == c
    if k.sum() >= 2000: a, b = lean(az[k]); print(f'      {c:30s} {top(az[k], 5):+6.2f}  {90 - ostat.mixture(az[k])["mu"]:+6.2f}  {a / b:.2f}')
# ---- 2. the saints: Britain and the Netherlands with finer cells; a test that sees sunrise and sunset together
print('\n2. THE SAINTS')
F = [r for r in rows if r['feast']]
for c in ('great-britain', 'netherlands'):
    Fc = [r for r in F if r['country'] == c]; t = ostat.saint_test(Fc, seed=11); t2 = ostat.saint_test(Fc, seed=11, lonband=5.0); t3 = ostat.saint_test(Fc, seed=11, band=1.0, lonband=1.0)
    print(f'   {c}: wide cells slope {t["slope"]:+.4f} (p {t["pslope"]:.3f}); a band of 5 degrees of longitude as well ({t2["ncell"]} cells) {t2["slope"]:+.4f} (p {t2["pslope"]:.3f}); one-degree squares ({t3["ncell"]} cells) {t3["slope"]:+.4f} (p {t3["pslope"]:.3f}); gaps {t["gap"]:+.2f}, {t2["gap"]:+.2f}, {t3["gap"]:+.2f}')
# both at once: the axis's distance from east on the sunrise's distance from east, inside the wide cells
fa = np.array([r['az'] for r in F]); fl = np.array([r['lat'] for r in F]); fi = np.array([ostat.FEASTS.index(r['feast']) for r in F]); c_ = ostat.cells(F); o = np.argsort(c_, kind='stable'); fa, fl, fi, c_ = fa[o], fl[o], fi[o], c_[o]
e = np.abs(fa - 90) <= 60; ce = c_[e]; y = np.abs(fa[e] - 90); nc = np.bincount(ce).astype(float); nz = np.where(nc > 0, nc, 1); sy = np.bincount(ce, y)
def both(f_):
    x = np.abs(ostat.rise(fl[e], ostat.FDEC[f_[e]]) - 90); sx = np.bincount(ce, x); return float((np.bincount(ce, x * y) - sx * sy / nz).sum() / (np.bincount(ce, x * x) - sx * sx / nz).sum())
rng = np.random.default_rng(5); b0 = both(fi); sims = np.array([both(fi[np.lexsort((rng.random(len(c_)), c_))]) for _ in range(999)])
print(f'   sunrise and sunset together (the axis\'s distance from east on the sunrise\'s distance from east, wide cells): {b0:+.4f}; dealt again: mean {sims.mean():+.4f}, s.d. {sims.std():.4f}; p {(1 + (np.abs(sims - sims.mean()) >= abs(b0 - sims.mean())).sum()) / 1000:.3f}')
# ---- 3. Krack's way in the box
print('\n3. THE BOX OF MECKLENBURG-VORPOMMERN, MEASURED KRACK\'S WAY (the arithmetic mean of the outlines near east, and their mean distance from that mean)')
k = (ctry == 'germany') & (lat >= 53.1) & (lat < 54.7) & (lon >= 10.6) & (lon < 14.45)
for lim in (25, 30, 45):
    a = az[k & (np.abs(az - 90) <= lim)]; print(f'   within {lim} degrees of east: {len(a)} outlines; mean {90 - a.mean():+.2f} north of east (standard error {a.std() / math.sqrt(len(a)):.2f}); mean distance from the mean {np.abs(a - a.mean()).mean():.1f}')
# ---- 4. England's strips, and the meridians
print('\n4. GREAT BRITAIN SOUTH OF 55.5 NORTH: the fitted offset in strips of one degree of longitude; and the sealed difference with other meridians')
gb = (ctry == 'great-britain') & (lat < 55.5)
for a in range(-6, 2):
    kk = gb & (lon >= a) & (lon < a + 1)
    if kk.sum() >= 400: mm = ostat.mixture(az[kk]); print(f'   {a:+d} to {a + 1:+d}: {int(kk.sum()):5d} rows, offset {90 - mm["mu"]:+.2f}, no model {ostat.offset_plain(az[kk])[0]:+.2f}, share {mm["w"]:.2f}')
for w_, e_ in ((-2.5, -0.5), (-2.5, 0.0), (-3.0, -0.5), (-2.0, -0.5)):
    mw, me = ostat.mixture(az[gb & (lon < w_)]), ostat.mixture(az[gb & (lon > e_)]); print(f'   west of {w_} against east of {e_}: {(90 - mw["mu"]) - (90 - me["mu"]):+.2f}')
# ---- 5. regions
print('\n5. REGIONS (fitted offset; with no model; rows)')
def reg(name, kk): mm = ostat.mixture(az[kk]); print(f'   {name:52s} {90 - mm["mu"]:+6.2f}  {ostat.offset_plain(az[kk])[0]:+6.2f}  {int(kk.sum()):6d}  share {mm["w"]:.2f}')
reg('Belgium west of 4.4 east', (ctry == 'belgium') & (lon < 4.4)); reg('Belgium east of 4.4 east', (ctry == 'belgium') & (lon >= 4.4))
reg('France 48 to 50 north, east of 5 east', (ctry == 'france') & (lat >= 48) & (lat < 50) & (lon >= 5)); reg('France 44 to 48 north, west of Greenwich', (ctry == 'france') & (lat >= 44) & (lat < 48) & (lon < 0))
reg('Switzerland west of 8 east', (ctry == 'switzerland') & (lon < 8)); reg('Switzerland east of 8 east', (ctry == 'switzerland') & (lon >= 8)); reg('Hungary west of 19 east', (ctry == 'hungary') & (lon < 19)); reg('Hungary east of 19 east', (ctry == 'hungary') & (lon >= 19))
for a in range(4): reg(f'Denmark, quarter {a + 1} by longitude', (ctry == 'denmark') & (np.searchsorted(np.quantile(lon[ctry == 'denmark'], [0.25, 0.5, 0.75]), lon) == a))
# ---- 6. do the squares agree with themselves, and with their neighbours
print('\n6. THE SQUARES: the offset with no model reckoned on two halves of each square\'s rows that share no building')
sq = collections.defaultdict(list)
for i in range(n): sq[(math.floor(lat[i]), math.floor(lon[i]))].append(i)
rng = np.random.default_rng(9); big = np.array([(r['building'] == 'church' and r['area'] >= 300) for r in rows])
def halves(split):
    a, b = [], []
    for key, ix in sq.items():
        ix = np.array(ix)
        if len(ix) < 150: continue
        s_ = split(ix); x, y_ = ostat.offset_plain(az[ix[s_]])[0], ostat.offset_plain(az[ix[~s_]])[0]
        if not (math.isnan(x) or math.isnan(y_)): a.append(x); b.append(y_)
    return np.corrcoef(a, b)[0, 1], len(a)
r1 = halves(lambda ix: rng.random(len(ix)) < 0.5); r2 = halves(lambda ix: big[ix]); print(f'   a coin for every row: correlation {r1[0]:+.3f} over {r1[1]} squares; churches of 300 square metres or more against the rest: {r2[0]:+.3f} over {r2[1]}')
off = {}
for key, ix in sq.items():
    if len(ix) >= 150:
        x = ostat.offset_plain(az[ix])[0]
        if not math.isnan(x): off[key] = (x, collections.Counter(ctry[ix].tolist()).most_common(1)[0][0])
cm = collections.defaultdict(list)
for key, (x, c) in off.items(): cm[c].append(x)
res = {key: x - np.mean(cm[c]) for key, (x, c) in off.items()}; pairs = [(res[k], res[(k[0], k[1] + 1)]) for k in res if (k[0], k[1] + 1) in res and off[k][1] == off[(k[0], k[1] + 1)][1]] + [(res[k], res[(k[0] + 1, k[1])]) for k in res if (k[0] + 1, k[1]) in res and off[k][1] == off[(k[0] + 1, k[1])][1]]
pa = np.array(pairs); print(f'   a square and its neighbour to the east or north inside one country, the country\'s mean taken off: correlation {np.corrcoef(pa[:, 0], pa[:, 1])[0, 1]:+.3f} over {len(pa)} pairs')
# ---- 7. towns
print('\n7. TOWNS AND OPEN COUNTRY (usable outlines in a square of a twentieth of a degree: 8 or more against 3 or fewer)')
tk = (np.floor(lat * 20) * 100000 + np.floor(lon * 20)).astype(np.int64); u, inv, cnt = np.unique(tk, return_inverse=True, return_counts=True); dens = cnt[inv]
for name, kk in (('8 or more', dens >= 8), ('3 or fewer', dens <= 3)): mm = ostat.mixture(az[kk]); print(f'   {name}: {int(kk.sum())} rows, peak share {mm["w"]:.2f}, offset {90 - mm["mu"]:+.2f}, s.d. {mm["sigma"]:.1f}')
# ---- 8. the top again, with the spike within one degree of due east taken out (the two bins from 89 to 91 set to the mean of the bins either side), and by a wider smoothing
print('\n8. THE TOP WITHOUT THE SPIKE (the bins 89 to 91 set to the mean of 88 and 91 before smoothing), degrees north of east; and the middle of the fullest 20 degrees')
def top2(a, width):
    h_ = ostat.hist(a); h_[89] = h_[90] = 0.5 * (h_[88] + h_[91]); hs = np.convolve(np.r_[h_[-width:], h_, h_[:width]], np.ones(width) / width, mode='same')[width:-width]; i = int(hs[45:135].argmax()) + 45
    y0, y1, y2 = hs[i - 1], hs[i], hs[i + 1]; dx = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2) if (y0 - 2 * y1 + y2) != 0 else 0.0; return 90.0 - (i + 0.5 + dx)
def fullest(a, span=20):
    h_ = ostat.hist(a); cs = np.cumsum(np.r_[0, h_]); i = int(np.argmax(cs[span:] - cs[:-span])); return 90.0 - (i + span / 2)
print(f'   all: smoothed over 3, 5, 8 degrees {top2(az, 3):+.2f}, {top2(az, 5):+.2f}, {top2(az, 8):+.2f}; the middle of the fullest 20 degrees {fullest(az):+.1f}')
for c in so.COUNTRIES:
    k = ctry == c
    if k.sum() >= 2000: print(f'      {c:30s} {top2(az[k], 5):+6.2f}  {top2(az[k], 8):+6.2f}   fullest 20 degrees {fullest(az[k]):+5.1f}')
