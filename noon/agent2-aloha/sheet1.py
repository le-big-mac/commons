"""sheet1.py -- the statements of the first sealed sheet as a program: each takes the record up to the end of 2012 (t, columns) and
returns (what was found, whether the statement came true).  "Between a and b" includes both ends.  The words and the odds are in
expectations-1.as-sealed.md; this file is sealed with it."""
import numpy as np
from lib import fit, window

END = 2013.0
def cut(t, d):
    m = t < END
    return t[m], {k: v[m] for k, v in d.items()}

def trend_between(col, a, b):
    def f(t, d):
        r = fit(t, d[col]); return '%+.5g per year (n %d)' % (r['trend'], r['n']), a <= r['trend'] <= b
    return f
def level_between(col, a, b):
    def f(t, d):
        r = fit(t, d[col]); return '%.5g at 2000.0' % r['level'], a <= r['level'] <= b
    return f

def s06(t, d): r = fit(t, d['pCO2calc_insitu']); return 'month %d' % r['peak_month'], r['peak_month'] in (8, 9, 10)
def s07(t, d): r = fit(t, d['pCO2calc_insitu']); return 'swing %.3g' % r['swing'], 20 <= r['swing'] <= 45
def s08(t, d): r = fit(t, d['temp']); return 'swing %.3g, month %d' % (r['swing'], r['peak_month']), 2.5 <= r['swing'] <= 4.5 and r['peak_month'] in (9, 10)
def s09(t, d): r = fit(t, d['pCO2calc_20C']); return 'month %d' % r['peak_month'], r['peak_month'] in (1, 2, 3, 4)
def s11(t, d): r = fit(t, d['sal']); return '%+.4g per year' % r['trend'], r['trend'] > 0
def s12(t, d):
    bad = []
    for y in range(1989, 2004):
        tp, yp = window(t, d['pHcalc_insitu'], y, y + 10); tc, yc = window(t, d['pCO2calc_insitu'], y, y + 10)
        if not (fit(tp, yp)['trend'] < 0 and fit(tc, yc)['trend'] > 0): bad.append(y)
    return '%d of 15 windows the other way%s' % (len(bad), (': from ' + ', '.join(map(str, bad))) if bad else ''), not bad
def s13(t, d):
    up = [y for y in range(1989, 2009) if fit(*window(t, d['pHcalc_insitu'], y, y + 5))['trend'] >= 0]
    return '%d of 20 windows with pH not falling%s' % (len(up), (': from ' + ', '.join(map(str, up))) if up else ''), len(up) >= 1
def s14(t, d):
    a = fit(*window(t, d['pCO2calc_insitu'], 1988, 2001))['trend']; b = fit(*window(t, d['pCO2calc_insitu'], 2001, 2013))['trend']
    return 'first part %+.3g, second part %+.3g per year' % (a, b), b > a
def s15(t, d):
    x = d['pHmeas_insitu'] - d['pHcalc_insitu']; x = x[~np.isnan(x)]
    return 'mean %+.4f, spread %.4f over %d cruises' % (x.mean(), x.std(ddof=1), len(x)), abs(x.mean()) <= 0.01 and x.std(ddof=1) <= 0.015
def s19(t, d): r = fit(t, d['pCO2calc_insitu']); return 'spread of the leftovers %.3g' % r['sd'], 5 <= r['sd'] <= 12
def s20(t, d): r = fit(t, d['pHcalc_insitu']); return 'swing %.3g' % r['swing'], 0.015 <= r['swing'] <= 0.045

S = [
 ('1', trend_between('pCO2calc_insitu', 1.6, 2.1)), ('2', trend_between('pHcalc_insitu', -0.0021, -0.0016)),
 ('3', trend_between('aragsatcalc_insitu', -0.012, -0.006)), ('4', trend_between('nDIC', 0.8, 1.4)), ('5', trend_between('nTA', -0.15, 0.15)),
 ('6', s06), ('7', s07), ('8', s08), ('9', s09), ('10', trend_between('temp', -0.02, 0.02)), ('11', s11), ('12', s12), ('13', s13), ('14', s14), ('15', s15),
 ('16', level_between('pHcalc_insitu', 8.07, 8.10)), ('17', level_between('aragsatcalc_insitu', 3.5, 3.9)), ('18', level_between('pCO2calc_insitu', 340, 362)),
 ('19', s19), ('20', s20),
]
