# more.py (AFTERWARDS; none of it was on the sheet): from out/compare.tsv and the table itself.
#   (a) Le Verrier's seven equations for the old sightings (his page 240) and the limits he set himself for them
#   (b) the declinations, and the longitudes reckoned from right ascension and declination together
#   (c) a check of the typing and of the comparison at once: his provisional theory less the ephemeris, row by row,
#       which should change smoothly and so be nearly the same on neighbouring nights
#   (d) what is odd in Adams's eight figures for the old sightings beside the sightings' own errors
import numpy as np, os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check77 import rows
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
C = list(csv.DictReader(open(H('~/oldsight/out/compare.tsv')), delimiter='\t')); R = rows(); assert len(C) == len(R) == 19
e = np.array([float(c['longitude_by_ra']) for c in C]); eb = np.array([float(c['longitude_by_both']) for c in C]); dd = np.array([float(c['declination']) for c in C]); dra = np.array([float(c['ra_on_sky']) for c in C])
yr = np.array([r['year'] for r in R]); mo = np.array([r['month'] for r in R]); who = np.array([r['observer'] for r in R]); rms = lambda v: float(np.sqrt(np.nanmean(np.square(v))))
out("(a) Le Verrier's seven equations for the old sightings (his page 240): the mean error of the sightings each rests on (longitude by right ascension, seconds), and the limit he set for the equation")
EQ = (('(1) 1690, one sighting of Flamsteed', yr == 1690, 25), ('(2) 1712 and 1715, four of Flamsteed', (yr == 1712) | (yr == 1715), 15), ('(3) 1750, two of Lemonnier', yr == 1750, 15), ('(4) 1753 and 1756, Bradley and Mayer', (yr == 1753) | (yr == 1756), 10), ('(5) 1764, one of Lemonnier', yr == 1764, 15), ('(6) 1768 and 1769, eight of Lemonnier', (yr == 1768) | (yr == 1769), 10), ('(7) 1771, one of Lemonnier', yr == 1771, 15))
inside = 0
for name, sel, lim in EQ:
    m = e[sel].mean(); inside += abs(m) <= lim; out(f'    {name:40s} {int(sel.sum())} sightings   mean {m:+6.1f}   his limit {lim}   {"inside" if abs(m) <= lim else "OUTSIDE"}')
out(f'    inside his own limit: {inside} of 7; the root mean square of the seven means {rms([e[sel].mean() for _, sel, _ in EQ]):.1f}')
out('(b) the declinations less the ephemeris (18 sightings; the row of 1771 with 16 degrees): root mean square ' + f'{rms(dd):.1f}; Flamsteed {rms(dd[who == "Flamsteed"]):.1f}, Lemonnier {rms(dd[who == "Lemonnier"]):.1f}, Mayer {dd[who == "Mayer"][0]:+.1f}; the right ascensions on the sky (19): {rms(dra):.1f}; the longitudes from both together (18): {rms(eb):.1f}, by right ascension the same 18: {rms(e[~np.isnan(eb)]):.1f}')
out('(c) his provisional theory less the ephemeris, in right ascension on the sky (the page\'s "computed less observed" plus the observed less the ephemeris), row by row:')
t = np.array([r['ra_co'] * np.cos(np.radians((r['dec'] + (4.0 if r['year'] == 1771 else 0.0)) if r['dec'] is not None else -10.0)) for r in R]) + dra          # the declination of 1771 with 16 degrees for the printed 12
out('    ' + '; '.join(f"{r['year']}-{r['month']}-{r['day']}: {v:+.1f}" for r, v in zip(R, t)))
j69 = (yr == 1769) | ((yr == 1768)); f15 = yr == 1715
f50 = yr == 1750
out(f'    the eight nights of December 1768 and January 1769 agree to {t[j69].std(ddof=1):.2f} second (from {t[j69].min():+.1f} to {t[j69].max():+.1f}), where the sightings\' own errors there scatter by {e[j69].std(ddof=1):.1f}; the three of 1715 run from {t[f15].min():+.1f} to {t[f15].max():+.1f} (a spread of {t[f15].max() - t[f15].min():.1f}); the two of 1750 are {t[f50].max() - t[f50].min():.1f} apart; six rows stand alone in their year')
out(f'    the four of 1750 to 1756 (Lemonnier\'s two of 1750, Bradley, Mayer): root mean square {rms(e[(yr >= 1750) & (yr <= 1756)]):.1f}, the largest {np.abs(e[(yr >= 1750) & (yr <= 1756)]).max():.1f}; the nineteen without the sighting of 1771: {rms(e[yr != 1771]):.1f}; Lemonnier\'s twelve without it: {rms(e[(who == "Lemonnier") & (yr != 1771)]):.1f}; the middle one of the nineteen sizes: {np.median(np.abs(e)):.1f}; beyond 7 seconds: {int((np.abs(e) > 7).sum())}; beyond 10: {int((np.abs(e) > 10).sum())}')
out("(d) what is odd in Adams's eight figures for the old sightings (observed less theory, his figure less the figure with no errors, Uranus's corrections out; from ~/series/out/parts2-1.out) beside the sightings' own errors (the mean of the sightings of that date)")
import re
p = open(H('~/series/out/parts2-1.out')).read(); odd = [float(x) for x in re.search(r"the old sightings' part after that fit: (.*)", p).group(1).split()]
AD = ((1712, yr == 1712), (1715, (yr == 1715) & (mo == 3)), (1750, yr == 1750), (1753, yr == 1753), (1756, yr == 1756), (1764, yr == 1764), (1769, (yr == 1769) | (yr == 1768)), (1771, yr == 1771))
diff = []
for (y, sel), o in zip(AD, odd):
    m = e[sel].mean(); diff.append(o - m); out(f'    {y}: odd in his figure {o:+6.1f}; the sightings\' error {m:+6.1f} ({int(sel.sum())}); his figure stands {o - m:+6.1f} from the sighting')
out(f'    the six from 1750 to 1771: his figures stand {np.mean(diff[2:]):+.1f} from the sightings on the mean (from {min(diff[2:]):+.1f} to {max(diff[2:]):+.1f}); Flamsteed\'s two: {diff[0]:+.1f} and {diff[1]:+.1f}')
# (d2) the same with the old sightings weighed otherwise in fitting Uranus's corrections out of his figures (the oddness hangs on that fit)
sys.path.insert(0, H('~/series/src')); os.environ['HYP'] = '1'
import fit2
Wk = fit2.W2(list(fit2.EARLY_V), 7.0, 1); Sx = Wk.S; dfull = Wk.y8 - Sx.y; dmn = dfull * Wk.fac; B4 = Wk.B / Wk.w[:, None]
out('(d2) the same as the old sightings are weighed in fitting Uranus\'s corrections: weighed at (seconds) | his figure less the sighting, 1712, 1715 | the six of 1750 to 1771: mean, from, to | Flamsteed\'s two less that mean | 1712 less 1715')
for name, sg in (('7 (my weights)', 7.0), ('14', 14.0), ('28', 28.0), ('not at all', None)):
    w = 1.0 / (np.r_[np.full(8, sg if sg else 1e9), np.full(21, 1.5)] * Wk.fac); c = np.linalg.lstsq(B4 * w[:, None], dmn * w, rcond=None)[0]; lt = (dmn - B4 @ c) / Wk.fac; df = [lt[i] - e[sel].mean() for i, (y, sel) in enumerate(AD)]
    out(f'    {name:16s} | {df[0]:+6.1f} {df[1]:+6.1f} | {np.mean(df[2:]):+6.1f} {min(df[2:]):+6.1f} {max(df[2:]):+6.1f} | {df[0] - np.mean(df[2:]):+6.1f} {df[1] - np.mean(df[2:]):+6.1f} | {df[0] - df[1]:+5.1f}')
# (e) Le Verrier's own figures for the same sightings (the second piece's look D2: what is odd in his twelve early rows, observed less computed) beside the sightings' errors
ld = open(H('~/leverrier/after/looks-D.out')).read(); LVO = {int(m.group(1)): [float(x) for x in m.group(2).split(',')] for m in re.finditer(r'^\s+(\d{4}): Adams\s+[+-][\d.]+; Le Verrier (.*)$', ld, re.M)}; LVO[1690] = [float(re.search(r'\(his 1690: ([+-][\d.]+)\)', ld).group(1))]
GR = {1690: [yr == 1690], 1712: [yr == 1712], 1715: [(yr == 1715) & (mo == 3), (yr == 1715) & (mo == 4)], 1750: [(yr == 1750) & (mo == 10), (yr == 1750) & (mo == 12)], 1753: [yr == 1753], 1756: [yr == 1756], 1764: [yr == 1764], 1769: [yr == 1768, yr == 1769], 1771: [yr == 1771]}
out("(e) Le Verrier's own figures for the old sightings (what is odd in his early rows, from the second piece's look) less the sightings' errors (the mean of the sightings a row rests on):")
dl = {}
for y in (1690, 1712, 1715, 1750, 1753, 1756, 1764, 1769, 1771):
    assert len(LVO[y]) == len(GR[y]), y; dl[y] = [o - e[g].mean() for o, g in zip(LVO[y], GR[y])]
out('    ' + '; '.join(f"{y}: {', '.join(f'{v:+.1f}' for v in dl[y])}" for y in dl))
mid = [v for y in (1750, 1753, 1756, 1764, 1769) for v in dl[y]]; fla = [v for y in (1690, 1712, 1715) for v in dl[y]]
out(f'    the seven rows from 1750 to 1769: within {max(abs(v) for v in mid):.1f} seconds; Flamsteed\'s four rows: within {max(abs(v) for v in fla):.1f}; the row of 1771: {dl[1771][0]:+.1f}')
open(H('~/oldsight/out/more.out'), 'w').write('\n'.join(lines) + '\n')
