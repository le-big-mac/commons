# chandler5k.py: chandler5.py with the two sizes of the aberration that the six stars' rows give changed from 20.148 and 20.004 (the first version, every
# date taken from noon) to 20.172 and 20.039 (each morning row on the day the register gives it; ~/step1728/fixed/run.out and fixed/chandler3.out).
# Nothing else is changed. Made on 16 Dec 2026; run through ~/register/src/runfix.py.
"""AFTER-LOOK (for the page on Chandler, after the checker's report 110): sizes and seasons, step by step, and the two sides of the sky.
The six zenith stars, rows before the middle of March 1731, a constant for each star and a yearly term (northward: cosine, sine of the Sun's
longitude). Steps: (1) his reduction (Busch's columns with his three factors); (2) the aberration put at each star's passage, his size kept
(20.4451); (3) the size these observations give with a common yearly term let in (20.172); (3b) the size they give without one (20.039).
For the six together and for the two sides: gamma and beta Draconis; the three stars at 3 to 6 hours. Then what steps 2 and 3 take away from
each side (the part made by the early column and the short size), and the part of a day by which Bessel's rule sets each star's passage after
the table's own moment.
usage: chandler5.py"""
import os, math, datetime
src = open(os.path.expanduser('~/busch/rest/after/chandler3.py')).read(); ns = {'__name__': 'chandler3_as_module'}
exec(compile(src[:src.index("print(); print('2 and 3. the yearly term by groups")], 'chandler3.py', 'exec'), ns)
fit, GROUPS, STRUVE, np, names, cat, R, stars = ns['fit'], ns['GROUPS'], ns['STRUVE'], ns['np'], ns['names'], ns['cat'], ns['R'], ns['stars']
def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')
def ang(a, b): return abs((math.degrees(math.atan2(a[1], a[0])) - math.degrees(math.atan2(b[1], b[0])) + 180.0) % 360.0 - 180.0)
T = {}
for nm, Ts in GROUPS:
    n = len(Ts); row = {}
    for key, kind, K in (('his', 'his', None), ('passage', 'pas', STRUVE), ('k148', 'pas', 20.172), ('k004', 'pas', 20.039)):
        co, se, N = fit(Ts, kind, K) if kind == 'pas' else fit(Ts, 'his'); row[key] = (co[n], co[n + 1], se[n], se[n + 1])
    T[nm] = row
    print('%-26s (1) his reduction %+.3f, %+.3f: size %.3f, greatest northward %s | (2) at the passage %+.3f, %+.3f: size %.3f, %s | (3) and the size 20.172: %+.3f, %+.3f: size %.3f, %s | (3b) the size 20.039: %+.3f, %+.3f: size %.3f, %s'
          % (nm, row['his'][0], row['his'][1], math.hypot(*row['his'][:2]), when(*row['his'][:2]), row['passage'][0], row['passage'][1], math.hypot(*row['passage'][:2]), when(*row['passage'][:2]),
             row['k148'][0], row['k148'][1], math.hypot(*row['k148'][:2]), when(*row['k148'][:2]), row['k004'][0], row['k004'][1], math.hypot(*row['k004'][:2]), when(*row['k004'][:2])))
six = T['the six']; print('the six: from (1) to (2) the swing is %.2f of its size and comes %.0f days earlier; from (1) to (3) it is %.2f of its size' % (math.hypot(*six['passage'][:2]) / math.hypot(*six['his'][:2]), ang(six['his'], six['passage']) / 360.0 * 365.25, math.hypot(*six['k148'][:2]) / math.hypot(*six['his'][:2])))
d = T['Draco (gamma, beta), 18 h']; t = T['the three at 3 to 6 h']
made_d = (d['his'][0] - d['k148'][0], d['his'][1] - d['k148'][1]); made_t = (t['his'][0] - t['k148'][0], t['his'][1] - t['k148'][1])
print('THE TWO SIDES in his reduction: Draco %+.3f, %+.3f (size %.3f); the three %+.3f, %+.3f (size %.3f); apart %.0f degrees of the year' % (d['his'][0], d['his'][1], math.hypot(*d['his'][:2]), t['his'][0], t['his'][1], math.hypot(*t['his'][:2]), ang(d['his'], t['his'])))
print('   the fits\' own ranges: Draco %.3f, %.3f; the three %.3f, %.3f; Draco less the three stands %.1f and %.1f of its ranges from nought' % (d['his'][2], d['his'][3], t['his'][2], t['his'][3], abs(d['his'][0] - t['his'][0]) / math.hypot(d['his'][2], t['his'][2]), abs(d['his'][1] - t['his'][1]) / math.hypot(d['his'][3], t['his'][3])))
print('   what the early column and the size 20.172 make of each side (step 1 less step 3): Draco %+.3f, %+.3f (size %.3f, greatest %s); the three %+.3f, %+.3f (size %.3f, greatest %s); apart %.0f degrees' % (made_d[0], made_d[1], math.hypot(*made_d), when(*made_d), made_t[0], made_t[1], math.hypot(*made_t), when(*made_t), ang(made_d, made_t)))
print('   what they do not make (step 3): Draco %+.3f, %+.3f (size %.3f); the three %+.3f, %+.3f (size %.3f); apart %.0f degrees' % (d['k148'][0], d['k148'][1], math.hypot(*d['k148'][:2]), t['k148'][0], t['k148'][1], math.hypot(*t['k148'][:2]), ang(d['k148'], t['k148'])))
print('the part of a day that Bessel\'s rule adds for each of the six (g\' = (right ascension of 1730 + 5h 20m) / 24h, less whole days):')
for Tn in GROUPS[3][1]:
    st = R.cat_star(cat, names[Tn][1]); jd = stars.jd_of(1730, 1, 1); ra_h = None
    try: ra_h = math.degrees(stars.apparent(st, jd)[0]) / 15.0
    except Exception: ra_h = st['ra'] / 15.0
    print('   %-4s %-12s right ascension %5.2f h: g\' = %.3f' % (Tn, names[Tn][1], ra_h % 24.0, ((ra_h + 5.0 + 20.0 / 60.0) / 24.0) % 1.0))
