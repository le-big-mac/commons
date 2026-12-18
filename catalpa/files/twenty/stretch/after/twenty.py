#!/usr/bin/env python3
"""AFTER-LOOK 5: what the displaced winter does to the figures of the page staged for 21 Dec (Bradley's twenty years; all 1,953 lines of
Busch's Table V).  The after-look ~/busch/rest/after/instants.py is loaded up to its first print (its rows and names; not changed): the sealed
fit C (a constant for each star, three steps for the later periods, the nodding's multiplier, the aberration, a yearly term common to the stars
and one by the degree of zenith distance), with his aberration column (the page's 20.18) and with today's aberration at the passage in the day
from noon (the page's 20.14).  Added here: a level for the lines before 1 April 1728 new style (a lasting jump), or for the lines from
25 Dec 1727 to 31 March 1728 only (the stretch), or both stretches with their own levels.
usage: twenty.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random
import numpy as np
src = open(os.path.expanduser('~/busch/rest/after/instants.py')).read(); ns_ = {'__name__': 'instants'}
exec(compile(src[:src.index("print('1. his aberration column")], 'instants.py', 'exec'), ns_)
rows, TS, ns, stars, R, S0 = ns_['rows'], ns_['TS'], ns_['ns'], ns_['stars'], ns_['R'], ns_['S0']
table = ns_['table']; N = len(rows); KA = stars.KAPPA; K0 = S0.K0
jds = []
for T in TS:
    for w in table[T]: jds.append(stars.jd_of(w['year'], w['month'], 17 if w['day'] == 1718 else w['day']))
assert len(jds) == N
for r, jd in zip(rows, jds): r['jd'] = jd
BREAK = stars.jd_of(1728, 4, 1); DEC = stars.jd_of(1727, 12, 25); yr = np.array([r['yr'] for r in rows])
LEV = {'none': [], 'a lasting jump': [lambda r: r['jd'] < BREAK], 'the stretch': [lambda r: DEC <= r['jd'] < BREAK], 'three levels': [lambda r: r['jd'] < DEC, lambda r: DEC <= r['jd'] < BREAK]}


def design(kind, lev):
    X = np.zeros((N, ns + 9 + len(lev))); Y = np.zeros(N)
    for i, r in enumerate(rows):
        X[i, r['j']] = 1.0
        if r['p'] > 1: X[i, ns + r['p'] - 2] = 1.0
        c, s = math.cos(r['L']), math.sin(r['L']); X[i, ns + 3] = r['a']; X[i, ns + 5:ns + 9] = [c, s, r['z'] * c, r['z'] * s]
        if kind == 'his': X[i, ns + 4] = r['bh']; Y[i] = r['y']
        else: X[i, ns + 4] = r['bt'][1]; Y[i] = r['y'] + r['bh']
        for q, fn in enumerate(lev): X[i, ns + 9 + q] = 1.0 if fn(r) else 0.0
    return X, Y


def fit(X, Y):
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]
    co_, *_ = np.linalg.lstsq(Xk, Y, rcond=None); res = Y - Xk @ co_; s2 = float(res @ res) / (len(Y) - len(keep)); cov = np.linalg.inv(Xk.T @ Xk)
    co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = np.sqrt(np.abs(np.diag(cov)) * s2)
    return co, se, float(res @ res)


def Kof(kind, c): return K0 * (1 + c) if kind == 'his' else KA * c


def years_again(X, Y, kind, rng, draws=200):
    years = sorted(set(yr.tolist())); v = []
    for _ in range(draws):
        idx = np.concatenate([np.nonzero(yr == y_)[0] for y_ in [rng.choice(years) for _ in years]])
        try: v.append(Kof(kind, fit(X[idx], Y[idx])[0][ns + 4]))
        except Exception: pass
    return float(np.std(v)), len(v)


p = print
nb = sum(1 for r in rows if DEC <= r['jd'] < BREAK); ne = sum(1 for r in rows if r['jd'] < DEC)
p('AFTER-LOOK 5: %d lines, %d stars; lines before 25 Dec 1727 n.s. %d; from then to 31 March 1728 %d' % (N, ns, ne, nb))
for kind, lab in (('his', 'the sealed fit C (his aberration column; K = 20.255 (1 + k))'), ('pas', 'the same with today\'s aberration at the passage in the day from noon (K in today\'s unit)')):
    p(lab)
    base = None
    for nm, lev in LEV.items():
        X, Y = design(kind, lev); co, se, ss = fit(X, Y); K = Kof(kind, co[ns + 4]); sK = (K0 if kind == 'his' else KA) * se[ns + 4]; ya, nd = years_again(X, Y, kind, random.Random(3))
        if base is None: base = ss
        s2 = base / (N - (ns + 9))
        p('   %-15s K %.3f +- %.3f (years drawn again %.3f, %d draws); nodding %.3f; common yearly %+.3f %+.3f (size %.3f); by the degree %+.4f %+.4f%s; fall in the sum of squares %.1f' % (
            nm, K, sK, ya, nd, R.NUT0 * (1 + co[ns + 3]), co[ns + 5], co[ns + 6], math.hypot(co[ns + 5], co[ns + 6]), co[ns + 7], co[ns + 8],
            ''.join('; level %d: D %+.3f +- %.3f' % (q + 1, -co[ns + 9 + q], se[ns + 9 + q]) for q in range(len(lev))), (base - ss) / s2))
    if kind == 'his': p('   (in today\'s unit the first figure is the page\'s 20.176: K x 20.4955 x 0.9878 / 20.255)')
p('without gamma and beta Draconis, iota Herculis and xi Draconis (the page\'s "other nineteen"), at the passage:')
keepT = [T for T in TS if T not in ('GD', 'BD', 'IH', 'XD')]
sel = np.array([r['T'] in keepT for r in rows])
for nm, lev in LEV.items():
    X, Y = design('pas', lev); co, se, ss = fit(X[sel], Y[sel]); p('   %-15s K %.3f +- %.3f%s' % (nm, KA * co[ns + 4], KA * se[ns + 4], ''.join('; level %d: D %+.3f +- %.3f' % (q + 1, -co[ns + 9 + q], se[ns + 9 + q]) for q in range(len(lev)))))
