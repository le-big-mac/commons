# A look made AFTER the sealed scoring and after seeing the countries' histograms (after/hist-countries.png): is the peak lopsided, and how far north does the surplus reach?
# For a set of outlines: the count at d degrees north of east less the count at d degrees south of east, in five-degree steps of d, as shares in a thousand of the peak's count
# (the peak's count: the outlines within 45 degrees of east less the floor taken from within 30 degrees of north-south).  A flat floor cancels in every difference.
#   look2.py > look2.out       (no dates are read)
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/src')); import ostat, score_orient as so
rows = so.read_all(os.path.expanduser('~/orient/out/axes')); az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); ctry = np.array([r['country'] for r in rows])
def profile(a):
    h = ostat.hist(a); peak = h[45:135].sum() - 90.0 * (h[:30].sum() + h[150:].sum()) / 60.0; ex = [(h[90 - d - 5:90 - d].sum() - h[90 + d:90 + d + 5].sum()) for d in range(0, 60, 5)]
    north = h[45:90].sum() - 45.0 * (h[:30].sum() + h[150:].sum()) / 60.0; return peak, [1000.0 * e / peak for e in ex], north / peak
print('surplus north of east over south of east at the same distance from east, in thousandths of the peak; distances 0-5, 5-10, ... 55-60 degrees')
print(f'{"set":34s} {"rows":>7s} {"peak":>7s}  north share  ' + ' '.join(f'{d:>4d}' for d in range(0, 60, 5)) + '   surplus within 30, beyond 30')
def show(name, k):
    if k.sum() < 1500: return
    peak, ex, ns = profile(az[k]); print(f'{name:34s} {int(k.sum()):7d} {peak:7.0f}     {ns:.3f}     ' + ' '.join(f'{e:4.0f}' for e in ex) + f'   {sum(ex[:6]):5.0f} {sum(ex[6:]):5.0f}')
show('all', np.ones(len(az), bool))
for a, b in ((35, 42), (42, 46), (46, 50), (50, 54), (54, 58), (58, 72)): show(f'latitude {a} to {b}', (lat >= a) & (lat < b))
for c in so.COUNTRIES: show(c, ctry == c)
print('\nwhat a rule would give at latitude 50, in the same units (made-up churches: 200,000 on the rule, no floor)')
rng = np.random.default_rng(3)
for name, a in (('a normal peak 3.7 north of east, s.d. 15.5', rng.normal(86.3, 15.5, 200000)), ('a normal peak on east, s.d. 10', rng.normal(90, 10, 200000)),
                ('sunrise on an Easter of 1000-1499, 5 of scatter', ostat.rise(np.full(200000, 50.0), rng.choice(ostat.EASTER_DEC, 200000)) + rng.normal(0, 5, 200000)),
                ('half on east (s.d. 8), half Easter sunrise', np.r_[rng.normal(90, 8, 100000), ostat.rise(np.full(100000, 50.0), rng.choice(ostat.EASTER_DEC, 100000)) + rng.normal(0, 5, 100000)]),
                ('sunrise on 21 March 1200, 10 of scatter', np.full(200000, 90 - ostat.equinox_offset(50.0)) + rng.normal(0, 10, 200000))):
    peak, ex, ns = profile(a % 180); print(f'{name:50s} north share {ns:.3f}   ' + ' '.join(f'{e:4.0f}' for e in ex) + f'   {sum(ex[:6]):5.0f} {sum(ex[6:]):5.0f}')
