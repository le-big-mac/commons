"""AFTER-LOOK (made knowing the run): the ranges of the chief figures, of both kinds. For the fits B, C (his columns) and E (today's aberration at
the passage in the day from noon): calendar years drawn again; stars drawn again; both at once. For each: the SPREAD (standard deviation) and the
WIDTH (half the span that holds 68 in 100 of the draws). Also the term by the degree's size under each. The two lines of day "17, 18": day 17.
usage: ranges.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
cat = stars.load_bsc(); TS = list(table); ns = len(TS); rows = []
for j, T in enumerate(TS):
    st = R.cat_star(cat, names[T][1]); zT = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT
    for w in table[T]:
        d = 17 if w['day'] == 1718 else w['day']; L = R.sun_lon(w['year'], w['month'], d); jd = S0.instants(st, w['year'], w['month'], d)[1]
        rows.append((j, S0.period(w['year']), w['year'], w['lunar'] - 2.0 * w['solar'], w['aberration'], S0.modern(st, jd)[0], L, zT, -(w['reduced'] - P[T][3]) * float(rules[T])))
N = len(rows); A = np.array(rows); star = A[:, 0].astype(int); yr = A[:, 2].astype(int)
def design(mode):
    X = np.zeros((N, ns + 3 + 2 + 4)); Y = A[:, 8].copy()
    X[np.arange(N), star] = 1.0
    for p in (2, 3, 4): X[A[:, 1] == p, ns + p - 2] = 1.0
    X[:, ns + 3] = A[:, 3]; X[:, ns + 4] = A[:, 5] if mode == 'E' else A[:, 4]
    if mode in 'CE':
        c, s = np.cos(A[:, 6]), np.sin(A[:, 6]); X[:, ns + 5] = c; X[:, ns + 6] = s; X[:, ns + 7] = A[:, 7] * c; X[:, ns + 8] = A[:, 7] * s
    if mode == 'E': Y = Y + A[:, 4]
    return X, Y
def fit(X, Y):
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; co_, *_ = np.linalg.lstsq(X[:, keep], Y, rcond=None); co = np.zeros(X.shape[1]); co[keep] = co_; return co
def K_of(mode, co): return (stars.KAPPA * co[ns + 4]) if mode == 'E' else (S0.K0 * (1 + co[ns + 4]))
def both(v):
    v = np.array(v); lo, hi = np.percentile(v, [16, 84]); return float(np.std(v)), float((hi - lo) / 2.0)
rng = random.Random(135); years = sorted(set(yr.tolist())); iy = {y: np.nonzero(yr == y)[0] for y in years}; istar = {j: np.nonzero(star == j)[0] for j in range(ns)}
def draw(kind):
    if kind == 'years': return np.concatenate([iy[rng.choice(years)] for _ in years])
    if kind == 'stars': return np.concatenate([istar[rng.randrange(ns)] for _ in range(ns)])
    ys = [rng.choice(years) for _ in years]; ss = [rng.randrange(ns) for _ in range(ns)]          # both: the drawn stars' lines of the drawn years
    cnt = {}
    for y in ys: cnt[y] = cnt.get(y, 0) + 1
    out = []
    for j in ss:
        ix = istar[j]
        for y, c in cnt.items():
            sel = ix[yr[ix] == y]
            for _ in range(c): out.append(sel)
    return np.concatenate(out) if out else np.arange(0)
for mode in 'BCE':
    X, Y = design(mode); co = fit(X, Y); s = '%s: K %.3f%s' % (mode, K_of(mode, co), ' (today\'s unit)' if mode == 'E' else ' (his scale)')
    if mode in 'CE': s += '; the term by the degree %+.4f %+.4f (size %.4f)' % (co[ns + 7], co[ns + 8], math.hypot(co[ns + 7], co[ns + 8]))
    print(s)
    for kind in ('years', 'stars', 'both'):
        ks = []; ws = []
        for _ in range(400):
            ix = draw(kind)
            if len(ix) < 200: continue
            # with stars drawn twice a star's constant column is simply used twice: the fit is unchanged in kind
            try: c2 = fit(X[ix], Y[ix]); ks.append(K_of(mode, c2)); ws.append(math.hypot(c2[ns + 7], c2[ns + 8]))
            except Exception: pass
        sd, wd = both(ks); t = '     %-6s drawn again (%d draws): K spread %.3f, width %.3f; share of draws under today\'s constant (20.4955 in today\'s unit; in his scale 20.255 / 0.9878 = 20.505): %.3f' % (kind, len(ks), sd, wd, float(np.mean(np.array(ks) < (stars.KAPPA if mode == 'E' else S0.K0 / 0.9878))))
        if mode in 'CE': a, b = both(ws); t += '; the term\'s size spread %.4f, width %.4f, least %.4f' % (a, b, min(ws))
        print(t)
