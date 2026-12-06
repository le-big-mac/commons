"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole, from the bands of unround.py (windows of 9
and of 15 days):  (1) how much a circle rounded to the minute, by itself, makes a day's left-over go with the next
day's (the year's own circle, 400 starting fractions), beside the book's figure;  (2) the spread of the bands'
middles (the place behind the print less the circle);  (3) the two years' middles set against each other on the
same day of the year, and with 1498 moved on by a few days.     usage: two_years.py OUT.json"""
import sys, json
import numpy as np
R = '/home/agent3/regio-year/'; out = {}
for W in (9, 15):
    U = json.load(open('unround-%d.json' % W)); o = {}
    for y in (1498, 1493):
        fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; e = fit['e']; t = np.arange(365.0); L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point'])
        m = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))); rng = np.random.default_rng(y); cs = []
        for _ in range(400):
            x = m + rng.uniform(0, 1); u = np.round(x) - x; cs.append(float(np.corrcoef(u[:-1], u[1:])[0, 1]))
        res = U[str(y)]['res']; ks = sorted(int(k) for k in res); pr = np.array([(res[str(k)], res[str(k + 1)]) for k in ks if str(k + 1) in res])
        lo, hi = U[str(y)]['lo'], U[str(y)]['hi']; mid = np.array([np.nan if lo[d] is None else (lo[d] + hi[d]) / 2 for d in range(365)]); wid = np.array([np.nan if lo[d] is None else hi[d] - lo[d] for d in range(365)])
        o[str(y)] = {'rounding_alone': float(np.mean(cs)), 'rounding_alone_range': [float(np.min(cs)), float(np.max(cs))], 'book': float(np.corrcoef(pr[:, 0], pr[:, 1])[0, 1]), 'days_with_band': int((~np.isnan(mid)).sum()), 'band_width_median': float(np.nanmedian(wid)), 'middles_spread': float(np.nanstd(mid))}
        print('windows of %d days, %d: a circle rounded to the minute by itself makes a day go with the next at %+.2f (from %+.2f to %+.2f); the book has %+.2f; %d days have a band, %.2f wide at the median; the middles spread by %.2f minutes of arc' % (W, y, o[str(y)]['rounding_alone'], np.min(cs), np.max(cs), o[str(y)]['book'], o[str(y)]['days_with_band'], o[str(y)]['band_width_median'], o[str(y)]['middles_spread']))
        o[str(y)]['mid'] = [None if np.isnan(v) else float(v) for v in mid]
    A = np.array([np.nan if v is None else v for v in o['1498']['mid']]); B = np.array([np.nan if v is None else v for v in o['1493']['mid']]); lg = {}
    for lag in range(-10, 11, 2):
        x = A[max(0, lag):365 + min(0, lag)]; z = B[max(0, -lag):365 - max(0, lag)]; ok = ~np.isnan(x) & ~np.isnan(z); lg[str(lag)] = [float(np.corrcoef(x[ok], z[ok])[0, 1]), int(ok.sum())]
    o['together'] = lg; print('windows of %d days: the two years\' middles on the same day go together at %+.2f (%d days); with 1498 moved on by so many days: ' % (W, lg['0'][0], lg['0'][1]) + '; '.join('%+d: %+.2f' % (int(k), v[0]) for k, v in lg.items()))
    for y in ('1498', '1493'): del o[y]['mid']
    out[str(W)] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
