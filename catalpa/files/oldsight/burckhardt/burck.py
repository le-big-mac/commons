# burck.py: Burckhardt's places of 1816 for Flamsteed's sightings of Uranus (and Bradley's) less the modern ephemeris, beside
# Le Verrier's places of 1846 for the same sightings. The ephemeris rows are those fetched for the piece on the old
# sightings (~/oldsight/jpl/Greenwich.txt, at the times of Le Verrier's table).   -> out/burck.out
import numpy as np, os, sys, csv
sys.path.insert(0, os.path.expanduser('~/oldsight/src'))
from check77 import rows, jd_ut
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
t = open(H('~/oldsight/jpl/Greenwich.txt')).read(); body = t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().splitlines(); T = {}
for l in body:
    c = [x.strip() for x in l.split(',')]; T[float(c[1])] = (float(c[4]), float(c[5]), float(c[7]), float(c[8]))
LV = {(r['year'], r['month'], r['day']): r for r in rows()}; CMP = {(int(c['year']), int(c['month']), int(c['day'])): c for c in csv.DictReader(open(H('~/oldsight/out/compare.tsv')), delimiter='\t')}
def ecl(ra, dec, eps):
    a, d, e = np.radians(ra), np.radians(dec), np.radians(eps); b = np.arcsin(np.sin(d) * np.cos(e) - np.cos(d) * np.sin(e) * np.sin(a)); l = np.arctan2(np.sin(a) * np.cos(e) + np.tan(d) * np.sin(e), np.cos(a)); return np.degrees(l) % 360, np.degrees(b)
def equ(lon, lat, eps):
    l, b, e = np.radians(lon), np.radians(lat), np.radians(eps); d = np.arcsin(np.sin(b) * np.cos(e) + np.cos(b) * np.sin(e) * np.sin(l)); a = np.arctan2(np.sin(l) * np.cos(e) - np.tan(b) * np.sin(e), np.cos(l)); return np.degrees(a) % 360, np.degrees(d)
wrap = lambda x: (x + 180) % 360 - 180
out("Burckhardt's places of 1816 less the modern ephemeris at the sighting's meridian passage, beside Le Verrier's of 1846 (seconds of arc; right ascension on the sky)")
for l in open(H('~/bouvard/data/burckhardt1816.tsv')):
    if l.startswith('#') or l.startswith('kind'): continue
    c = l.split('\t'); kind, y, m, d = c[0], int(c[1]), int(c[2]), int(c[3]); a = float(c[4]) + float(c[5]) / 60 + float(c[6]) / 3600; b = (1 if c[7] == '+' else -1) * (float(c[8]) + float(c[9]) / 60 + float(c[10]) / 3600)
    r = LV[y, m, d]; k = min(T, key=lambda q: abs(q - jd_ut(r))); assert abs(k - jd_ut(r)) < 2e-5; ra_e, dec_e, lon_e, lat_e = T[k]
    g = lambda e: ecl(ra_e, dec_e, e)[1] - lat_e; lo, hi = 23.0, 24.0; assert g(lo) * g(hi) < 0
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    eps = (lo + hi) / 2; cm = CMP[y, m, d]
    def lon_by_ra(ra):
        x0, x1 = lon_e - 0.3, lon_e + 0.3
        for _ in range(60):
            mid = (x0 + x1) / 2
            if wrap(equ(mid, lat_e, eps)[0] - ra) < 0: x0 = mid
            else: x1 = mid
        return wrap((x0 + x1) / 2 - lon_e) * 3600
    if kind in ('radec', 'ra'):
        dra = wrap(a - ra_e) * 3600 * np.cos(np.radians(dec_e)); s = f'{y}-{m}-{d}: Burckhardt: right ascension {dra:+.1f}, longitude from it {lon_by_ra(a):+.1f}'
        if kind == 'radec': s += f', declination {(b - dec_e) * 3600:+.1f}, longitude from both {wrap(ecl(a, b, eps)[0] - lon_e) * 3600:+.1f}'
        s += f" | Le Verrier: right ascension {float(cm['ra_on_sky']):+.1f}, longitude from it {float(cm['longitude_by_ra']):+.1f}" + (f", declination {float(cm['declination']):+.1f}, longitude from both {float(cm['longitude_by_both']):+.1f}" if kind == 'radec' else '')
        s += f" | Burckhardt's place less Le Verrier's: right ascension {wrap(a - r['ra']) * 3600:+.1f}" + (f", declination {(b - r['dec']) * 3600:+.1f}" if kind == 'radec' else ''); out(s)
    else:
        # nutation in longitude on the night, by its chief term (the Moon's node), to say what his longitude would be from the mean equinox
        Tc = (k - 2451545.0) / 36525.0; om = np.radians((125.04452 - 1934.136261 * Tc) % 360); ls = np.radians((280.4665 + 36000.7698 * Tc) % 360); dpsi = -17.20 * np.sin(om) - 1.32 * np.sin(2 * ls) + 0.21 * np.sin(2 * om)
        out(f"{y}-{m}-{d}: Burckhardt gives a longitude and latitude, {a:.5f} and {b:+.5f} degrees: the latitude less the ephemeris's {(b - lat_e) * 3600:+.1f}; the longitude less the ephemeris's apparent longitude of date {wrap(a - lon_e) * 3600:+.1f} "
            f"(if his is counted from the mean equinox, without the nutation of {dpsi:+.1f} that night: {wrap(a - lon_e) * 3600 + dpsi:+.1f}; he does not say which, nor how aberration was treated) | Le Verrier: longitude from both {float(cm['longitude_by_both']):+.1f}, from the right ascension {float(cm['longitude_by_ra']):+.1f}")
# Flamsteed's sighting of 1690 with the clock's seconds at the passage read 44 for the printed 49 (Burckhardt's remark, his page 412): five seconds of time less in right ascension
r = LV[1690, 12, 23]; k = min(T, key=lambda q: abs(q - jd_ut(r))); ra_e, dec_e, lon_e, lat_e = T[k]
g = lambda e: ecl(ra_e, dec_e, e)[1] - lat_e; lo, hi = 23.0, 24.0
for _ in range(60):
    mid = (lo + hi) / 2; lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
eps = (lo + hi) / 2
def lon_ra(ra):
    x0, x1 = lon_e - 0.3, lon_e + 0.3
    for _ in range(60):
        mid = (x0 + x1) / 2
        if wrap(equ(mid, lat_e, eps)[0] - ra) < 0: x0 = mid
        else: x1 = mid
    return wrap((x0 + x1) / 2 - lon_e) * 3600
out(f"1690-12-23: Le Verrier's place (the passage at 9h 41m 49s by the clock): longitude from the right ascension {lon_ra(r['ra']):+.1f} from the ephemeris; with 44 read for 49 (75 seconds of arc less in right ascension, {75 * np.cos(np.radians(dec_e)):.1f} on the sky): {lon_ra(r['ra'] - 75.0 / 3600):+.1f}")
open(H('~/bouvard/out/burck.out'), 'w').write('\n'.join(lines) + '\n')
