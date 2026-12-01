"""lib.py -- reading the Hawaii Ocean Time-series surface CO2 product, and the one fit used throughout.

The product: https://hahana.soest.hawaii.edu/hot/hotco2/HOT_surface_CO2.txt (J. E. Dore; adapted from Dore et al. 2009).
One row for each cruise to Station ALOHA (22.75 N, 158 W), about ten a year since October 1988: the mean of the upper 30 m.

The fit: for a quantity y at times t (in years), by least squares,
    y = level + trend * (t - 2000) + a1 cos(2 pi t) + b1 sin(2 pi t) + a2 cos(4 pi t) + b2 sin(4 pi t).
"trend" is per year; "level" is the fitted value at 1 January 2000 with the seasons taken out; the seasonal cycle is the four
last terms: its swing is its highest less its lowest value over a year, its peak the month in which it is highest."""
import datetime
import numpy as np

MON = {m: i + 1 for i, m in enumerate(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])}
COLS = ['temp', 'sal', 'phos', 'sil', 'DIC', 'TA', 'nDIC', 'nTA', 'pHmeas_25C', 'pHmeas_insitu', 'pHcalc_25C', 'pHcalc_insitu',
        'pCO2calc_insitu', 'pCO2calc_20C', 'aragsatcalc_insitu', 'calcsatcalc_insitu', 'freeCO2_insitu', 'carbonate_insitu']

def decimal_year(s):
    d, m, y = s.strip().split('-')
    y = int(y); y += 1900 if y >= 88 else 2000
    dt = datetime.date(y, MON[m], int(d)); start = datetime.date(y, 1, 1); end = datetime.date(y + 1, 1, 1)
    return y + (dt - start).days / (end - start).days

def load(path):
    """returns t (decimal years) and a dict of arrays, NaN where the product has its mark for missing (below -900)"""
    rows = [l.rstrip('\r\n').split('\t') for l in open(path, encoding='utf-8', errors='replace')]
    hi = next(i for i, r in enumerate(rows) if r and r[0] == 'cruise'); hdr = rows[hi]
    data = [r for r in rows[hi + 1:] if r and r[0].strip()]
    t = np.array([decimal_year(r[hdr.index('date')]) for r in data])
    out = {}
    for c in COLS:
        v = np.array([float(r[hdr.index(c)]) for r in data]); v[v < -900] = np.nan; out[c] = v
    out['cruise'] = np.array([int(float(r[0])) for r in data])
    return t, out

def design(t):
    w = 2 * np.pi * t
    return np.stack([np.ones_like(t), t - 2000.0, np.cos(w), np.sin(w), np.cos(2 * w), np.sin(2 * w)], axis=1)

def fit(t, y):
    """the fit described above, on the rows where y is a number.  Returns a dict: n, trend, trend_se (as if the leftovers were
    independent), trend_se_ar (widened for the leftovers' likeness from one cruise to the next), level, swing, peak_month, sd."""
    ok = ~np.isnan(y); t = t[ok]; y = y[ok]
    X = design(t); beta, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ beta
    n = len(y); s2 = float(res @ res) / (n - 6); cov = s2 * np.linalg.inv(X.T @ X)
    r1 = float(np.corrcoef(res[:-1], res[1:])[0, 1]) if n > 3 else 0.0
    widen = np.sqrt((1 + r1) / (1 - r1)) if 0 < r1 < 0.95 else 1.0
    tt = np.linspace(0, 1, 3653)[:-1]; w = 2 * np.pi * tt
    cyc = beta[2] * np.cos(w) + beta[3] * np.sin(w) + beta[4] * np.cos(2 * w) + beta[5] * np.sin(2 * w)
    return {'n': n, 'trend': float(beta[1]), 'trend_se': float(np.sqrt(cov[1, 1])), 'trend_se_ar': float(np.sqrt(cov[1, 1]) * widen), 'r1': r1,
            'level': float(beta[0]), 'swing': float(cyc.max() - cyc.min()), 'peak_month': int(tt[int(np.argmax(cyc))] * 12) + 1, 'sd': float(np.sqrt(s2)), 'beta': beta}

def window(t, y, a, b):
    """the rows with a <= t < b"""
    m = (t >= a) & (t < b)
    return t[m], y[m]
