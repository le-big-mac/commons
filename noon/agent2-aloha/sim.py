"""sim.py -- a ruler for the rules of the first sheet, not a forecast of the sea: made-up records at the real cruises' dates (the dates
alone are read from the product), with a trend, seasons and leftovers that I choose, put through the sheet's own program.
(1) Does the fit give back what was put in?  (2) Under made-up seas that differ only in their noise and in whether the rise speeds
up, how often do statements 12, 13 and 14 come true?  That tells how much those three statements can tell.
Usage: sim.py PRODUCT"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, decimal_year
import sheet1

rows = [l.rstrip('\r\n').split('\t') for l in open(sys.argv[1], encoding='utf-8', errors='replace')]
hi = next(i for i, r in enumerate(rows) if r and r[0] == 'cruise')
t = np.array([decimal_year(r[2]) for r in rows[hi + 1:] if r and r[0].strip()])        # the dates, and nothing else
t = t[t < 2013.0]
rng = np.random.default_rng(20261201)

def made(sd, r1, speedup):
    """a made-up pCO2 and the pH that goes with it: 350 at 2000, rising 1.85 a year (or 1.5 before 2001 and 2.2 after), a seasonal
    swing of about 30 with its top in September, leftovers of spread sd, alike from cruise to cruise with likeness r1"""
    base = 350 + (1.85 * (t - 2000) if not speedup else np.where(t < 2001, 1.5 * (t - 2001) + 1.85, 2.2 * (t - 2001) + 1.85))
    seas = 15 * np.cos(2 * np.pi * (t - 0.71))
    e = np.zeros(len(t)); z = rng.standard_normal(len(t)) * sd * np.sqrt(1 - r1 * r1)
    e[0] = rng.standard_normal() * sd
    for i in range(1, len(t)): e[i] = r1 * e[i - 1] + z[i]
    p = base + seas + e
    return {'pCO2calc_insitu': p, 'pHcalc_insitu': 8.085 - 0.39 * np.log10(p / 350)}

print('(1) what was put in against what the fit gives back (spread 8, likeness 0.4, no speeding up), five made-up records:')
for k in range(5):
    d = made(8, 0.4, False); r = fit(t, d['pCO2calc_insitu']); rp = fit(t, d['pHcalc_insitu'])
    print('    pCO2: trend %.3f (put in 1.85; its error as reckoned %.3f, widened %.3f), level %.1f (350), swing %.1f (30), top in month %d (9), spread %.1f (8); pH trend %.5f'
          % (r['trend'], r['trend_se'], r['trend_se_ar'], r['level'], r['swing'], r['peak_month'], r['sd'], rp['trend']))
print('(2) how often statements 12, 13 and 14 come true in 300 made-up records of each kind:')
f12 = dict(sheet1.S)['12']; f13 = dict(sheet1.S)['13']; f14 = dict(sheet1.S)['14']
for sd in (6, 9, 12):
    for r1 in (0.2, 0.5):
        for speed in (False, True):
            c = [0, 0, 0]; N = 300
            for k in range(N):
                d = made(sd, r1, speed)
                c[0] += f12(t, d)[1]; c[1] += f13(t, d)[1]; c[2] += f14(t, d)[1]
            print('    spread %2d, likeness %.1f, %-16s: 12 true in %3d, 13 in %3d, 14 in %3d of %d' % (sd, r1, 'speeding up' if speed else 'steady', c[0], c[1], c[2], N), flush=True)
