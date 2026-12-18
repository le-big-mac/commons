"""AFTER-LOOK: more of the checker's report 107 made again by my own program, for a telling of Chandler's yearly term.
  1. his own 47 printed means (Astronomical Journal XI, p. 85; typed here by me from the scan: the date, the mean, the number of observations),
     a yearly term fitted to them by their numbers; his differences are observed less computed in polar distance, so northward is the reverse.
  2. his reduction made again from Busch's rows (chandler2.py) by groups of the six stars: the yearly term of gamma and beta Draconis, of eta
     Ursae Majoris, and of the three stars at 3 to 6 hours; a constant for each star and nothing else; rows before the middle of March 1731.
  3. the same groups with today's aberration at the passage in place of Busch's column (Struve's constant held).
  4. the constant each group gives by itself with no yearly term at all (today's aberration at the passage), and the six together with and
     without a yearly term common to them.
usage: chandler3.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
MEANS = [(1727, 9, 15, 0.42, 20), (1727, 10, 5, 0.29, 17), (1727, 10, 25, 0.34, 14), (1727, 11, 14, 0.42, 6), (1727, 12, 4, 0.36, 8), (1727, 12, 24, 0.38, 8), (1728, 1, 13, 0.33, 19), (1728, 2, 2, 0.07, 9),
         (1728, 2, 22, 0.51, 17), (1728, 3, 13, 0.76, 4), (1728, 4, 2, -0.68, 11), (1728, 4, 22, -0.98, 6), (1728, 5, 12, -0.25, 5), (1728, 6, 1, -0.49, 5), (1728, 6, 21, -0.16, 6), (1728, 7, 11, -0.49, 22),
         (1728, 7, 31, 0.34, 4), (1728, 8, 20, 0.41, 28), (1728, 9, 9, 0.10, 13), (1728, 9, 29, 0.18, 17), (1728, 10, 19, 0.74, 5), (1728, 11, 8, 0.02, 8), (1728, 11, 28, -0.39, 11), (1728, 12, 18, -0.25, 20),
         (1729, 1, 27, -0.37, 13), (1729, 2, 16, -0.42, 17), (1729, 3, 8, -0.77, 14), (1729, 3, 28, -1.05, 9), (1729, 5, 7, -0.79, 5), (1729, 6, 16, -0.10, 14), (1729, 7, 6, -0.21, 9), (1729, 7, 26, 0.30, 6),
         (1729, 8, 15, 0.02, 18), (1729, 9, 4, 0.22, 20), (1729, 9, 24, 0.41, 10), (1729, 10, 14, -0.01, 5), (1729, 11, 3, 0.21, 10), (1729, 11, 23, 0.28, 5), (1729, 12, 13, -0.36, 13), (1730, 2, 11, 0.12, 2),
         (1730, 3, 23, -0.77, 6), (1730, 6, 11, -0.63, 4), (1730, 8, 30, 0.61, 18), (1730, 9, 19, 0.27, 13), (1730, 12, 28, -0.09, 10), (1731, 1, 17, 0.08, 8), (1731, 2, 26, 0.02, 4)]
assert len(MEANS) == 47 and sum(m[4] for m in MEANS) == 516
def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')
L = np.array([R.sun_lon(y, m, d) for y, m, d, v, n in MEANS]); v = np.array([-m[3] for m in MEANS]); w = np.array([float(m[4]) for m in MEANS])
X = np.column_stack([np.ones(47), np.cos(L), np.sin(L)]); W = np.sqrt(w); co = np.linalg.lstsq(X * W[:, None], v * W, rcond=None)[0]; res = v - X @ co
print('1. his 47 printed means (516 observations), a yearly term by their numbers, northward: %+.3f on the cosine, %+.3f on the sine of the Sun\'s longitude; size %.3f (range %.2f); greatest northward about %s; his least and greatest means %.2f and %+.2f; what is left of the means %.3f'
      % (co[1], co[2], math.hypot(co[1], co[2]), 2 * math.hypot(co[1], co[2]), when(co[1], co[2]), min(m[3] for m in MEANS), max(m[3] for m in MEANS), float(np.sqrt(np.sum(w * res ** 2) / np.sum(w)))))
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
GROUPS = [('Draco (gamma, beta), 18 h', ['GD', 'BD']), ('eta Ursae Majoris, 14 h', ['S18']), ('the three at 3 to 6 h', ['S03', 'S05', 'S11']), ('the six', ['GD', 'BD', 'S18', 'S03', 'S05', 'S11'])]
STRUVE = 20.4451; ROW = {}
for T in GROUPS[3][1]:
    st = R.cat_star(cat, names[T][1]); sn = float(rules[T]); ROW[T] = []
    for q in table[T]:
        if not datetime.date(q['year'], q['month'], q['day']) < datetime.date(1731, 3, 15): continue
        ins = S0.instants(st, q['year'], q['month'], q['day']); north = -(q['reduced'] - P[T][3]) * sn
        ROW[T].append((R.sun_lon(q['year'], q['month'], q['day']), north - (0.0271 * q['lunar'] - 0.0524 * q['solar'] + 0.00938 * q['aberration']), north + q['aberration'] - (0.0271 * q['lunar'] - 0.0524 * q['solar']), S0.modern(st, ins[1])[0] / stars.KAPPA))
def fit(Ts, kind, K=None, yearly=True):
    """kind 'his': his reduction; 'pas': today's aberration at the passage with the constant K held, or free when K is None"""
    X = []; Y = []
    for j, T in enumerate(Ts):
        for (Ls, ch, base, bt) in ROW[T]:
            x = [0.0] * len(Ts); x[j] = 1.0
            if yearly: x += [math.cos(Ls), math.sin(Ls)]
            if kind == 'pas' and K is None: x += [bt]
            X.append(x); Y.append(ch if kind == 'his' else (base - (K * bt if K is not None else 0.0)))
    X = np.array(X); Y = np.array(Y); co = np.linalg.lstsq(X, Y, rcond=None)[0]; r = Y - X @ co; s2 = float(r @ r) / (len(Y) - X.shape[1]); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2); return co, se, len(Y)
print(); print('2 and 3. the yearly term by groups, northward (cosine, sine, plain ranges; the day of its greatest): his reduction | today\'s aberration at the passage, Struve\'s constant')
terms = {}
for nm, Ts in GROUPS:
    n = len(Ts); a, sa, N = fit(Ts, 'his'); b, sb, _ = fit(Ts, 'pas', STRUVE); terms[nm] = (a[n], a[n + 1], sa[n], sa[n + 1])
    print('   %-26s %3d rows: %+.3f +- %.3f, %+.3f +- %.3f (%s)  |  %+.3f +- %.3f, %+.3f +- %.3f (%s)' % (nm, N, a[n], sa[n], a[n + 1], sa[n + 1], when(a[n], a[n + 1]), b[n], sb[n], b[n + 1], sb[n + 1], when(b[n], b[n + 1])))
d = terms['Draco (gamma, beta), 18 h']; t3 = terms['the three at 3 to 6 h']
ang = abs((math.degrees(math.atan2(d[1], d[0])) - math.degrees(math.atan2(t3[1], t3[0])) + 180.0) % 360.0 - 180.0)
print('   in his reduction Draco\'s term less the three\'s: %+.3f (plain %.3f), %+.3f (plain %.3f); the two terms stand %.0f degrees of the year apart' % (d[0] - t3[0], math.hypot(d[2], t3[2]), d[1] - t3[1], math.hypot(d[3], t3[3]), ang))
print(); print('4. the constant by itself (today\'s aberration at the passage, today\'s unit; a constant for each star, a step for the rows of 1731 and the nodding\'s multiplier fitted, as in the sealed reckonings)')
ROW4 = {}
for T in GROUPS[3][1]:
    st = R.cat_star(cat, names[T][1]); sn = float(rules[T]); ROW4[T] = []
    for q in table[T]:
        if not datetime.date(q['year'], q['month'], q['day']) < datetime.date(1731, 3, 15): continue
        ins = S0.instants(st, q['year'], q['month'], q['day'])
        ROW4[T].append((R.sun_lon(q['year'], q['month'], q['day']), S0.period(q['year']), q['lunar'] - 2.0 * q['solar'], S0.modern(st, ins[1])[0] / stars.KAPPA, -(q['reduced'] - P[T][3]) * sn + q['aberration']))
def fit4(Ts, yearly):
    X = []; Y = []
    for j, T in enumerate(Ts):
        for (Ls, per, a, bt, y) in ROW4[T]:
            x = [0.0] * len(Ts); x[j] = 1.0; x += [1.0 if per > 1 else 0.0, a]
            if yearly: x += [math.cos(Ls), math.sin(Ls)]
            x += [bt]; X.append(x); Y.append(y)
    X = np.array(X); Y = np.array(Y); keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]; co_ = np.linalg.lstsq(Xk, Y, rcond=None)[0]; r = Y - Xk @ co_
    s2 = float(r @ r) / (len(Y) - len(keep)); se_ = np.sqrt(np.diag(np.linalg.pinv(Xk.T @ Xk)) * s2); co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = se_; return co, se
for nm, Ts in GROUPS:
    co, se = fit4(Ts, False); print('   %-26s no yearly term: %.3f +- %.3f' % (nm, co[-1], se[-1]))
co, se = fit4(GROUPS[3][1], True); n = 6
print('   the six with a yearly term common to them: %.3f +- %.3f; the term %+.3f +- %.3f, %+.3f +- %.3f (size %.3f, greatest northward about %s)' % (co[-1], se[-1], co[n + 2], se[n + 2], co[n + 3], se[n + 3], math.hypot(co[n + 2], co[n + 3]), when(co[n + 2], co[n + 3])))
