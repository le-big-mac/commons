"""AFTER-LOOK: the test on stars left out (again106.py, part 3) made again with today's aberration at each star's passage in place of
Busch's column, since his column is early by a part of a day that differs from star to star (column4.py, column5.py) and so could by
itself make the stars' own constants differ. For each star: its own constant (today's unit); the constant of the 22 others with the two
yearly terms; how far it departs; what the terms found without it foretell.
usage: starsE.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
ROW = {}; z = {}; ra = {}
for T in table:
    st = R.cat_star(cat, names[T][1]); z[T] = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT; ra[T] = (st['ra'] / 15.0) % 24.0; ROW[T] = []
    for w in table[T]:
        d = 17 if w['day'] == 1718 else w['day']; L = R.sun_lon(w['year'], w['month'], d); jd = S0.instants(st, w['year'], w['month'], d)[1]
        ROW[T].append((S0.period(w['year']), w['lunar'] - 2.0 * w['solar'], S0.modern(st, jd)[0] / stars.KAPPA, L, -(w['reduced'] - P[T][3]) * float(rules[T]) + w['aberration']))
def fit(Ts, terms):
    X = []; Y = []
    for j, T in enumerate(Ts):
        for (p, a, bt, L, yv) in ROW[T]:
            x = [0.0] * (len(Ts) + 5 + (4 if terms else 0)); x[j] = 1.0
            if p > 1: x[len(Ts) + p - 2] = 1.0
            x[len(Ts) + 3] = a; x[len(Ts) + 4] = bt
            if terms: c, s = math.cos(L), math.sin(L); x[len(Ts) + 5:] = [c, s, z[T] * c, z[T] * s]
            X.append(x); Y.append(yv)
    X = np.array(X); Y = np.array(Y); keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; co_ = np.linalg.lstsq(X[:, keep], Y, rcond=None)[0]; co = np.zeros(X.shape[1]); co[keep] = co_
    return co[len(Ts) + 4], (co[len(Ts) + 5:] if terms else None)
ALL = list(table); pulls = []; deps = []; own_ = []
print('star: its own constant; the 22 others\' with the two yearly terms; departs; foretold (today\'s unit, today\'s aberration at the passage)')
for T in sorted(ALL, key=lambda t: ra[t]):
    K22, tm = fit([U for U in ALL if U != T], True); own, _ = fit([T], False)
    per = sorted({r[0] for r in ROW[T]}); X = np.array([[1.0 if r[0] == q else 0.0 for q in per] + [r[1], r[2]] for r in ROW[T]])
    t = np.array([tm[0] * math.cos(r[3]) + tm[1] * math.sin(r[3]) + z[T] * (tm[2] * math.cos(r[3]) + tm[3] * math.sin(r[3])) for r in ROW[T]])
    pull = np.linalg.lstsq(X, t, rcond=None)[0][-1]; dep = own - K22; pulls.append(pull); deps.append(dep); own_.append(own)
    print('   %-4s %-13s z %+5.2f, %4.1f h: own %.2f; the others %.3f; departs %+.2f; foretold %+.2f' % (T, names[T][1], z[T], ra[T], own, K22, dep, pull))
pulls = np.array(pulls); deps = np.array(deps); far = np.array([abs(pulls[i]) > 0.02 for i in range(len(pulls))])
print('over the 23: r = %+.2f; the same sign in %d of 23 (%d of the %d whose foretold figure is over 0.02); the stars\' own constants run from %.2f to %.2f; the sum of squares of the departures %.1f, of departures less foretold %.1f'
      % (float(np.corrcoef(pulls, deps)[0, 1]), int(np.sum(pulls * deps > 0)), int(np.sum((pulls * deps > 0) & far)), int(far.sum()), min(own_), max(own_), float(deps @ deps), float((deps - pulls) @ (deps - pulls))))
