"""AFTER-LOOK (made knowing the run; the checker's report 108 gave these figures first): the reckoning at the passage (fit E: the right signs, two
yearly terms, today's aberration at each star's passage in the day from noon; today's unit) on parts of the sky and with groups of stars left out.
Ranges: the fit's own; and half the width that holds 68 in 100 of the fits with the calendar years drawn again (300 draws), with the spread beside.
The two lines of day "17, 18": day 17.
usage: groupsE.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
ROW = {}; ra = {}
for T in table:
    st = R.cat_star(cat, names[T][1]); zT = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT; ra[T] = (st['ra'] / 15.0) % 24.0; ROW[T] = []
    for w in table[T]:
        d = 17 if w['day'] == 1718 else w['day']; L = R.sun_lon(w['year'], w['month'], d); jd = S0.instants(st, w['year'], w['month'], d)[1]
        ROW[T].append((S0.period(w['year']), w['year'], w['lunar'] - 2.0 * w['solar'], S0.modern(st, jd)[0], L, zT, -(w['reduced'] - P[T][3]) * float(rules[T]) + w['aberration']))
def fitE(Ts, years=None, pick=None):
    X = []; Y = []; yr = []
    for j, T in enumerate(Ts):
        for (p, y, a, bt, L, z, yv) in ROW[T]:
            if years is not None and not (years[0] <= y <= years[1]): continue
            x = [0.0] * (len(Ts) + 9); x[j] = 1.0
            if p > 1: x[len(Ts) + p - 2] = 1.0
            c, s = math.cos(L), math.sin(L); x[len(Ts) + 3:] = [a, bt, c, s, z * c, z * s]; X.append(x); Y.append(yv); yr.append(y)
    X = np.array(X); Y = np.array(Y); yr = np.array(yr)
    def one(Xs, Ys):
        keep = [c for c in range(Xs.shape[1]) if np.any(Xs[:, c] != 0)]; Xk = Xs[:, keep]; co, *_ = np.linalg.lstsq(Xk, Ys, rcond=None); res = Ys - Xk @ co
        k = keep.index(len(Ts) + 4); s2 = float(res @ res) / max(1, len(Ys) - len(keep)); return stars.KAPPA * co[k] / stars.KAPPA * 1.0, math.sqrt(max(0.0, np.linalg.pinv(Xk.T @ Xk)[k, k] * s2))
    K, sK = one(X, Y); rng = random.Random(108); years_ = sorted(set(yr.tolist())); ks = []
    for _ in range(300):
        ix = np.concatenate([np.nonzero(yr == y_)[0] for y_ in [rng.choice(years_) for _ in years_]])
        try:
            v = one(X[ix], Y[ix])[0]
            if abs(v) < 3: ks.append(v)
        except Exception: pass
    lo, hi = np.percentile(ks, [16, 84]); return stars.KAPPA * K, stars.KAPPA * sK, stars.KAPPA * (hi - lo) / 2, stars.KAPPA * float(np.std(ks)), len(Y)
ALL = list(table); AUW13 = ['S02', 'S04', 'S06', 'S08', 'S09', 'S13', 'S14', 'S15', 'S16', 'S17', 'IH', 'XD', 'BC']
def show(nm, Ts, years=None):
    K, sK, wd, sd, n = fitE(Ts, years); print('   %-46s %2d stars %4d lines: K %.3f (short of today\'s by %+.3f); the fit\'s own range %.3f; years drawn again: width %.3f, spread %.3f' % (nm, len(Ts), n, K, stars.KAPPA - K, sK, wd, sd))
show('all 23', ALL)
show('the 16 at 0 to 12 hours', [T for T in ALL if ra[T] < 12]); show('the 7 at 12 to 24 hours', [T for T in ALL if ra[T] >= 12])
for nm, g in (('the four at 18 hours', [T for T in ALL if 17 <= ra[T] < 19]), ('Cassiopeia, 0 to 1 hours', [T for T in ALL if ra[T] < 1.5]), ('Perseus, 3 hours', [T for T in ALL if 2.5 <= ra[T] < 4]),
              ('the six at 5 to 7 hours', [T for T in ALL if 5 <= ra[T] < 7]), ('Ursa Major, 11 to 14 hours', [T for T in ALL if 10.5 <= ra[T] < 14.5]), ('gamma and beta Draconis', ['GD', 'BD'])):
    show('without ' + nm, [T for T in ALL if T not in g])
show('Auwers\'s thirteen, 1727 to 1729', AUW13, (1727, 1729)); show('the ten others, 1727 to 1729', [T for T in ALL if T not in AUW13], (1727, 1729))
los = [fitE([U for U in ALL if U != T])[0] for T in ALL] if False else None
