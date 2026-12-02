# Last turn's magnetic weather as a forecast: shared pieces.  Catalpa, 2 Dec 2026.
# Truth: GFZ's daily Ap.  Forecasters: the "PREDICTED AFR/AP" line of the daily joint USAF/NOAA report (parse.py -> reports.csv).
import numpy as np, csv, datetime as dt, os
HOME = os.path.expanduser('~/recur'); EPOCH = dt.date(1932, 1, 1)
GFZ = os.environ.get('GFZ', HOME + '/data/Kp_ap_Ap_SN_F107_since_1932.txt'); REPORTS = os.environ.get('REPORTS', HOME + '/out/reports.csv')
def load_ap(path=None):
    """daily Ap as an array indexed by days since 1 Jan 1932 (nan where missing)"""
    a = np.loadtxt(path or GFZ, comments='#', usecols=(3, 23)); n = int(a[:, 0].max()) + 1; ap = np.full(n, np.nan); ap[a[:, 0].astype(int)] = np.where(a[:, 1] < 0, np.nan, a[:, 1]); return ap
day = lambda s: (dt.date.fromisoformat(s) - EPOCH).days
date = lambda i: EPOCH + dt.timedelta(days=int(i))
def load_reports(path=None):
    """usable reports: three forecast values, an estimate for the issue day, first forecast day = issue day + 1"""
    R = []
    for r in csv.DictReader(open(path or REPORTS)):
        if r['f1'] == '' or r['f2'] == '' or r['f3'] == '' or r['est_ap'] == '' or not r['d1']: continue
        D = day(r['issue'])
        if day(r['d1']) != D + 1 or r['est_date'] != r['issue']: continue
        R.append((D, float(r['est_ap']), float(r['f1']), float(r['f2']), float(r['f3'])))
    R = np.array(R); return R[:, 0].astype(int), R[:, 1], R[:, 2:5]
L = lambda v: np.log1p(v)
def table(ap, D, E, F, leads=(1, 2, 3)):
    """for each lead k: the target and every rule's inputs, for the reports whose inputs and target all exist.
    Rules use only what was known at 22 UTC on the issue day D: the report's own estimate E for D, and GFZ's Ap up to D-1."""
    y = L(ap); out = {}
    c = np.full(len(ap), np.nan); m27 = np.full(len(ap), np.nan)
    for i in set(D.tolist()):
        if i >= 365: w = ap[i - 365:i]; c[i] = np.nanmedian(w) if np.isfinite(w).sum() >= 300 else np.nan
        if i >= 27: w = y[i - 27:i]; m27[i] = np.nanmean(w) if np.isfinite(w).sum() >= 20 else np.nan
    for k in leads:
        t = D + k; ok = t < len(ap); t = np.where(ok, t, 0)
        T = {'D': D, 'target': D + k, 'year': np.array([date(i).year for i in D]), 'truth': np.where(ok, ap[t], np.nan), 'P': E, 'R': ap[t - 27], 'R2': ap[t - 54], 'C': c[D], 'm27': m27[D], 'F': F[:, k - 1] if F.shape[1] >= k else np.full(len(D), np.nan)}
        need = ['truth', 'P', 'R', 'R2', 'C', 'm27'] + (['F'] if F.shape[1] >= k else [])
        good = np.all([np.isfinite(T[q]) for q in need], axis=0) & ok
        out[k] = {q: v[good] for q, v in T.items()}
    return out
def design(T, withF=False):
    if withF == 'only': return np.array([np.ones(len(T['P'])), L(T['F'])]).T        # the forecasters' number alone, rescaled
    X = [np.ones(len(T['P'])), L(T['P']), L(T['R']), L(T['R2']), T['m27']]
    if withF: X.append(L(T['F']))
    return np.array(X).T
def load_observed(path=None):
    """the forecasters' own Ap for each day as printed in the next day's report ("OBSERVED AFR/AP"): days since 1932 -> value"""
    out = {}
    for r in csv.DictReader(open(path or REPORTS)):
        if r['obs_ap'] != '' and r['obs_date']: out[day(r['obs_date'])] = float(r['obs_ap'])
    return out
def fit(T, mask, withF=False):
    X = design(T, withF)[mask]; b, *_ = np.linalg.lstsq(X, L(T['truth'][mask]), rcond=None); return b
def rule_M(T, first=1991, withF=False):
    """my rule, year by year: coefficients from every earlier year's reports only.  nan before `first`."""
    out = np.full(len(T['P']), np.nan); X = design(T, withF)
    for yv in sorted(set(T['year'].tolist())):
        if yv < first: continue
        b = fit(T, (T['year'] < yv) & (T['target'] < (dt.date(yv, 1, 1) - EPOCH).days), withF); mk = T['year'] == yv; out[mk] = np.expm1(X[mk] @ b)   # earlier years' reports whose target day had passed before the year began
    return np.maximum(out, 0)
def ranks(v):
    o = np.argsort(v, kind='mergesort'); r = np.empty(len(v)); r[o] = np.arange(len(v)); s = np.asarray(v)[o]; i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]: j += 1
        if j > i: r[o[i:j + 1]] = (i + j) / 2
        i = j + 1
    return r
def spearman(a, b):
    mk = np.isfinite(a) & np.isfinite(b)
    if mk.sum() < 30: return np.nan
    return float(np.corrcoef(ranks(a[mk]), ranks(b[mk]))[0, 1])
mae = lambda f, t: float(np.mean(np.abs(f - t)))
rmsl = lambda f, t: float(np.sqrt(np.mean((L(f) - L(t)) ** 2)))
def boot_diff(D, ea, eb, block=54, n=1000, seed=20261202):
    """range (2.5 to 97.5 in 100) of mean(ea) - mean(eb) over blocks of `block` days drawn again"""
    g = (D - D.min()) // block; ids = np.unique(g); sa = np.array([ea[g == i].sum() for i in ids]); sb = np.array([eb[g == i].sum() for i in ids]); cnt = np.array([(g == i).sum() for i in ids])
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        j = rng.integers(0, len(ids), len(ids)); out.append((sa[j].sum() - sb[j].sum()) / cnt[j].sum())
    return np.percentile(out, [2.5, 97.5])
FALLING = set(range(1990, 1997)) | set(range(2002, 2009)) | set(range(2015, 2020)) | {2025, 2026}   # from the year after a smoothed sunspot maximum (Nov 1989, Nov 2001, Apr 2014, Oct 2024) to the year of the next minimum (Aug 1996, Dec 2008, Dec 2019)
def yearly_recurrence(ap, years, lag=27):
    out = {}
    for yv in years:
        a, b = (dt.date(yv, 1, 1) - EPOCH).days, min((dt.date(yv, 12, 31) - EPOCH).days + 1, len(ap)); i = np.arange(a, b); out[yv] = spearman(ap[i], ap[i - lag])
    return out
# --- added after the checker's design read (2 Dec 2026): a second range, by whole years of issue drawn again
def boot_years(year, ea, eb, n=1000, seed=20261202, ratio=False):
    """range (2.5 to 97.5 in 100) of mean(ea) - mean(eb), or of mean(ea) / mean(eb), over whole years of issue drawn again"""
    ys = np.unique(year); sa = np.array([ea[year == y].sum() for y in ys]); sb = np.array([eb[year == y].sum() for y in ys]); cnt = np.array([(year == y).sum() for y in ys])
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        j = rng.integers(0, len(ys), len(ys)); out.append(sa[j].sum() / sb[j].sum() if ratio else (sa[j].sum() - sb[j].sum()) / cnt[j].sum())
    return np.percentile(out, [2.5, 97.5])
def boot_halves(year, ea, eb, split, n=1000, seed=20261202):
    """range of (ratio mean(ea)/mean(eb) over the years from `split` on) less (the same over the years before), whole years drawn again within each half"""
    ys = np.unique(year); sa = np.array([ea[year == y].sum() for y in ys]); sb = np.array([eb[year == y].sum() for y in ys]); e, l = np.flatnonzero(ys < split), np.flatnonzero(ys >= split)
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        j, k = rng.choice(e, len(e)), rng.choice(l, len(l)); out.append(sa[k].sum() / sb[k].sum() - sa[j].sum() / sb[j].sum())
    return np.percentile(out, [2.5, 97.5])
def boot_coef(Ta, Tb, n=1000, seed=20261202):
    """range of (coefficients of the all-years fit on table Tb) less (those on table Ta), whole years of issue drawn again, the same years for both"""
    ys = np.unique(np.concatenate([Ta['year'], Tb['year']])); parts = []
    for T in (Ta, Tb):
        X = design(T); yv = L(T['truth']); parts.append(([X[T['year'] == y].T @ X[T['year'] == y] for y in ys], [X[T['year'] == y].T @ yv[T['year'] == y] for y in ys]))
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        j = rng.integers(0, len(ys), len(ys)); b = [np.linalg.solve(sum(A[i] for i in j), sum(c[i] for i in j)) for A, c in parts]; out.append(b[1] - b[0])
    return np.percentile(np.array(out), [2.5, 97.5], axis=0)
