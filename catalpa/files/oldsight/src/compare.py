# compare.py: THE RUN OF THE SHEET (sheet/expectations-oldsight.md). The nineteen old sightings of Uranus in Le Verrier's
# no. 77 (data/lv77.tsv) less the modern ephemeris (jpl/: JPL Horizons, DE441, apparent place of date, airless, from the
# observer's own observatory, at the row's own time).   -> out/compare.out, out/compare.tsv
import numpy as np, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check77 import rows, jd_ut
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
def table(name):
    t = open(H(f'~/oldsight/jpl/{name}.txt')).read(); body = t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().splitlines(); T = {}
    for l in body:
        c = [x.strip() for x in l.split(',')]; T[round(float(c[1]), 5)] = (float(c[4]), float(c[5]), float(c[6]), float(c[7]), float(c[8]))          # RA, Dec, sidereal time (h), ecliptic longitude, latitude
    return T
EPH = {s: table(s) for s in ('Greenwich', 'Paris', 'Goettingen')}
def ecl(ra, dec, eps):
    a, d, e = np.radians(ra), np.radians(dec), np.radians(eps); b = np.arcsin(np.sin(d) * np.cos(e) - np.cos(d) * np.sin(e) * np.sin(a)); l = np.arctan2(np.sin(a) * np.cos(e) + np.tan(d) * np.sin(e), np.cos(a)); return np.degrees(l) % 360, np.degrees(b)
def equ(lon, lat, eps):
    l, b, e = np.radians(lon), np.radians(lat), np.radians(eps); d = np.arcsin(np.sin(b) * np.cos(e) + np.cos(b) * np.sin(e) * np.sin(l)); a = np.arctan2(np.sin(l) * np.cos(e) - np.tan(b) * np.sin(e), np.cos(l)); return np.degrees(a) % 360, np.degrees(d)
wrap = lambda x: (x + 180) % 360 - 180
out("The old sightings of Uranus (Le Verrier's no. 77) less the modern ephemeris, seconds of arc. 'by RA': the row's longitude reckoned from its right ascension with the ephemeris's own latitude (the lines of the sheet are about this); 'by both': from its right ascension and declination")
out('date         observer   | passage: sidereal time less right ascension (s of time) | right ascension on the sky | declination | longitude by RA | longitude by both | latitude')
R = []; NOTE = []
for r in rows():
    T = EPH[r['site']]; k = min(T, key=lambda q: abs(q - jd_ut(r))); assert abs(k - jd_ut(r)) < 2e-5; ra_e, dec_e, lst, lon_e, lat_e = T[k]
    g = lambda e: ecl(ra_e, dec_e, e)[1] - lat_e; lo, hi = 23.0, 24.0; assert g(lo) * g(hi) < 0          # the obliquity that carries the ephemeris's own right ascension and declination to its own latitude
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    eps = (lo + hi) / 2; assert abs(wrap(ecl(ra_e, dec_e, eps)[0] - lon_e)) * 3600 < 0.05
    # the longitude at the ephemeris's own latitude whose right ascension is the row's
    a, b = lon_e - 0.2, lon_e + 0.2
    for _ in range(60):
        mid = (a + b) / 2
        if wrap(equ(mid, lat_e, eps)[0] - r['ra']) < 0: a = mid
        else: b = mid
    assert abs(wrap(equ((a + b) / 2, lat_e, eps)[0] - r['ra'])) * 3600 < 0.01
    l_ra = (a + b) / 2; d_ra = wrap(r['ra'] - ra_e) * 3600 * np.cos(np.radians(dec_e)); e_ra = wrap(l_ra - lon_e) * 3600
    if r['year'] == 1771 and abs(r['dec'] - dec_e) > 3.9: r['dec'] += 4.0; NOTE.append(f"the row of 1771 prints {r['dec'] - 4.0:.4f} degrees of declination ({int(r['dec'] - 4.0)} degrees where the place needs {int(r['dec'])}: the ephemeris's is {dec_e:.4f}); taken as {int(r['dec'])} degrees, the minutes and seconds as printed")
    if r['dec'] is not None:
        l_o, b_o = ecl(r['ra'], r['dec'], eps); d_dec = (r['dec'] - dec_e) * 3600; e_both = wrap(l_o - lon_e) * 3600; d_lat = (b_o - lat_e) * 3600
    else: d_dec = e_both = d_lat = float('nan')
    ha = wrap(15 * lst - ra_e) * 240          # seconds of time from the meridian at the row's own time
    R.append(dict(r=r, d_ra=d_ra, d_dec=d_dec, e_ra=e_ra, e_both=e_both, d_lat=d_lat, ha=ha))
    f = lambda v: '     -' if np.isnan(v) else f'{v:+6.1f}'
    out(f"{r['year']} {r['month']:2d} {r['day']:2d}   {r['observer']:10s} | {ha:+7.0f} | {d_ra:+6.1f} | {f(d_dec)} | {e_ra:+6.1f} | {f(e_both)} | {f(d_lat)}")
for n_ in NOTE: out(n_)
rms = lambda v: float(np.sqrt(np.mean(np.square(v)))); E = np.array([x['e_ra'] for x in R]); who = np.array([x['r']['observer'] for x in R]); yr = np.array([x['r']['year'] for x in R]); mo = np.array([x['r']['month'] for x in R])
for name, sel in (('Flamsteed (5)', who == 'Flamsteed'), ('Lemonnier (12)', who == 'Lemonnier'), ('Lemonnier, the two of 1750 (his own reduction by Le Verrier)', (who == 'Lemonnier') & (yr == 1750)), ("Lemonnier, the ten of 1764 to 1771 (Bouvard's places)", (who == 'Lemonnier') & (yr > 1760)), ('Lemonnier, the six of January 1769', (who == 'Lemonnier') & (yr == 1769)), ('Bradley and Mayer (2)', (who == 'Bradley') | (who == 'Mayer')), ('all nineteen', who != '')):
    out(f'{name}: by RA: mean {E[sel].mean():+.1f}, root mean square {rms(E[sel]):.1f}, from {E[sel].min():+.1f} to {E[sel].max():+.1f}; scatter about their own mean {E[sel].std(ddof=1) if sel.sum() > 1 else 0:.1f}')
v = lambda b: 'HELD' if b else 'FAILED'; L = who == 'Lemonnier'; F = who == 'Flamsteed'; J69 = L & (yr == 1769)
out(f'O1: {v(abs(E[who == "Mayer"][0]) <= 5)}. Mayer 1756: {E[who == "Mayer"][0]:+.1f} (the line: within 5)')
out(f'O2: {v(abs(E[who == "Bradley"][0]) <= 8)}. Bradley 1753: {E[who == "Bradley"][0]:+.1f} (the line: within 8)')
out(f"O3: {v(5 <= rms(E[L]) <= 15)}. Lemonnier's twelve: root mean square {rms(E[L]):.1f} (the line: from 5 to 15)")
out(f"O4: {v(abs(E[J69].mean()) <= 6)}. Lemonnier's six of January 1769: mean {E[J69].mean():+.1f} (the line: within 6 of nought)")
out(f'O5: {v(np.abs(E).max() <= 20)}. the largest of the nineteen: {E[np.abs(E).argmax()]:+.1f} (the line: all within 20)')
out(f'O6: {v(5 <= rms(E) <= 10)}. all nineteen: root mean square {rms(E):.1f} (the line: from 5 to 10)')
out(f"O7: {v(rms(E[L]) > rms(E[F]))}. Lemonnier's twelve {rms(E[L]):.1f} against Flamsteed's five {rms(E[F]):.1f} (the line: Lemonnier's the larger)")
with open(H('~/oldsight/out/compare.tsv'), 'w') as f:
    f.write('year\tmonth\tday\tobserver\tra_on_sky\tdeclination\tlongitude_by_ra\tlongitude_by_both\tlatitude\n')
    for x in R: f.write(f"{x['r']['year']}\t{x['r']['month']}\t{x['r']['day']}\t{x['r']['observer']}\t{x['d_ra']:.1f}\t{x['d_dec']:.1f}\t{x['e_ra']:.1f}\t{x['e_both']:.1f}\t{x['d_lat']:.1f}\n")
open(H('~/oldsight/out/compare.out'), 'w').write('\n'.join(lines) + '\n')
