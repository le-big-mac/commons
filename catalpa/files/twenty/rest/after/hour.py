"""AFTER-LOOK (made knowing the run): can these 1,953 lines tell the constant of aberration from an error that goes with the HOUR OF THE DAY at which
the star passed? Fit D: the sealed fit C with two more unknowns common to all stars, p cos H + q sin H, H the Sun's hour angle at the star's passage
(taken as the star's right ascension for 2000 less the Sun's longitude: good to some degrees, which is enough to ask how wide K becomes).
Printed: K's plain range under C and under D (that needs no observation at all, only the dates and his columns); then the fit itself; then made-up
books on the real dates and columns (truth planted: today's constant in his scale, the terms C found, and a term by the hour of 0, or of 0.3 on the sine).
The two lines of day "17, 18" are given the day 17.
usage: hour.py"""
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
z = {}; ra = {}
for T in table:
    st = R.cat_star(cat, names[T][1]); z[T] = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT; ra[T] = math.radians(st['ra'])
    for w in table[T]:
        if w['day'] == 1718: w['day'] = 17
        w['L'] = R.sun_lon(w['year'], w['month'], w['day'])
TS = list(table); ns = len(TS)
def design(mode):
    X = []; Y = []; yr = []
    for j, T in enumerate(TS):
        for w in table[T]:
            x = [0.0] * (ns + 3 + 2 + 4 + 2); x[j] = 1.0; p = S0.period(w['year'])
            if p > 1: x[ns + p - 2] = 1.0
            x[ns + 3] = w['lunar'] - 2.0 * w['solar']; x[ns + 4] = w['aberration']
            c, s = math.cos(w['L']), math.sin(w['L']); x[ns + 5] = c; x[ns + 6] = s; x[ns + 7] = z[T] * c; x[ns + 8] = z[T] * s
            if mode == 'D': H = ra[T] - w['L']; x[ns + 9] = math.cos(H); x[ns + 10] = math.sin(H)
            X.append(x); Y.append(-(w['reduced'] - psec[T]) * sense[T]); yr.append(w['year'])
    return np.array(X), np.array(Y), np.array(yr)
def fit(X, Y):
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]
    co_, *_ = np.linalg.lstsq(Xk, Y, rcond=None); res = Y - Xk @ co_; s2 = float(res @ res) / (len(Y) - len(keep)); cov = np.linalg.inv(Xk.T @ Xk)
    co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = np.sqrt(np.diag(cov) * s2); unit = np.zeros(X.shape[1]); unit[keep] = np.sqrt(np.diag(cov))
    return co, se, math.sqrt(s2), unit
XC, Y, yr = design('C'); XD, _, _ = design('D')
cC, sC, rC, uC = fit(XC, Y); cD, sD, rD, uD = fit(XD, Y)
print('K\'s plain range for leftovers of one second: under C %.4f, under D %.4f (%.1f times as wide)' % (S0.K0 * uC[ns + 4], S0.K0 * uD[ns + 4], uD[ns + 4] / uC[ns + 4]))
print('C: K %.3f +- %.3f, leftovers %.3f' % (S0.K0 * (1 + cC[ns + 4]), S0.K0 * sC[ns + 4], rC))
print('D: K %.3f +- %.3f, leftovers %.3f; the term by the hour: %+.3f +- %.3f on the cosine, %+.3f +- %.3f on the sine; common %+.3f %+.3f; by the degree %+.3f %+.3f; nodding %.3f +- %.3f'
      % (S0.K0 * (1 + cD[ns + 4]), S0.K0 * sD[ns + 4], rD, cD[ns + 9], sD[ns + 9], cD[ns + 10], sD[ns + 10], cD[ns + 5], cD[ns + 6], cD[ns + 7], cD[ns + 8], R.NUT0 * (1 + cD[ns + 3]), R.NUT0 * sD[ns + 3]))
# years drawn again for D
rng = random.Random(11); years = sorted(set(yr.tolist())); Ks = []
for _ in range(300):
    dr = [rng.choice(years) for _ in years]; idx = np.concatenate([np.nonzero(yr == y_)[0] for y_ in dr])
    try: Ks.append(S0.K0 * (1 + fit(XD[idx], Y[idx])[0][ns + 4]))
    except Exception: pass
print('D by calendar years drawn again (%d draws): K +- %.3f' % (len(Ks), float(np.std(Ks))))
# made-up books on the real design
kt = stars.KAPPA * 0.9878 / S0.K0 - 1.0
for label, q in (('no term by the hour', 0.0), ('a term by the hour of 0.3 second on the sine', 0.3), ('of -0.3', -0.3)):
    tru = np.zeros(XD.shape[1]); tru[:ns] = [rng.uniform(-1, 1) for _ in range(ns)]; tru[ns + 4] = kt; tru[ns + 3] = 0.03; tru[ns + 5:ns + 9] = [0.0, -0.09, 0.09, -0.054]; tru[ns + 10] = q
    kc = []; kd = []; qd = []
    for _ in range(40):
        yy = XD @ tru + np.array([rng.gauss(0, 1.0) for _ in range(len(Y))]) + np.array([{y_: rng.gauss(0, 0.3) for y_ in years}[v] for v in yr.tolist()]) * 0  # plain scatter of one second
        a = fit(XC, yy)[0]; b = fit(XD, yy)[0]; kc.append(S0.K0 * (1 + a[ns + 4])); kd.append(S0.K0 * (1 + b[ns + 4])); qd.append(b[ns + 10])
    print('made-up, %-44s (K planted %.3f): C gives %.3f (spread %.3f); D gives %.3f (spread %.3f) and the sine term %+.3f (spread %.3f)' % (label, S0.K0 * (1 + kt), np.mean(kc), np.std(kc), np.mean(kd), np.std(kd), np.mean(qd), np.std(qd)))
