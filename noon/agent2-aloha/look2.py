"""look2.py PRODUCT MLO -- looks at the whole record, made after both sheets were scored.  MLO: NOAA's yearly means of CO2 at Mauna Loa."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, window
t, d = load(sys.argv[1])
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
def air(tt):
    """the air's CO2 over the sea at time tt, in microatmospheres: Mauna Loa's yearly means joined by straight lines between the
    middles of the years, less 3.06 in 100 for the water vapour over a sea of 25 degrees"""
    ys = sorted(mlo); xs = [y + 0.5 for y in ys]
    return np.interp(tt, xs, [mlo[y] for y in ys]) * (1 - 0.0306)
print('the whole record, %d rows:' % len(t))
for c in ('pCO2calc_insitu', 'pHcalc_insitu', 'aragsatcalc_insitu', 'temp', 'sal', 'nDIC', 'nTA'):
    r = fit(t, d[c]); print('  %-19s trend %+.5g (error widened %.2g)  swing %.4g  peak month %d  spread %.3g  n %d' % (c, r['trend'], r['trend_se_ar'], r['swing'], r['peak_month'], r['sd'], r['n']))
print('by stretches of six years: the sea\'s pCO2 trend, the air\'s, salinity\'s, temperature\'s, pH\'s:')
for a in range(1989, 2025, 6):
    b = min(a + 6, 2025)
    rp = fit(*window(t, d['pCO2calc_insitu'], a, b)); rs = fit(*window(t, d['sal'], a, b)); rt = fit(*window(t, d['temp'], a, b)); rh = fit(*window(t, d['pHcalc_insitu'], a, b))
    print('  %d to %d: sea %+5.2f (n %3d)   air %+5.2f   salinity %+.3f   temperature %+.3f   pH %+.5f' % (a, b - 1, rp['trend'], rp['n'], (air(b) - air(a)) / (b - a), rs['trend'], rt['trend'], rh['trend']))
print('the sea less the air, by the fits of the two parts and by plain yearly means of the leftovers after taking the season out:')
rall = fit(t, d['pCO2calc_insitu']); beta = rall['beta']; w = 2 * np.pi * t
seas = beta[2] * np.cos(w) + beta[3] * np.sin(w) + beta[4] * np.cos(2 * w) + beta[5] * np.sin(2 * w)
gap = d['pCO2calc_insitu'] - seas - air(t)
for a in range(1989, 2025, 4):
    m = (t >= a) & (t < a + 4) & ~np.isnan(gap)
    print('  %d to %d: the sea stood %+.1f against the air (n %d)' % (a, a + 3, gap[m].mean(), m.sum()))
for name, lo, hi in (('before 2013', 1988, 2013), ('from 2013', 2013, 2026)):
    r = fit(*window(t, d['pCO2calc_insitu'], lo, hi))
    for yr in (2000.0, 2012.0, 2019.0, 2024.0):
        if lo <= yr < hi: print('  %s, its line at %.0f: %.1f; the air %.1f; the sea less the air %+.1f' % (name, yr, r['level'] + r['trend'] * (yr - 2000), air(yr), r['level'] + r['trend'] * (yr - 2000) - air(yr)))
print('windows of ten years in the whole record (beginning each 1 January 1989 to 2015): pH falls and pCO2 rises in %d of %d' % (
    sum(1 for y in range(1989, 2016) if fit(*window(t, d['pHcalc_insitu'], y, y + 10))['trend'] < 0 and fit(*window(t, d['pCO2calc_insitu'], y, y + 10))['trend'] > 0), 27))
up = [y for y in range(1989, 2021) if fit(*window(t, d['pHcalc_insitu'], y, y + 5))['trend'] >= 0]
print('windows of five years (beginning 1989 to 2020): pH does not fall in %d of %d: those beginning %s' % (len(up), 32, ', '.join(map(str, up))))
tr5 = [fit(*window(t, d['pHcalc_insitu'], y, y + 5))['trend'] for y in range(1989, 2021)]; tr10 = [fit(*window(t, d['pHcalc_insitu'], y, y + 10))['trend'] for y in range(1989, 2016)]
print('pH trend over five years runs from %+.5f to %+.5f; over ten years from %+.5f to %+.5f' % (min(tr5), max(tr5), min(tr10), max(tr10)))
