# compare.py: Le Verrier's reduction of Flamsteed's five observations of Uranus (his memoir of 1846, no. 74, pages 124
# and 125, read by eye from the scan) against the modern ephemeris (JPL Horizons, DE441: apparent place of date, airless,
# from Greenwich, at the minute-by-minute table in jpl/, taken at the moment of meridian passage).   -> out/compare.out
import numpy as np, os, re
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
hms = lambda h, m, s: 15.0 * (h + m / 60.0 + s / 3600.0); dms = lambda d, m, s: d + m / 60.0 + s / 3600.0
OBS = [('f1690', '23 December 1690', hms(3, 43, 17.31), dms(19, 35, 14.4)), ('f1712', '2 April 1712', hms(10, 22, 33.96), dms(11, 0, 55.2)),
       ('f1715a', '4 March 1715 (astronomical day)', hms(11, 22, 40.18), dms(4, 54, 27.9)), ('f1715b', '10 March 1715 (astronomical day)', hms(11, 21, 42.62), dms(5, 0, 38.2)), ('f1715c', '29 April 1715', hms(11, 15, 3.70), dms(5, 41, 53.1))]
def table(name):
    t = open(H(f'~/flamsteed/jpl/{name}.txt')).read(); body = t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().splitlines(); rows = []
    for l in body:
        c = [x.strip() for x in l.split(',')]; rows.append((c[0], float(c[3]), float(c[4]), float(c[5]), float(c[6]), float(c[7])))
    return rows
def ecl(ra, dec, eps):
    a, d, e = np.radians(ra), np.radians(dec), np.radians(eps); b = np.arcsin(np.sin(d) * np.cos(e) - np.cos(d) * np.sin(e) * np.sin(a)); l = np.arctan2(np.sin(a) * np.cos(e) + np.tan(d) * np.sin(e), np.cos(a)); return np.degrees(l) % 360, np.degrees(b)
out("Le Verrier's reduction of Flamsteed's observations of Uranus less the modern ephemeris at the meridian passage (seconds of arc; the right ascension's difference is on the sky, times the cosine of the declination)")
out('observation | passage (UT, by the ephemeris) | right ascension | declination | ecliptic longitude | latitude')
R = {}
for name, label, ra_o, dec_o in OBS:
    T = table(name); ha = np.array([(15.0 * r[3] - r[1] + 180) % 360 - 180 for r in T]); k = int(np.where(np.diff(np.sign(ha)) != 0)[0][0]); f = -ha[k] / (ha[k + 1] - ha[k])
    ra_e, dec_e, lon_e, lat_e = (T[k][j] + f * (T[k + 1][j] - T[k][j]) for j in (1, 2, 4, 5))
    # the obliquity that carries the ephemeris's own right ascension and declination to its own ecliptic longitude: found by bisection
    lo, hi = 23.0, 24.0
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if ecl(ra_e, dec_e, mid)[1] > lat_e else (lo, mid)
    eps = (lo + hi) / 2; l_chk, b_chk = ecl(ra_e, dec_e, eps); l_o, b_o = ecl(ra_o, dec_o, eps)
    dra = (ra_o - ra_e) * 3600 * np.cos(np.radians(dec_e)); ddec = (dec_o - dec_e) * 3600; dl = ((l_o - lon_e + 180) % 360 - 180) * 3600; db = (b_o - lat_e) * 3600; R[name] = (dra, ddec, dl, db)
    out(f'{label:34s} | {T[k][0][-5:]} + {f * 60:4.1f} s | {dra:+7.1f} | {ddec:+7.1f} | {dl:+7.1f} | {db:+7.1f}   (the obliquity found {eps:.4f}; the ephemeris\'s own longitude comes back to {abs(l_chk - lon_e) * 3600:.2f} second)')
e15 = [R[k][2] for k in ('f1715a', 'f1715b', 'f1715c')]
out(f'the three of 1715: their longitude differences run from {min(e15):+.1f} to {max(e15):+.1f} (spread {max(e15) - min(e15):.1f}); mean {np.mean(e15):+.1f}')
v = lambda b: 'HELD' if b else 'FAILED'
out(f'F1: {v(R["f1712"][2] > 0)}. the longitude difference at 1712: {R["f1712"][2]:+.1f} (the line: positive)')
out(f'F2: {v(5 <= abs(R["f1712"][2]) <= 30)}. its size: {abs(R["f1712"][2]):.1f} (the line: from 5 to 30)')
out(f'F3: {v(max(e15) - min(e15) < 15)}. the spread of the three of 1715: {max(e15) - min(e15):.1f} (the line: under 15)')
out(f'F4: {v(abs(R["f1690"][2]) < 30)}. the size at 1690: {abs(R["f1690"][2]):.1f} (the line: under 30)')
open(H('~/flamsteed/out/compare.out'), 'w').write('\n'.join(lines) + '\n')
