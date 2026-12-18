"""AFTER-LOOK (made knowing the run): for which instant did Busch reckon his aberration, at which instant was the star observed, and what does the
constant become when today's aberration AT THE PASSAGE is put in place of his column?
 1. his aberration column against today's northward aberration at three instants for the printed new-style date (the star's passage in the civil
    day, its passage in the day from noon, noon of the date): the root mean square of what is left, all 1,953 lines.
 2. fit E: the sealed fit C, with his aberration column put back into the observation and today's aberration at one of the three instants as the
    unknown's column: K = 20.4955 x its coefficient. Beside each, the same with one more unknown, a term on the cosine of the Sun's hour angle at the
    passage (what a wrong day would leave behind; its sine is K itself and is not fitted).
 3. made-up books on the real dates: the truth is today's constant at the passage in the day from noon, scatter one second; what each instant gives.
The two lines of day "17, 18" are given the day 17.
usage: instants.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
cat = stars.load_bsc(); psec = {T: P[T][3] for T in table}; sense = {T: float(rules[T]) for T in table}
TS = list(table); ns = len(TS); NM = ('passage in the civil day', 'passage in the day from noon', 'noon of the date')
rows = []
for j, T in enumerate(TS):
    st = R.cat_star(cat, names[T][1]); zT = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT; raT = math.radians(st['ra'])
    for w in table[T]:
        d = 17 if w['day'] == 1718 else w['day']; L = R.sun_lon(w['year'], w['month'], d)
        jds = S0.instants(st, w['year'], w['month'], d); bt = [S0.modern(st, jd)[0] for jd in jds]
        hours = [((jd + 0.5 + stars.LON / 360.0) % 1.0) * 24.0 for jd in jds[:2]]
        rows.append(dict(j=j, T=T, p=S0.period(w['year']), yr=w['year'], a=w['lunar'] - 2.0 * w['solar'], bh=w['aberration'], bt=bt, L=L, z=zT, H=raT - L, y=-(w['reduced'] - psec[T]) * sense[T], hour=hours[1]))
N = len(rows); yr = np.array([r['yr'] for r in rows])
print('1. his aberration column against today\'s at three instants, %d lines: his = s x today\'s; what is left (root mean square, largest)' % N)
bh = np.array([r['bh'] for r in rows])
for k in range(3):
    bt = np.array([r['bt'][k] for r in rows]); s = float(bt @ bh / (bt @ bt)); res = bh - s * bt
    print('   %-30s s = %.4f; left %.4f, largest %.2f' % (NM[k], s, float(np.sqrt(np.mean(res ** 2))), float(np.max(np.abs(res)))))
def design(k, cosH, y=None):
    X = np.zeros((N, ns + 3 + 2 + 4 + 1)); Y = np.zeros(N)
    for i, r in enumerate(rows):
        X[i, r['j']] = 1.0
        if r['p'] > 1: X[i, ns + r['p'] - 2] = 1.0
        X[i, ns + 3] = r['a']; X[i, ns + 4] = r['bt'][k]; c, s = math.cos(r['L']), math.sin(r['L']); X[i, ns + 5:ns + 9] = [c, s, r['z'] * c, r['z'] * s]
        if cosH: X[i, ns + 9] = math.cos(r['H'])
        Y[i] = r['y'] + r['bh']
    return X, (Y if y is None else y)
def fit(X, Y):
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]
    co_, *_ = np.linalg.lstsq(Xk, Y, rcond=None); res = Y - Xk @ co_; s2 = float(res @ res) / (len(Y) - len(keep)); cov = np.linalg.inv(Xk.T @ Xk)
    co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = np.sqrt(np.abs(np.diag(cov)) * s2)
    return co, se, math.sqrt(s2)
def years_again(X, Y, col, rng, draws=200):
    years = sorted(set(yr.tolist())); v = []
    for _ in range(draws):
        idx = np.concatenate([np.nonzero(yr == y_)[0] for y_ in [rng.choice(years) for _ in years]])
        try: v.append(fit(X[idx], Y[idx])[0][col])
        except Exception: pass
    return float(np.std(v))
print(); print('2. fit E (C with today\'s aberration at an instant in place of his column), K in today\'s unit; then the same with a term on the cosine of the hour')
KA = stars.KAPPA
for k in range(3):
    X, Y = design(k, False); co, se, rms = fit(X, Y); yk = years_again(X, Y, ns + 4, random.Random(3))
    X2, _ = design(k, True); c2, s2, rms2 = fit(X2, Y); yp = years_again(X2, Y, ns + 9, random.Random(4))
    print('   %-30s K %.3f +- %.3f (years %.3f), leftovers %.4f; nodding %.3f; common %+.3f %+.3f; by the degree %+.4f %+.4f || with the cosine of the hour: K %.3f, that term %+.3f +- %.3f (years %.3f), leftovers %.4f'
          % (NM[k], KA * co[ns + 4], KA * se[ns + 4], KA * yk, rms, R.NUT0 * (1 + co[ns + 3]), co[ns + 5], co[ns + 6], co[ns + 7], co[ns + 8], KA * c2[ns + 4], c2[ns + 9], s2[ns + 9], yp, rms2))
print('   (the hours of the passages by the day from noon, civil reckoning: %d lines between midnight and noon, %d between noon and midnight)' % (sum(1 for r in rows if r['hour'] < 12), sum(1 for r in rows if r['hour'] >= 12)))
print(); print('3. made-up books on the real dates (40 each): the truth is 20.4955 at the passage in the day from noon, the terms C found, scatter one second')
rng = random.Random(5); Xa, _ = design(1, False); tru = np.zeros(Xa.shape[1]); tru[:ns] = [rng.uniform(-1, 1) for _ in range(ns)]; tru[ns + 3] = 0.03; tru[ns + 4] = 1.0; tru[ns + 5:ns + 9] = [0.0, -0.09, 0.09, -0.054]
got = {k: ([], []) for k in range(3)}
for _ in range(40):
    y = Xa @ tru + np.array([rng.gauss(0, 1.0) for _ in range(N)])
    for k in range(3):
        X2, _ = design(k, True); X1, _ = design(k, False); got[k][0].append(KA * fit(X1, y)[0][ns + 4]); got[k][1].append(fit(X2, y)[0][ns + 9])
for k in range(3): print('   fitted with %-30s K %.3f (spread %.3f); the cosine term %+.3f (spread %.3f)' % (NM[k], np.mean(got[k][0]), np.std(got[k][0]), np.mean(got[k][1]), np.std(got[k][1])))
