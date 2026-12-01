"""sheet2.py -- the statements of the second sealed sheet as a program: about the rows from 1 January 2013 on (unseen when this was
sealed), each returning (what was found, whether the statement came true).  "Between a and b" includes both ends.  The fit is
lib.py's, made on the second part alone; "at 2019.0" is that fit's value on 1 January 2019 with the seasons taken out.
FIRST holds the first part's figures, from score1.first-run.out and look1.out."""
import numpy as np
from lib import fit, window

START = 2013.0
FIRST = {'pco2_trend': 1.8049, 'pco2_line_2019': 380.8, 'ph_line_2019': 8.0623, 'temp_line_2019': 24.76, 'swing': 28.4, 'sal_level_2000': 35.0692}
def cut(t, d):
    m = t >= START
    return t[m], {k: v[m] for k, v in d.items()}
def at2019(r): return r['level'] + r['trend'] * 19.0

def s01(t, d): r = fit(t, d['pCO2calc_insitu']); return 'trend %+.4g per year (n %d; error widened %.2g)' % (r['trend'], r['n'], r['trend_se_ar']), 1.9 <= r['trend'] <= 3.0
def s02(t, d): r = fit(t, d['pCO2calc_insitu']); return 'trend %+.4g against the first part\'s %+.4g' % (r['trend'], FIRST['pco2_trend']), r['trend'] > FIRST['pco2_trend']
def s03(t, d): v = at2019(fit(t, d['pCO2calc_insitu'])); return '%.1f at 2019.0 against the first line\'s %.1f' % (v, FIRST['pco2_line_2019']), v > FIRST['pco2_line_2019']
def s04(t, d): v = at2019(fit(t, d['pCO2calc_insitu'])); return '%.1f at 2019.0' % v, 382 <= v <= 392
def s05(t, d): r = fit(t, d['pHcalc_insitu']); return 'trend %+.5f per year' % r['trend'], -0.0027 <= r['trend'] <= -0.0016
def s06(t, d): v = at2019(fit(t, d['pHcalc_insitu'])); return '%.4f at 2019.0 against the first line\'s %.4f' % (v, FIRST['ph_line_2019']), v < FIRST['ph_line_2019']
def s07(t, d): v = at2019(fit(t, d['aragsatcalc_insitu'])); return '%.3f at 2019.0' % v, 3.40 <= v <= 3.54
def s08(t, d): r = fit(t, d['pCO2calc_insitu']); return 'peak in month %d, swing %.3g' % (r['peak_month'], r['swing']), r['peak_month'] in (8, 9, 10) and 24 <= r['swing'] <= 40
def s09(t, d): r = fit(t, d['pCO2calc_insitu']); return 'swing %.3g against the first part\'s %.3g' % (r['swing'], FIRST['swing']), r['swing'] > FIRST['swing']
def s10(t, d): v = at2019(fit(t, d['temp'])); return '%.2f degrees at 2019.0 against the first line\'s %.2f' % (v, FIRST['temp_line_2019']), v >= FIRST['temp_line_2019'] + 0.2
def s11(t, d): v = at2019(fit(t, d['sal'])); return '%.3f at 2019.0 against the first part\'s level of %.3f' % (v, FIRST['sal_level_2000']), v > FIRST['sal_level_2000']
def s12(t, d): r = fit(t, d['nTA']); return 'trend %+.3g per year (error widened %.2g)' % (r['trend'], r['trend_se_ar']), r['trend'] > 0
def s13(t, d):
    bad = [y for y in (2013, 2014, 2015) if not (fit(*window(t, d['pHcalc_insitu'], y, y + 10))['trend'] < 0 and fit(*window(t, d['pCO2calc_insitu'], y, y + 10))['trend'] > 0)]
    return '%d of 3 windows the other way' % len(bad), not bad
def s14(t, d):
    up = [y for y in range(2013, 2021) if fit(*window(t, d['pHcalc_insitu'], y, y + 5))['trend'] >= 0]
    return '%d of 8 windows with pH not falling%s' % (len(up), (': from ' + ', '.join(map(str, up))) if up else ''), len(up) >= 1
def s15_all(t_all, d_all):
    """needs the WHOLE record: are its highest pCO2 and its lowest pH both found on or after 1 January 2021?"""
    p = d_all['pCO2calc_insitu']; h = d_all['pHcalc_insitu']
    tp = t_all[np.nanargmax(p)]; th = t_all[np.nanargmin(h)]
    return 'highest pCO2 %.1f at %.2f; lowest pH %.4f at %.2f' % (np.nanmax(p), tp, np.nanmin(h), th), tp >= 2021.0 and th >= 2021.0
def s16(t, d): p = d['pCO2calc_insitu']; k = int(np.nansum(p > 415)); return '%d cruises above 415; the highest %.1f' % (k, np.nanmax(p)), k >= 1
def s17(t, d):
    x = d['pHmeas_insitu'] - d['pHcalc_insitu']; x = x[~np.isnan(x)]
    return ('mean %+.4f, spread %.4f over %d cruises' % (x.mean(), x.std(ddof=1), len(x))) if len(x) else 'no cruise with both', len(x) > 0 and -0.006 <= x.mean() <= 0.003
def s18(t, d): r = fit(t, d['pCO2calc_insitu']); return 'spread of the leftovers %.3g' % r['sd'], 6 <= r['sd'] <= 11
def s19(t, d): r = fit(t, d['nDIC']); return 'trend %+.4g per year' % r['trend'], 0.9 <= r['trend'] <= 1.9

S = [('1', s01), ('2', s02), ('3', s03), ('4', s04), ('5', s05), ('6', s06), ('7', s07), ('8', s08), ('9', s09), ('10', s10), ('11', s11), ('12', s12), ('13', s13), ('14', s14),
     ('16', s16), ('17', s17), ('18', s18), ('19', s19)]
