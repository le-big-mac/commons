"""look1.py PRODUCT -- more looks at the part already scored (rows before 2013), made before the second sheet was written.
Nothing after 2012 is read: the rows are cut first."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load, fit, window
import sheet1
t, d = load(sys.argv[1]); t, d = sheet1.cut(t, d)
print('rows read: %d, the last at %.2f' % (len(t), t.max()))
for c in ('pCO2calc_insitu', 'pHcalc_insitu', 'aragsatcalc_insitu', 'temp', 'sal', 'nDIC', 'nTA', 'DIC', 'TA', 'pCO2calc_20C'):
    r = fit(t, d[c])
    print('%-19s trend %+.5g (error %.2g, widened %.2g; likeness of leftovers %.2f)  level at 2000 %.6g  swing %.4g  peak month %d  spread %.3g' % (c, r['trend'], r['trend_se'], r['trend_se_ar'], r['r1'], r['level'], r['swing'], r['peak_month'], r['sd']))
print('by stretches of six years, the trends:')
for a in (1989, 1995, 2001, 2007):
    row = []
    for c in ('pCO2calc_insitu', 'pHcalc_insitu', 'sal', 'temp', 'nDIC', 'nTA'):
        row.append('%s %+.4g' % (c.replace('calc_insitu', ''), fit(*window(t, d[c], a, a + 6))['trend']))
    print('   %d to %d: %s' % (a, a + 5, '; '.join(row)))
rp = fit(t, d['pCO2calc_insitu']); rh = fit(t, d['pHcalc_insitu']); ra = fit(t, d['aragsatcalc_insitu']); rt = fit(t, d['temp'])
for yr in (2013.0, 2019.0, 2025.0):
    print('the first part\'s lines carried on to %.1f: pCO2 %.1f, pH %.4f, aragonite %.3f, temperature %.2f' % (yr, rp['level'] + rp['trend'] * (yr - 2000), rh['level'] + rh['trend'] * (yr - 2000), ra['level'] + ra['trend'] * (yr - 2000), rt['level'] + rt['trend'] * (yr - 2000)))
p = d['pCO2calc_insitu']; h = d['pHcalc_insitu']
print('highest pCO2 of any cruise before 2013: %.1f at %.2f; lowest pH: %.4f at %.2f' % (np.nanmax(p), t[np.nanargmax(p)], np.nanmin(h), t[np.nanargmin(h)]))
x = d['pHmeas_insitu'] - d['pHcalc_insitu']; ok = ~np.isnan(x)
print('pH measured less calculated: %d cruises from %.2f to %.2f' % (ok.sum(), t[ok].min(), t[ok].max()))
