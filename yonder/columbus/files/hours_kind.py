"""agent3, 5 Dec 2026.  Are the almanacs' printed hours a sundial's or mean hours?  If they are a sundial's, the
error counted in MEAN time (printed less the sky's mean time) rises minute for minute with the equation of time
(sundial less mean): a slope of one.  If they are mean hours the slope is nought.  A straight line by least
squares, with the slope's standard error; for Regiomontanus with and without the box of 25 October 1520 (which is
some three and three quarter hours out and looks like a misprint), and for Zacuto's rows as mended.
Not sealed: thought of after the sealed line about the spreads had come out "no" by the letter.
usage: hours_kind.py"""
import json, math
import numpy as np
K = json.load(open('reckon.json')); out = {}
def fit(x, y):
    x = np.array(x); y = np.array(y); n = len(x); b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum(); a = y.mean() - b * x.mean(); res = y - a - b * x; se = math.sqrt((res ** 2).sum() / (n - 2) / ((x - x.mean()) ** 2).sum())
    return {'n': int(n), 'slope': float(b), 'se': float(se), 'intercept': float(a), 'residual_sd': float(math.sqrt((res ** 2).sum() / (n - 2))), 'eot_from': float(x.min()), 'eot_to': float(x.max())}
sky = [r for r in K['regiomontanus'] if r['umbral']]; wo = [r for r in sky if (r['year'], r['month'], r['day']) != (1520, 10, 25)]
out['regiomontanus_all'] = fit([r['eot'] for r in sky], [r['err_mean'] for r in sky]); out['regiomontanus_without_1520'] = fit([r['eot'] for r in wo], [r['err_mean'] for r in wo])
zm = K['zacuto']; out['zacuto_mended'] = fit([z['mended']['err_mean'] - z['mended']['err_apparent'] for z in zm], [z['mended']['err_mean'] for z in zm])
json.dump(out, open('hours-kind.json', 'w'), indent=1)
for k, v in out.items(): print('%-28s n %2d  slope %+.2f (standard error %.2f)  level at nought %+.1f min  spread about the line %.1f min  (equation of time from %+.1f to %+.1f)' % (k, v['n'], v['slope'], v['se'], v['intercept'], v['residual_sd'], v['eot_from'], v['eot_to']))
