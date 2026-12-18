"""AFTER-LOOK: figures of the checker's report 106 MADE AGAIN by my own program (made knowing the run and knowing the checker's figures).
The two lines of day "17, 18": day 17.
  1. fit C with groups of stars left out (by the hour of right ascension)
  2. the term by the degree from the stars north of the zenith alone and south alone; its ranges by calendar years drawn again (width and spread)
  3. out of the fit: the two yearly terms found WITHOUT a star, and the pull they foretell on that star's plain constant, beside the star's
     departure from the constant of the others
  4. gamma and beta Draconis: a fit of Busch's lines for the star alone (a constant for each of his periods) with his column, and with today's
     aberration at noon of the date and at the passage in the day from noon (today's unit)
  5. Auwers's thirteen: my plain constants of 1727-29 meaned by his weights, as they stand and with the fitted terms' pull taken off
usage: again106.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
cat = stars.load_bsc(); psec = {T: P[T][3] for T in table}; sense = {T: float(rules[T]) for T in table}; z = {}; ra = {}; ST = {}
for T in table:
    st = R.cat_star(cat, names[T][1]); ST[T] = st; z[T] = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)['mean_dec'] / R.AS / 3600.0 - R.LAT; ra[T] = (st['ra'] / 15.0) % 24.0
    for w in table[T]:
        if w['day'] == 1718: w['day'] = 17
        w['L'] = R.sun_lon(w['year'], w['month'], w['day'])
ALL = list(table)
def C(Ts, years=None): return R.joint({T: [w for w in table[T] if years is None or years[0] <= w['year'] <= years[1]] for T in Ts}, psec, sense, z, -1.0, 'C')
print('1. C WITH A GROUP OF STARS LEFT OUT (his scale; today\'s constant there is 20.505)')
for nm, g in (('the four at 18 hours', [T for T in ALL if 17 <= ra[T] < 19]), ('Cassiopeia, 0 to 1 hours', [T for T in ALL if ra[T] < 1.5]), ('Perseus, 3 hours', [T for T in ALL if 2.5 <= ra[T] < 4]),
              ('the six at 5 to 7 hours', [T for T in ALL if 5 <= ra[T] < 7]), ('Ursa Major, 11 to 14 hours', [T for T in ALL if 10.5 <= ra[T] < 14.5])):
    r = C([T for T in ALL if T not in g]); print('   without %-28s (%s): %4d lines left, K %.3f +- %.3f plain; by the degree %+.4f %+.4f; common %+.3f %+.3f' % (nm, ' '.join(g), r['n'], r['K'], r['sK'], r['w'][0], r['w'][1], r['c'][0], r['c'][1]))
print(); print('2. THE TERM BY THE DEGREE, north and south of the zenith apart')
def ph(w): return math.hypot(*w), math.degrees(math.atan2(w[1], w[0]))
rng = random.Random(106)
for nm, g in (('all 23', ALL), ('north of the zenith only', [T for T in ALL if z[T] > 0]), ('south of the zenith only', [T for T in ALL if z[T] < 0])):
    r = C(g); a, d = ph(r['w']); tb = {T: table[T] for T in g}; years = sorted({w['year'] for T in g for w in tb[T]}); by = {T: {} for T in g}
    for T in g:
        for w in tb[T]: by[T].setdefault(w['year'], []).append(w)
    acc = []
    for _ in range(300):
        dr = [rng.choice(years) for _ in years]; pick = {T: [w for yy in dr for w in by[T].get(yy, [])] for T in g}; pick = {T: v for T, v in pick.items() if len(v) >= 3}
        try: q = R.joint({T: tb[T] for T in pick}, psec, sense, z, -1.0, 'C', pick); acc.append((q['w'][0], q['w'][1], math.hypot(*q['w'])))
        except Exception: pass
    acc = np.array(acc); lo = np.percentile(acc, 16, axis=0); hi = np.percentile(acc, 84, axis=0); wd = (hi - lo) / 2
    print('   %-26s %2d stars: %+.4f, %+.4f (plain %.4f, %.4f; years drawn again: width %.4f, %.4f); size %.4f (width %.4f, spread %.4f); greatest at the Sun\'s longitude %+.0f' % (nm, len(g), r['w'][0], r['w'][1], r['sw'][0], r['sw'][1], wd[0], wd[1], a, wd[2], float(np.std(acc[:, 2])), d))
print(); print('3. OUT OF THE FIT: the terms found without a star; the pull they foretell on its plain constant; its departure from the others\' constant')
def plainX(T):
    rows = table[T]; per = sorted({S0.period(w['year']) for w in rows}); X = np.array([[1.0 if S0.period(w['year']) == q else 0.0 for q in per] + [w['lunar'] - 2.0 * w['solar'], w['aberration']] for w in rows]); return X, rows
pulls = []; deps = []
for T in ALL:
    r = C([U for U in ALL if U != T]); X, rows = plainX(T)
    t = np.array([r['c'][0] * math.cos(w['L']) + r['c'][1] * math.sin(w['L']) + z[T] * (r['w'][0] * math.cos(w['L']) + r['w'][1] * math.sin(w['L'])) for w in rows])
    pull = S0.K0 * np.linalg.lstsq(X, t, rcond=None)[0][-1]; own = R.joint({T: rows}, psec, sense, z, -1.0, 'B')['K']; dep = own - r['K']; pulls.append(pull); deps.append(dep)
    print('   %-4s %-13s z %+5.2f, %4.1f h: plain %.2f; the others\' C %.3f; departs %+.2f; foretold %+.2f' % (T, names[T][1], z[T], ra[T], own, r['K'], dep, pull))
pulls = np.array(pulls); deps = np.array(deps)
print('   over the 23: r = %+.2f; the same sign in %d of 23; the sum of squares of the departures %.1f, of departures less foretold %.1f' % (float(np.corrcoef(pulls, deps)[0, 1]), int(np.sum(pulls * deps > 0)), float(deps @ deps), float((deps - pulls) @ (deps - pulls))))
print(); print('4. GAMMA AND BETA DRACONIS, the star alone, a constant for each of his periods')
for T in ('GD', 'BD'):
    X, rows = plainX(T); y = np.array([-(w['reduced'] - psec[T]) * sense[T] for w in rows]); bh = X[:, -1].copy(); co = np.linalg.lstsq(X, y, rcond=None)[0]; s = '   %-10s his column, his scale: %.3f' % (names[T][1], S0.K0 * (1 + co[-1]))
    for k, nm in ((2, 'noon of the date'), (1, 'the passage in the day from noon')):
        bt = np.array([S0.modern(ST[T], S0.instants(ST[T], w['year'], w['month'], w['day'])[k])[0] for w in rows]); X2 = X.copy(); X2[:, -1] = bt; c2 = np.linalg.lstsq(X2, y + bh, rcond=None)[0]; s += '; today\'s aberration at %s: %.3f' % (nm, stars.KAPPA * c2[-1])
    print(s)
print(); print('5. AUWERS\'S THIRTEEN (1727-29), my plain constants in today\'s unit meaned by his weights')
AUW = {'S02': +0.040, 'S04': -0.817, 'S06': -1.878, 'S08': -1.209, 'S09': +0.710, 'S13': +0.435, 'S14': +0.538, 'S15': +0.162, 'S16': -0.069, 'S17': -0.066, 'IH': -0.068, 'XD': -0.045, 'BC': +0.274}
AUWW = {'S02': 82.30, 'S04': 11.56, 'S06': 13.99, 'S08': 4.44, 'S09': 10.51, 'S13': 51.75, 'S14': 3.89, 'S15': 42.24, 'S16': 53.83, 'S17': 54.01, 'IH': 25.33, 'XD': 33.83, 'BC': 60.12}
rall = C(ALL); mine = {}; off = {}
for T in AUW:
    rows = [w for w in table[T] if 1727 <= w['year'] <= 1729]; per = sorted({S0.period(w['year']) for w in rows}); X = np.array([[1.0 if S0.period(w['year']) == q else 0.0 for q in per] + [w['lunar'] - 2.0 * w['solar'], w['aberration']] for w in rows])
    t = np.array([rall['c'][0] * math.cos(w['L']) + rall['c'][1] * math.sin(w['L']) + z[T] * (rall['w'][0] * math.cos(w['L']) + rall['w'][1] * math.sin(w['L'])) for w in rows])
    f = 0.9878 * stars.KAPPA / S0.K0; mine[T] = R.joint({T: rows}, psec, sense, z, -1.0, 'B')['K'] * f; off[T] = mine[T] - S0.K0 * np.linalg.lstsq(X, t, rcond=None)[0][-1] * f
W = sum(AUWW.values()); m1 = sum(mine[T] * AUWW[T] for T in AUW) / W; m2 = sum(off[T] * AUWW[T] for T in AUW) / W
d1 = np.array([mine[T] - 20.4451 - AUW[T] for T in AUW]); pl = np.array([mine[T] - off[T] for T in AUW])
print('   as they stand %.3f; with the fitted terms\' pull taken off %.3f; his 20.461. Mine less his goes with the pull by r = %+.2f' % (m1, m2, float(np.corrcoef(d1, pl)[0, 1])))
print('   star by star, mine less his and the pull: ' + ', '.join('%s %+.2f (%+.2f)' % (T, a, b) for T, a, b in zip(AUW, d1, pl)))
