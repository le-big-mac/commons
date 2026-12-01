"""heat.py PRODUCT -- a look made AFTER both sheets were scored and after salt.py: why is the sea's CO2 at one cruise no nearer its
salt (likeness 0.03) when over five years the two go together?  The thought: at one cruise the warmth of the water decides.
For each quantity the season and the straight trend are taken out (lib.fit) and what is left over is compared, cruise by cruise.
The lines are fitted on the cruises before 2013 and then held against the cruises from 2013 on, whose leftovers no line here has seen.
What it printed (heat.first-run.out): the thought was wrong.  At one cruise the CO2 goes with neither.  Three lines were then added, on
the carbon that colder water holds (CO2 reckoned at a fixed 20 degrees, and the dissolved carbon at a fixed salinity)."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, design
t, d = load(sys.argv[1])
def left(tt, y):
    r = fit(tt, y); return y - design(tt) @ r['beta']
def part(lo, hi):
    m = (t >= lo) & (t < hi) & ~np.isnan(d['pCO2calc_insitu']) & ~np.isnan(d['temp']) & ~np.isnan(d['sal']) & ~np.isnan(d['pCO2calc_20C']) & ~np.isnan(d['nDIC'])
    tt = t[m]
    return {k: left(tt, d[k][m]) for k in ('pCO2calc_insitu', 'pCO2calc_20C', 'temp', 'sal', 'nDIC')}, d['pCO2calc_insitu'][m].mean(), int(m.sum())
A, meanA, nA = part(1988, 2013); B, meanB, nB = part(2013, 2026)
r = lambda x, y: float(np.corrcoef(x, y)[0, 1])
ok = ~np.isnan(d['pCO2calc_insitu']) & ~np.isnan(d['pCO2calc_20C']) & ~np.isnan(d['temp'])
k = np.log(d['pCO2calc_insitu'][ok] / d['pCO2calc_20C'][ok]) / (d['temp'][ok] - 20)
print('what warmth alone does, from the product\'s own two columns (CO2 at the sea\'s temperature and at 20 degrees, %d cruises): %.2f in 100 for each degree (from %.2f to %.2f)' % (ok.sum(), 100 * k.mean(), 100 * k.min(), 100 * k.max()))
print('before 2013 (%d cruises), leftovers cruise by cruise:' % nA)
print('  CO2 in the sea against temperature: likeness %.2f; %.1f microatmospheres a degree, which is %.1f in 100 of the mean %.0f' % (
    r(A['pCO2calc_insitu'], A['temp']), np.polyfit(A['temp'], A['pCO2calc_insitu'], 1)[0], 100 * np.polyfit(A['temp'], A['pCO2calc_insitu'], 1)[0] / meanA, meanA))
print('  CO2 in the sea against salinity: likeness %.2f' % r(A['pCO2calc_insitu'], A['sal']))
print('  temperature against salinity: likeness %.2f; %.2f degrees for each unit of salinity' % (r(A['temp'], A['sal']), np.polyfit(A['sal'], A['temp'], 1)[0]))
print('  CO2 reckoned at a fixed 20 degrees against salinity: likeness %.2f; %.1f microatmospheres for each unit of salinity' % (
    r(A['pCO2calc_20C'], A['sal']), np.polyfit(A['sal'], A['pCO2calc_20C'], 1)[0]))
print('  CO2 reckoned at a fixed 20 degrees against temperature: likeness %.2f; %.1f microatmospheres a degree, which is %.1f in 100 of the mean' % (
    r(A['pCO2calc_20C'], A['temp']), np.polyfit(A['temp'], A['pCO2calc_20C'], 1)[0], 100 * np.polyfit(A['temp'], A['pCO2calc_20C'], 1)[0] / d['pCO2calc_20C'][(t < 2013) & ~np.isnan(d['pCO2calc_20C'])].mean()))
print('  dissolved carbon at a fixed salinity against temperature: likeness %.2f; %.1f micromoles a kilogram for each degree' % (r(A['nDIC'], A['temp']), np.polyfit(A['temp'], A['nDIC'], 1)[0]))
print('  the same from 2013 on: CO2 against temperature %.2f, against salinity %.2f; CO2 at 20 degrees against temperature %.2f; temperature against salinity %.2f' % (
    r(B['pCO2calc_insitu'], B['temp']), r(B['pCO2calc_insitu'], B['sal']), r(B['pCO2calc_20C'], B['temp']), r(B['temp'], B['sal'])))
X = np.stack([A['temp'], A['sal']], axis=1); co, *_ = np.linalg.lstsq(X, A['pCO2calc_insitu'], rcond=None)
print('  both together: CO2 = %.1f for each degree and %.1f for each unit of salinity; what is left has a spread of %.1f where the leftovers themselves spread %.1f' % (
    co[0], co[1], (A['pCO2calc_insitu'] - X @ co).std(), A['pCO2calc_insitu'].std()))
pred = co[0] * B['temp'] + co[1] * B['sal']
print('from 2013 on (%d cruises), held against that line: likeness between what the line says and what was found %.2f; what is left has a spread of %.1f where the leftovers themselves spread %.1f' % (
    nB, r(pred, B['pCO2calc_insitu']), (B['pCO2calc_insitu'] - pred).std(), B['pCO2calc_insitu'].std()))
print('  the same with temperature alone: likeness %.2f; with salinity alone: likeness %.2f' % (r(co[0] * B['temp'], B['pCO2calc_insitu']), r(B['sal'], B['pCO2calc_insitu'])))
print('  a broken copy, the cruises\' leftovers of temperature and salt shuffled among themselves (300 shuffles): likeness at most %.2f' % max(
    abs(r(co[0] * B['temp'][p] + co[1] * B['sal'][p], B['pCO2calc_insitu'])) for p in (np.random.default_rng(s).permutation(nB) for s in range(300))))
