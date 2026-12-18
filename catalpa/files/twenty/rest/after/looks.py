"""AFTER-LOOKS (made knowing the run): the three fits of the sealed run on parts of the table. The two lines of day "17, 18" are given the day 17.
   parts by time: the first period alone (1727-30); 1727-29 alone (Auwers's years); the later periods alone
   parts by star: Auwers's thirteen compared stars; the ten others; gamma and beta Draconis alone; all but those two;
                  the stars within 1.5 degrees of the zenith; those beyond 3 degrees; each half of the sky by right ascension (0-12 h, 12-24 h)
   and each star's own plain constant with the right sign beside Auwers's printed departure (read on the scan of his p. 645)
usage: looks.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, copy, random, math
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
cat = stars.load_bsc(); psec = {T: P[T][3] for T in table}; sense = {T: float(rules[T]) for T in table}
z = {}; ra = {}
for T in table:
    st = R.cat_star(cat, names[T][1]); ap = stars.apparent(st, stars.jd_of(1730, 1, 1), parts=True)
    z[T] = ap['mean_dec'] / R.AS / 3600.0 - R.LAT; ra[T] = (st['ra'] / 15.0) % 24.0          # the catalogue's right ascension for 2000, in hours: near enough for halves of the sky
    for w in table[T]:
        if w['day'] == 1718: w['day'] = 17
        w['L'] = R.sun_lon(w['year'], w['month'], w['day'])
AUW13 = ['S02', 'S04', 'S06', 'S08', 'S09', 'S13', 'S14', 'S15', 'S16', 'S17', 'IH', 'XD', 'BC']
def part(nm, stars_, years=None):
    tb = {T: [w for w in table[T] if years is None or years[0] <= w['year'] <= years[1]] for T in stars_}
    tb = {T: v for T, v in tb.items() if len(v) >= 3}
    n = sum(len(v) for v in tb.values()); s = '%-52s %2d stars %4d lines:' % (nm, len(tb), n)
    for mode in 'ABC':
        try:
            r = R.joint(tb, psec, sense, z, -1.0, mode); b = R.years_again(tb, psec, sense, z, -1.0, mode, random.Random(7), 200)
            s += '  %s %.3f +- %.3f (years %.3f)' % (mode, r['K'], r['sK'], b[0])
            if mode == 'C': s += '; by the degree %+.3f %+.3f; common %+.3f %+.3f; nodding %.3f' % (r['w'][0], r['w'][1], r['c'][0], r['c'][1], r['N'])
        except Exception as e:
            s += '  %s (cannot: %s)' % (mode, type(e).__name__)
    print(s)
ALL = list(table)
print('right ascensions (hours):', ', '.join('%s %.1f' % (T, ra[T]) for T in sorted(ALL, key=lambda t: ra[t])))
part('all', ALL)
part('the first period alone (1727-30)', ALL, (1727, 1730)); part('1727-29 alone', ALL, (1727, 1729)); part('the later periods alone (1731-47)', ALL, (1731, 1747))
part('Auwers\'s thirteen stars', AUW13); part('Auwers\'s thirteen, 1727-29', AUW13, (1727, 1729)); part('the ten others', [T for T in ALL if T not in AUW13]); part('the ten others, 1727-29', [T for T in ALL if T not in AUW13], (1727, 1729))
part('gamma and beta Draconis alone', ['GD', 'BD']); part('all but gamma and beta Draconis', [T for T in ALL if T not in ('GD', 'BD')])
part('all but Capella', [T for T in ALL if T != 'S08'])
part('within 1.5 degrees of the zenith', [T for T in ALL if abs(z[T]) < 1.5]); part('beyond 3 degrees', [T for T in ALL if abs(z[T]) > 3.0])
part('north of the zenith by over 3 degrees', [T for T in ALL if z[T] > 3.0]); part('south of it by over 2 degrees', [T for T in ALL if z[T] < -2.0])
part('right ascension 0 to 12 hours', [T for T in ALL if ra[T] < 12.0]); part('right ascension 12 to 24 hours', [T for T in ALL if ra[T] >= 12.0])
print()
AUW = {'S02': +0.040, 'S04': -0.817, 'S06': -1.878, 'S08': -1.209, 'S09': +0.710, 'S13': +0.435, 'S14': +0.538, 'S15': +0.162, 'S16': -0.069, 'S17': -0.066, 'IH': -0.068, 'XD': -0.045, 'BC': +0.274}          # READ ON THE SCAN (held-to-scan.md): the machine text had two digits wrong
AUWW = {'S02': 82.30, 'S04': 11.56, 'S06': 13.99, 'S08': 4.44, 'S09': 10.51, 'S13': 51.75, 'S14': 3.89, 'S15': 42.24, 'S16': 53.83, 'S17': 54.01, 'IH': 25.33, 'XD': 33.83, 'BC': 60.12}
print('star by star, a plain fit of his lines with the right sign (a constant for each period): all years; 1727-29; Auwers\'s departure from 20.4451 (read on the scan of his p. 645) and 20.4451 + that')
for T in sorted(ALL, key=lambda t: ra[t]):
    out = '   %-4s %-13s z %+5.2f ra %4.1f h' % (T, names[T][1], z[T], ra[T])
    for yrs in (None, (1727, 1729)):
        rows = [w for w in table[T] if yrs is None or yrs[0] <= w['year'] <= yrs[1]]
        try:
            r = R.joint({T: rows}, psec, sense, z, -1.0, 'B'); out += '  %3d lines %.2f +- %.2f' % (len(rows), r['K'], r['sK'])
        except Exception as e: out += '  (cannot)'
    if T in AUW: out += '   Auwers %+.3f -> %.2f' % (AUW[T], 20.4451 + AUW[T])
    print(out)
print()
m = sum(AUW[T] * AUWW[T] for T in AUW) / sum(AUWW.values())
print('his table replayed: the mean of his thirteen departures by his weights %+.4f (he prints +0.015); 20.4451 + that = %.3f (he prints 20.460); the sum of his weights %.2f' % (m, 20.4451 + m, sum(AUWW.values())))
mine = {}
for T in AUW:
    rows = [w for w in table[T] if 1727 <= w['year'] <= 1729]; r = R.joint({T: rows}, psec, sense, z, -1.0, 'B'); mine[T] = r['K'] * 0.9878 * stars.KAPPA / S0.K0
mm = sum(mine[T] * AUWW[T] for T in AUW) / sum(AUWW.values())
print('my thirteen plain constants of 1727-29 (today\'s unit), meaned with HIS weights: %.3f; mine less his, star by star: %s' % (mm, ', '.join('%s %+.2f' % (T, mine[T] - 20.4451 - AUW[T]) for T in AUW)))
