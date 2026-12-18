"""AFTER-LOOK (made knowing the run): Chandler's reading of 1891 tried on the table.
Chandler (Astronomical Journal nos. 250-251) reduced the Wanstead series anew from Busch's tables with Struve's constant of aberration (20.4451), took
the six stars within a degree of the zenith up to March 1731, and found in their leftovers a term with "a range of about 1.0 [second] and a period of
about a year", whose "maxima and minima fall at the same places for stars of different right-ascensions": a change of the latitude, he concluded.
If instead the constant of aberration is short in these observations, the leftovers with Struve's constant held carry each star's OWN aberration
pattern, which turns with the star's right ascension: the stars at 3 to 6 hours would have their term nearly opposite to gamma and beta Draconis's.
Here, with today's northward aberration at the passage in the day from noon and the constant HELD at Struve's:
  1. the yearly term (cosine and sine of the Sun's longitude, northward) left in each group of his six stars: Draco (gamma, beta: 18 h), eta Ursae
     Majoris (14 h), the three at 3 to 6 hours (tau and gamma Persei, the star at 35 Camelopardalis's place); to March 1731 and for all the years.
  2. the six together with the constant FREE and one yearly term common to them (what my sealed fit C does, on these stars only).
  3. made-up tables on the real dates (scatter one second): a world where the constant is 20.15 and nothing else; a world where it is Struve's and the
     latitude swings by half a second with its greatest in mid October; what 1 and 2 give in each.
The two lines of day "17, 18" are not among these stars.
usage: chandler.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, random, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
SIX = ['GD', 'BD', 'S18', 'S03', 'S05', 'S11']; GROUPS = [('Draco, 18 h (gamma, beta)', ['GD', 'BD']), ('eta Ursae Majoris, 14 h', ['S18']), ('the three at 3 to 6 h', ['S03', 'S05', 'S11']), ('the six', SIX)]
STRUVE = 20.4451
rows = {}
for T in SIX:
    st = R.cat_star(cat, names[T][1]); rows[T] = []
    for w in table[T]:
        L = R.sun_lon(w['year'], w['month'], w['day']); jd = S0.instants(st, w['year'], w['month'], w['day'])[1]
        rows[T].append(dict(p=S0.period(w['year']), yr=w['year'], early=datetime.date(w['year'], w['month'], w['day']) < datetime.date(1731, 3, 15), a=w['lunar'] - 2.0 * w['solar'],
                            bt=S0.modern(st, jd)[0] / stars.KAPPA, L=L, y=-(w['reduced'] - P[T][3]) * float(rules[T]) + w['aberration']))
def build(Ts, early, y_of=None):
    X = []; Y = []; B = []; yr = []
    for j, T in enumerate(Ts):
        for i, r in enumerate(rows[T]):
            if early and not r['early']: continue
            x = [0.0] * (len(Ts) + 3 + 1 + 2); x[j] = 1.0
            if r['p'] > 1: x[len(Ts) + r['p'] - 2] = 1.0
            x[len(Ts) + 3] = r['a']; x[len(Ts) + 4] = math.cos(r['L']); x[len(Ts) + 5] = math.sin(r['L'])
            X.append(x); Y.append(r['y'] if y_of is None else y_of[T][i]); B.append(r['bt']); yr.append(r['yr'])
    return np.array(X), np.array(Y), np.array(B), np.array(yr)
def ls(X, Y):
    keep = [c for c in range(X.shape[1]) if np.any(X[:, c] != 0)]; Xk = X[:, keep]; co_, *_ = np.linalg.lstsq(Xk, Y, rcond=None); res = Y - Xk @ co_
    s2 = float(res @ res) / max(1, len(Y) - len(keep)); cov = np.linalg.pinv(Xk.T @ Xk) * s2; co = np.zeros(X.shape[1]); se = np.zeros(X.shape[1]); co[keep] = co_; se[keep] = np.sqrt(np.maximum(np.diag(cov), 0)); return co, se
def held(Ts, early, y_of=None, K=STRUVE):
    X, Y, B, yr = build(Ts, early, y_of); co, se = ls(X, Y - K * B); n = len(Ts); return co[n + 4], se[n + 4], co[n + 5], se[n + 5], len(Y)
def free(Ts, early, y_of=None):
    X, Y, B, yr = build(Ts, early, y_of); X2 = np.column_stack([X, B]); co, se = ls(X2, Y); n = len(Ts); return co[-1], se[-1], co[n + 4], se[n + 4], co[n + 5], se[n + 5], X2, Y, yr
def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; d = datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25); return math.hypot(c, s), d.strftime('%d %b')
print('1. THE CONSTANT HELD AT STRUVE\'S 20.4451: the yearly term left, northward (cosine, sine of the Sun\'s longitude, plain ranges; its size and the day of its greatest)')
for early in (True, False):
    print('   ' + ('to March 1731:' if early else 'all the years:'))
    for nm, Ts in GROUPS:
        c, sc, s, ss, n = held(Ts, early); a, d = when(c, s)
        print('      %-28s %4d lines: %+.3f +- %.3f, %+.3f +- %.3f   size %.3f, greatest northward about %s' % (nm, n, c, sc, s, ss, a, d))
print(); print('2. THE SIX, THE CONSTANT FREE, one yearly term common to them')
rng = random.Random(1891)
for early in (True, False):
    K, sK, c, sc, s, ss, X2, Y, yr = free(SIX, early); years = sorted(set(yr.tolist())); ks = []
    for _ in range(400):
        ix = np.concatenate([np.nonzero(yr == y_)[0] for y_ in [rng.choice(years) for _ in years]])
        try: ks.append(ls(X2[ix], Y[ix])[0][-1])
        except Exception: pass
    lo, hi = np.percentile(ks, [16, 84]); a, d = when(c, s)
    print('   %-15s K %.3f (today\'s unit) +- %.3f plain; years drawn again: width %.3f, spread %.3f; under 20.4955 in %.3f of the draws; the common term %+.3f +- %.3f, %+.3f +- %.3f (size %.3f, greatest about %s)'
          % ('to March 1731:' if early else 'all the years:', K, sK, (hi - lo) / 2, float(np.std(ks)), float(np.mean(np.array(ks) < stars.KAPPA)), c, sc, s, ss, a, d))
print(); print('3. MADE-UP TABLES on the real dates (30 each, scatter one second), to March 1731')
Lmax = math.radians(205.0)          # the Sun's longitude in mid October
def world(Ktrue, amp):
    y = {}
    for T in SIX: y[T] = [Ktrue * r['bt'] + amp * math.cos(r['L'] - Lmax) + rng.gauss(0, 1.0) + 100.0 for r in rows[T]]
    return y
for nm, Kt, amp in (('the constant 20.15, no swing of the latitude', 20.15, 0.0), ('Struve\'s constant, the latitude swinging by 0.5 (greatest in mid October)', STRUVE, 0.5), ('the constant 20.15 AND a swing of 0.25', 20.15, 0.25)):
    acc = {g: [] for g, _ in GROUPS}; kf = []; cf = []
    for _ in range(30):
        y = world(Kt, amp)
        for g, Ts in GROUPS:
            c, sc, s, ss, n = held(Ts, True, y); acc[g].append((c, s))
        K, sK, c, sc, s, ss, *_ = free(SIX, True, y); kf.append(K); cf.append((c, s))
    print('   ' + nm + ':')
    for g, _ in GROUPS:
        m = np.mean(acc[g], axis=0); a, d = when(m[0], m[1]); print('      held at Struve\'s, %-28s %+.3f, %+.3f (size %.3f, greatest about %s)' % (g, m[0], m[1], a, d))
    m = np.mean(cf, axis=0); a, d = when(m[0], m[1]); print('      free: K %.3f (spread %.3f); the common term %+.3f, %+.3f (size %.3f, greatest about %s)' % (np.mean(kf), np.std(kf), m[0], m[1], a, d))
print(); print('4. EACH OF THE SIX BY ITSELF, the constant held at Struve\'s, to March 1731 and all years (cosine, sine, plain ranges; the months in which it has lines to March 1731)')
MON = 'JFMAMJJASOND'
for T in SIX:
    mm = sorted({int(((math.degrees(r['L']) % 360.0) / 30.0 + 2.7) % 12) for r in rows[T] if r['early']})
    s = '   %-4s %-12s' % (T, names[T][1])
    for early in (True, False):
        c, sc, s_, ss, n = held([T], early); a, d = when(c, s_); s += '  %3d lines: %+.3f +- %.3f, %+.3f +- %.3f (greatest about %s)' % (n, c, sc, s_, ss, d)
    print(s + '   months: ' + ''.join(MON[m] for m in mm))
print(); print('5. DRACO\'S TERM LESS THE THREE\'S (the constant held at Struve\'s, to March 1731): a swing of the latitude asks for nought; a short constant alone for about +0.38 and -0.19 (the first made-up world)')
def diff(pick=None):
    out = []
    for Ts in (['GD', 'BD'], ['S03', 'S05', 'S11']):
        X, Y, B, yr = build(Ts, True)
        if pick is not None:
            ix = np.concatenate([np.nonzero(yr == y_)[0] for y_ in pick]) if len(pick) else np.arange(0)
            if len(ix) < len(Ts) + 8: return None
            X, Y, B = X[ix], Y[ix], B[ix]
        co, se = ls(X, Y - STRUVE * B); n = len(Ts); out.append((co[n + 4], co[n + 5], se[n + 4], se[n + 5]))
    return out[0][0] - out[1][0], out[0][1] - out[1][1], math.hypot(out[0][2], out[1][2]), math.hypot(out[0][3], out[1][3])
d = diff(); yrs = [1727, 1728, 1729, 1730, 1731]; acc = []
for _ in range(600):
    r = diff([rng.choice(yrs) for _ in yrs])
    if r is not None and all(abs(v) < 50 for v in r[:2]): acc.append(r[:2])
acc = np.array(acc); lo = np.percentile(acc, 16, axis=0); hi = np.percentile(acc, 84, axis=0)
print('   on the cosine %+.3f (plain %.3f; years drawn again: width %.3f, spread %.3f; above nought in %.3f of %d draws); on the sine %+.3f (plain %.3f; width %.3f, spread %.3f)'
      % (d[0], d[2], (hi[0] - lo[0]) / 2, float(np.std(acc[:, 0])), float(np.mean(acc[:, 0] > 0)), len(acc), d[1], d[3], (hi[1] - lo[1]) / 2, float(np.std(acc[:, 1]))))
