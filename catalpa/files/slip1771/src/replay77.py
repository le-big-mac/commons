# replay77.py (a private look, 13 December 2026): the "computed" places of Le Verrier's table no. 77 for the nineteen old
# sightings made again from his own geocentric ephemeris (no. 73, typed in data/lv73.tsv) by interpolating it to each
# sighting's time; and the constants of his early equations (no. 78) made again from the table's "computed less observed".
# If his table was made so, his printed seconds come back.                                        -> out/replay77.out
import numpy as np, os, sys
sys.path.insert(0, os.path.expanduser('~/oldsight/src'))
from check77 import rows
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
def jdn(y, mo, d):          # the Julian day number at noon of a Gregorian date
    a = (14 - mo) // 12; yy = y + 4800 - a; mm = mo + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045
E = []
for l in open(H('~/slip1771/data/lv73.tsv')):
    if l.startswith('#') or l.startswith('year'): continue
    c = l.split('\t'); y, mo, d = int(c[0]), int(c[1]), int(c[2]); sg = -1 if c[6].startswith('-') else 1
    E.append((jdn(y, mo, d) + 0.5, (float(c[3]) * 60 + float(c[4])) * 60 + float(c[5]), sg * ((abs(float(c[6])) * 60 + float(c[7])) * 60 + float(c[8]))))          # the row of a date stands at the midnight twelve hours after its noon
def lagrange(t, col, n=3):          # through the n rows nearest in time (within six days)
    near = [e for e in E if abs(e[0] - t) < 6.0]; k = sorted(near, key=lambda e: abs(e[0] - t))[:n]; s = 0.0
    for a in k:
        w = 1.0
        for b in k:
            if b is not a: w *= (t - b[0]) / (a[0] - b[0])
        s += w * a[col]
    return s
def secs(v): return abs(v) % 60
def near60(x): return (x + 30) % 60 - 30
f = lambda v: f"{'-' if v < 0 else ' '}{int(abs(v) // 3600):3d} {int(abs(v) % 3600 // 60):2d} {abs(v) % 60:4.1f}"
R = rows(); out("Le Verrier's computed place for each of the nineteen old sightings, made again from his own geocentric ephemeris (no. 73) at the sighting's time (the mean time of Paris of his table no. 77, counted from noon), beside the seconds his table prints")
out('date          time       | right ascension from his ephemeris | its seconds as printed | printed less made again | declination from his ephemeris | printed | printed less made again')
dra = []; ddec = []
for r in R:
    t = jdn(r['year'], r['month'], r['day']) + (r['h'] + r['m'] / 60 + r['s'] / 3600) / 24.0; ra = lagrange(t, 1); dec = lagrange(t, 2); a = near60(r['ra_comp'] - secs(ra)); dra.append(a)
    if r['dec'] is None: b = None; bs = '   no declination in his table'
    else: b = near60(r['dec_comp'] - secs(dec)) * (1 if dec > 0 else -1); bs = f"{f(dec)} | {r['dec_comp']:4.1f} | {b:+5.1f}"
    ddec.append(b); out(f"{r['year']} {r['month']:2d} {r['day']:2d}  {r['h']:2d}h {r['m']:2d}m {r['s']:2.0f}s | {f(ra)} | {r['ra_comp']:4.1f} | {a:+6.1f} | {bs}")
i71 = [i for i, r in enumerate(R) if r['year'] == 1771][0]; o = [abs(x) for i, x in enumerate(dra) if i != i71]; od = [abs(x) for i, x in enumerate(ddec) if x is not None]
out(f"right ascension: the eighteen rows other than 1771 come back to within {max(o):.1f} second (root mean square {np.sqrt(np.mean(np.square(o))):.2f}; beyond 0.15: {sum(x > 0.15 for x in o)}); the row of 1771: {dra[i71]:+.1f}")
out(f"declination: the eighteen rows that have one come back to within {max(od):.1f} (root mean square {np.sqrt(np.mean(np.square(od))):.2f}; beyond 0.15: {sum(x > 0.15 for x in od)}: " + ', '.join(f"{R[i]['year']}-{R[i]['month']}-{R[i]['day']} {x:+.1f}" for i, x in enumerate(ddec) if x is not None and abs(x) > 0.15) + ')')
# the row of 1771 at other times
r71 = R[i71]; noon = jdn(1771, 12, 18); h = r71['h'] + r71['m'] / 60 + r71['s'] / 3600
for lab, t in (('at the sighting, 9h 6m 53s after noon (2h 53m 7s before the midnight row of the 18th)', noon + h / 24), ('at 9h 6m 53s BEFORE that midnight (2h 53m 7s after noon): the time used where its complement to twelve hours was wanted', noon + (12 - h) / 24), ('at 3h 6m 53s after noon (a 3 for the 9)', noon + (h - 6) / 24)):
    out(f"1771, his ephemeris {lab}: right ascension {f(lagrange(t, 1))}, declination {f(lagrange(t, 2))}; his table prints the seconds {r71['ra_comp']:.1f} and {r71['dec_comp']:.1f}")
# the constants of his early equations from the table's own "computed less observed": the longitude from both differences
OBL = {(1690, 12): 53.4, (1712, 4): 38.8, (1715, 3): 28.3, (1715, 4): 27.7, (1750, 10): 17.0, (1750, 12): 15.7, (1753, 12): 7.2, (1756, 9): 7.3, (1764, 1): 19.6, (1768, 12): 9.0, (1769, 1): 9.0, (1771, 12): -0.3}          # seconds over 23 28 0 (his column; 1771: 23 27 59.7)
def lon(ra, dec, eps):
    a, d = np.radians(ra), np.radians(dec); return np.degrees(np.arctan2(np.sin(a) * np.cos(eps) + np.tan(d) * np.sin(eps), np.cos(a)))
def lat(ra, dec, eps):
    a, d = np.radians(ra), np.radians(dec); return np.degrees(np.arcsin(np.sin(d) * np.cos(eps) - np.cos(d) * np.sin(eps) * np.sin(a)))
def dlon(r, ra_co, dec_co):
    eps = np.radians(23 + 28 / 60 + OBL[(r['year'], r['month'])] / 3600); dec_o = r['dec'] + (4.0 if r['year'] == 1771 else 0.0) if r['dec'] is not None else None
    if dec_o is None:          # no declination in his table (Bradley, 1753): the latitude held, the declination taken from his ephemeris
        t = jdn(r['year'], r['month'], r['day']) + (r['h'] + r['m'] / 60 + r['s'] / 3600) / 24.0; dec_c = lagrange(t, 2) / 3600; ra_c = r['ra'] + ra_co / 3600; b0 = lat(ra_c, dec_c, eps); lo, hi = dec_c - 0.1, dec_c + 0.1
        for _ in range(60):          # the observed declination that gives the computed latitude at the observed right ascension
            mid = 0.5 * (lo + hi)
            if lat(r['ra'], mid, eps) < b0: lo = mid
            else: hi = mid
        return (lon(ra_c, dec_c, eps) - lon(r['ra'], 0.5 * (lo + hi), eps)) * 3600
    return (lon(r['ra'] + ra_co / 3600, dec_o + dec_co / 3600, eps) - lon(r['ra'], dec_o, eps)) * 3600
K = {}
for l in open(H('~/leverrier/data/lv78.tsv')):
    if l.startswith('#') or l.startswith('page'): continue
    c = l.rstrip('\n').split('\t')
    if c[1] == '0': K[(int(c[2]), int(c[3]), int(c[4]))] = (int(c[5]), float(c[10]))
out(); out('The constants of his early equations (no. 78: computed less observed in geocentric longitude) made again from the "computed less observed" of table no. 77 in right ascension and declination (the longitude from both, by the obliquity of his ephemeris), sighting by sighting')
G = {}
for r in R:
    d = dlon(r, r['ra_co'], r['dec_co'] if r['dec'] is not None else 0.0); G[(r['year'], r['month'], r['day'])] = d
    out(f"    {r['year']} {r['month']:2d} {r['day']:2d}: {d:+6.1f}")
out('the equations, as printed and made again (the mean of the sightings an equation rests on):')
groups = {(1690, 12, 23): [(1690, 12, 23)], (1712, 4, 2): [(1712, 4, 2)], (1715, 3, 7): [(1715, 3, 4), (1715, 3, 10)], (1715, 4, 29): [(1715, 4, 29)], (1750, 10, 14): [(1750, 10, 14)], (1750, 12, 3): [(1750, 12, 3)], (1753, 12, 3): [(1753, 12, 3)], (1756, 9, 25): [(1756, 9, 25)], (1764, 1, 15): [(1764, 1, 15)], (1771, 12, 18): [(1771, 12, 18)]}
worst = 0.0
for k in sorted(K):
    if k in groups: mem = groups[k]
    else: mem = [g for g in G if abs((jdn(*g) - jdn(*k))) <= 6 and len([1 for kk in K if abs(jdn(*g) - jdn(*kk)) < abs(jdn(*g) - jdn(*k))]) == 0]
    m = np.mean([G[g] for g in mem]); out(f"    {k[0]} {k[1]:2d} {k[2]:2d} ({K[k][0]} sighting{'s' if K[k][0] > 1 else ''}; I take {len(mem)}): printed {K[k][1]:+6.1f}; made again {m:+6.1f}; printed less made again {K[k][1] - m:+5.1f}")
    if k[0] != 1771: worst = max(worst, abs(K[k][1] - m))
out(f'the equations other than 1771 come back to within {worst:.1f}')
t9 = noon + h / 24; ra_c = lagrange(t9, 1) / 3600; dec_c = lagrange(t9, 2) / 3600; ra_o = r71['ra']; dec_o = r71['dec'] + 4.0
out(f"1771, the row as it should read by his own ephemeris: computed less observed in right ascension {(ra_c - ra_o) * 3600:+.1f} (printed {r71['ra_co']:+.1f}), in declination {(dec_c - dec_o) * 3600:+.1f} (printed {r71['dec_co']:+.1f}); the constant of the equation {dlon(r71, (ra_c - ra_o) * 3600, (dec_c - dec_o) * 3600):+.1f} (printed {K[(1771, 12, 18)][1]:+.1f}; from the printed differences {G[(1771, 12, 18)]:+.1f})")
# the row of 1764: the declination's "computed less observed" is printed +2.8 where the row's own seconds need -2.8
r64 = [r for r in R if r['year'] == 1764][0]; out(f"1764: the constant from the differences as printed (+21.9 and +2.8): {dlon(r64, r64['ra_co'], r64['dec_co']):+.1f}; with -2.8, which the row's own seconds need: {dlon(r64, r64['ra_co'], -r64['dec_co']):+.1f}; his equation prints {K[(1764, 1, 15)][1]:+.1f}")
# the slip with a straight line between the two midnights instead of second differences
e17, e18 = [e for e in E if abs(e[0] - (noon - 0.5)) < 1e-6][0], [e for e in E if abs(e[0] - (noon + 0.5)) < 1e-6][0]; lin = lambda t: e18[1] + (t - e18[0]) * (e18[1] - e17[1]); out(f"1771, by a straight line between the midnights of the 17th and 18th: at the sighting {f(lin(noon + h / 24))}; at 9h 6m 53s before the midnight of the 18th {f(lin(noon + (12 - h) / 24))}")
out(f"1771: the right ascension falls by {e17[1] - e18[1]:.1f} seconds of arc a day there; 26.7 seconds are {26.7 / (e17[1] - e18[1]) * 24:.2f} hours of it; 9h 6m 53s less 2h 53m 7s is {(h - (12 - h)):.2f} hours")
# a straight line between the two rows that hold the sighting, in place of the curve through three: does it give his figures as well?
def line(t, col):
    near = sorted([e for e in E if abs(e[0] - t) < 6.0], key=lambda e: e[0]); lo = [e for e in near if e[0] <= t]; hi = [e for e in near if e[0] > t]
    if not lo: lo, hi = [hi[0]], [hi[1]]
    if not hi: lo, hi = [lo[-2]], [lo[-1]]
    a_, b_ = lo[-1], hi[0]; return a_[col] + (t - a_[0]) / (b_[0] - a_[0]) * (b_[col] - a_[col])
dl = []
for r in R:
    t = jdn(r['year'], r['month'], r['day']) + (r['h'] + r['m'] / 60 + r['s'] / 3600) / 24.0; dl.append(near60(r['ra_comp'] - secs(line(t, 1))))
ol = [abs(x) for i, x in enumerate(dl) if i != i71]; out(f"by a straight line between two rows instead: right ascension within 0.15 in {sum(x <= 0.15 for x in ol)} of the eighteen rows other than 1771 (the curve through three: {sum(x <= 0.15 for x in o)}); root mean square {np.sqrt(np.mean(np.square(ol))):.2f} (the curve: {np.sqrt(np.mean(np.square(o))):.2f}); the rows beyond 0.15: " + ', '.join(f"{R[i]['year']}-{R[i]['month']}-{R[i]['day']} {x:+.1f}" for i, x in enumerate(dl) if i != i71 and abs(x) > 0.15))
# the old-sightings piece's check on neighbouring nights: his provisional theory less the modern ephemeris, in right ascension on the sky
import csv
cmp71 = [c for c in csv.DictReader(open(H('~/oldsight/out/compare.tsv')), delimiter='\t') if c['year'] == '1771'][0]; cd = np.cos(np.radians(dec_o)); oe = float(cmp71['ra_on_sky'])
out(f"1771, his provisional theory less the modern ephemeris in right ascension on the sky: with the computed place as printed {r71['ra_co'] * cd + oe:+.1f}; as his ephemeris gives it {(ra_c - ra_o) * 3600 * cd + oe:+.1f} (the sighting itself stands {oe:+.1f} from the ephemeris; the run of the earlier rows: 34.9 in 1756, 20.9 in 1764, 10.7 to 11.7 in 1768 and 1769)")
# ---- added after the two readers' reports (13 December) ----
# (i) the table's own last two columns (computed less observed in longitude and latitude, data/lv77b.tsv) made again from its two differences
def dlat(r, ra_co, dec_co):
    eps = np.radians(23 + 28 / 60 + OBL[(r['year'], r['month'])] / 3600); dec_o = r['dec'] + (4.0 if r['year'] == 1771 else 0.0)
    return (lat(r['ra'] + ra_co / 3600, dec_o + dec_co / 3600, eps) - lat(r['ra'], dec_o, eps)) * 3600
B = {}
for l in open(H('~/slip1771/data/lv77b.tsv')):
    if l.startswith('#') or l.startswith('year'): continue
    c = l.rstrip('\n').split('\t'); B[(int(c[0]), int(c[1]), int(c[2]))] = (float(c[3]), float(c[4]) if c[4] else None)
assert len(B) == 19
out(); out("The table's own columns of computed less observed in longitude and in latitude (his page 129), made again from its differences in right ascension and declination: printed, made again")
el = []; eb = []
for r in R:
    k = (r['year'], r['month'], r['day']); pl, pb = B[k]
    if r['dec'] is None: out(f"    {k[0]} {k[1]:2d} {k[2]:2d}: longitude {pl:+6.1f} (no declination: {pl:+.1f} is {r['ra_co']:+.1f} times the cosine of the declination his ephemeris gives, {r['ra_co'] * np.cos(np.radians(lagrange(jdn(*k) + (r['h'] + r['m'] / 60 + r['s'] / 3600) / 24.0, 2) / 3600)):+.2f}; holding the latitude {G[k]:+.1f})"); continue
    ml = dlon(r, r['ra_co'], r['dec_co']); mb = dlat(r, r['ra_co'], r['dec_co']); el.append(pl - ml); eb.append(pb - mb)
    out(f"    {k[0]} {k[1]:2d} {k[2]:2d}: longitude {pl:+6.1f} {ml:+6.2f} | latitude {pb:+6.1f} {mb:+6.2f}")
out(f"longitude: {len(el)} rows with a declination; printed less made again within 0.10 in {sum(abs(x) <= 0.10 for x in el)}, the largest {max(abs(x) for x in el):.2f}; latitude: within 0.10 in {sum(abs(x) <= 0.10 for x in eb)} of {len(eb)}, the largest {max(abs(x) for x in eb):.2f}")
kk = []
for k in sorted(K):
    mem = groups[k] if k in groups else [g_ for g_ in G if abs((jdn(*g_) - jdn(*k))) <= 6 and len([1 for q in K if abs(jdn(*g_) - jdn(*q)) < abs(jdn(*g_) - jdn(*k))]) == 0]; kk.append(K[k][1] - np.mean([B[g_][0] for g_ in mem]))
out(f"the twelve constants of no. 78 less the mean of the table's own longitude column over the sightings each rests on: the largest {max(abs(x) for x in kk):.2f}")
out(f"1771, the latitude: printed {B[(1771, 12, 18)][1]:+.1f}; from the printed differences {dlat(r71, r71['ra_co'], r71['dec_co']):+.2f}; from the place his ephemeris gives {dlat(r71, (ra_c - ra_o) * 3600, (dec_c - dec_o) * 3600):+.1f}. The slip on the sky: {26.66 * np.cos(np.radians(dec_o)):.1f}")
# (ii) other moments for the row of 1771
hra = r71['ra'] / 15.0; tr = noon + hra / 24.0; v = lagrange(tr, 1); out(f"1771, the observed right ascension read as a time ({int(hra)}h {int(hra * 60 % 60)}m {hra * 3600 % 60:.1f}s after noon): his ephemeris gives the right ascension {f(v)} (seconds {v % 60:.2f}); the time taken for its complement gives the seconds {lagrange(noon + (12 - h) / 24, 1) % 60:.2f}; he prints 21.0")
lo_, hi_ = noon + 1.0 / 24, noon + 5.0 / 24
for _ in range(60):
    mid = 0.5 * (lo_ + hi_)
    if lagrange(mid, 1) > e18[1] + 39.0: lo_ = mid
    else: hi_ = mid
tm = (0.5 * (lo_ + hi_) - noon) * 24; out(f"1771, the moment at which his ephemeris (the curve) gives exactly the printed 21.0: {int(tm)}h {int(tm * 60 % 60)}m {tm * 3600 % 60:.0f}s after noon, which is {int(round((h - tm) * 60)) // 60}h {int(round((h - tm) * 60)) % 60}m before the sighting")
out(f"1771, nine hours even before the midnight of the 18th by a straight line: {f(lin(noon + 3.0 / 24))} (seconds {lin(noon + 3.0 / 24) % 60:.2f})")
# (iii) his provisional theory less the modern ephemeris in latitude (the table's latitude column plus the sighting less the ephemeris)
CM = {(int(c['year']), int(c['month']), int(c['day'])): c for c in csv.DictReader(open(H('~/oldsight/out/compare.tsv')), delimiter='\t')}
run = [(k, B[k][1] + float(CM[k]['latitude'])) for k in sorted(B) if B[k][1] is not None and k[0] >= 1750]
out('his provisional theory less the modern ephemeris in latitude, sighting by sighting from 1750: ' + '; '.join(f"{k[0]}-{k[1]}-{k[2]}: {x:+.1f}" for k, x in run) + f"; 1771 with the place his ephemeris gives: {dlat(r71, (ra_c - ra_o) * 3600, (dec_c - dec_o) * 3600) + float(CM[(1771, 12, 18)]['latitude']):+.1f}")
l64 = dlat(r64, r64['ra_co'], -r64['dec_co']) + float(CM[(1764, 1, 15)]['latitude']); out(f"1764, the same in latitude with the declination's difference as the row's own seconds need (-2.8): {l64:+.1f} (with +2.8 as printed, and as his latitude column has it: {B[(1764, 1, 15)][1] + float(CM[(1764, 1, 15)]['latitude']):+.1f}); the latitude column would read {dlat(r64, r64['ra_co'], -r64['dec_co']):+.1f} where it prints {B[(1764, 1, 15)][1]:+.1f}")
out(f"the earlier piece's own figure (more.out (e): what is odd in his row of 1771 less the sighting's miss, -21.7) with the slip of 24.5 taken off: {-21.7 + 24.5:+.1f} (the seven rows from 1750 to 1769: within 2.1)")
with open(H('~/slip1771/out/replay77.tsv'), 'w') as g:
    g.write('year\tmonth\tday\tobserver\tra_printed_less_made_again\tdec_printed_less_made_again\n')
    for r, a_, b_ in zip(R, dra, ddec): g.write(f"{r['year']}\t{r['month']}\t{r['day']}\t{r['observer']}\t{a_:+.2f}\t{'' if b_ is None else f'{b_:+.2f}'}\n")
open(H('~/slip1771/out/replay77.out'), 'w').write('\n'.join(lines) + '\n')
