"""salt.py PRODUCT MLO -- after the fact (both sheets were scored and the whole record looked at before this was written): does the
sea's rise in a stretch of five years, less the air's, go with the change in its salt?  A straight line is fitted to the twenty
windows that lie before 2013 and then held against the eight windows from 2013 on, which had no part in fitting it."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, window
t, d = load(sys.argv[1])
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
ys = sorted(mlo)
def air(tt): return np.interp(tt, [y + 0.5 for y in ys], [mlo[y] for y in ys]) * (1 - 0.0306)
def win(y):
    p = fit(*window(t, d['pCO2calc_insitu'], y, y + 5))['trend']; s = fit(*window(t, d['sal'], y, y + 5))['trend']; T = fit(*window(t, d['temp'], y, y + 5))['trend']
    return s, p - (air(y + 5) - air(y)) / 5, T
A = np.array([win(y) for y in range(1989, 2009)]); B = np.array([win(y) for y in range(2013, 2021)])
k, c = np.polyfit(A[:, 0], A[:, 1], 1); r = np.corrcoef(A[:, 0], A[:, 1])[0, 1]
print('twenty windows of five years before 2013: the sea\'s rise less the air\'s against the trend of salinity: likeness (r) %.2f;' % r)
print('   the line: %.1f microatmospheres a year for each unit of salinity a year, and %+.2f when the salt does not change' % (k, c))
pred = k * B[:, 0] + c; err = B[:, 1] - pred
print('eight windows from 2013 on, held against that line:')
for y, (s, e, T), pr in zip(range(2013, 2021), B, pred):
    print('   %d to %d: salinity %+.3f a year; the sea less the air %+.2f; the line says %+.2f' % (y, y + 4, s, e, pr))
print('   likeness between what the line says and what was found: %.2f; the line leaves a spread of %.2f where the windows themselves spread %.2f' % (np.corrcoef(pred, B[:, 1])[0, 1], np.sqrt((err ** 2).mean()), B[:, 1].std()))
rT = np.corrcoef(A[:, 2], A[:, 1])[0, 1]
print('for comparison, before 2013: the same against the trend of temperature: likeness %.2f' % rT)
# what a change of salt alone would do, by the product's own numbers: pCO2 against salinity among the leftovers
rp = fit(t, d['pCO2calc_insitu']); rs = fit(t, d['sal'])
from lib import design
ok = ~np.isnan(d['pCO2calc_insitu']) & ~np.isnan(d['sal'])
resp = d['pCO2calc_insitu'][ok] - design(t[ok]) @ rp['beta']; ress = d['sal'][ok] - design(t[ok]) @ rs['beta']
kk = np.polyfit(ress, resp, 1)[0]
print('cruise by cruise, the leftovers of pCO2 against the leftovers of salinity (season and trend taken out of both): likeness %.2f; %.1f microatmospheres for each unit of salinity' % (np.corrcoef(ress, resp)[0, 1], kk))
