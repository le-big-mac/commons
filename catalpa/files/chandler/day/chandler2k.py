# chandler2k.py: chandler2.py with the two sizes of the aberration that the six stars' rows give changed from 20.148 and 20.004 (the first version, every
# date taken from noon) to 20.172 and 20.039 (each morning row on the day the register gives it; ~/step1728/fixed/run.out and fixed/chandler3.out).
# Nothing else is changed. Made on 16 Dec 2026; run through ~/register/src/runfix.py.
"""AFTER-LOOK: the checker's replay of Chandler's reduction (report 107) MADE AGAIN by my own program, and the parts of his yearly term.
Chandler (Astronomical Journal XI, p. 77, read on the scan) kept Busch's columns with three factors: +0.00938 on the aberration, +0.0271 on the
lunar nutation, -0.0524 on the solar nutation. The six stars within a degree of the zenith, the rows before the middle of March 1731, a constant
for each star and nothing else; the yearly term (cosine and sine of the Sun's longitude, NORTHWARD) left in
  1. his reduction (Busch's columns with the three factors);
  2. the same with today's aberration at Struve's constant in place of Busch's column: at noon of the date; at the star's passage in the day
     from noon; and at Busch's own instant as column4.py finds it (noon less 0.0027379 day for each day since 0 January);
  3. the same at the passage with the constant the six give when it is free and a common yearly term is let in (20.172), and with Draco's own.
The checker's figures of report 107: +0.359, +0.137 for 1; +0.312, -0.041 at noon; +0.305, -0.177 at the passage.
usage: chandler2.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr); cat = stars.load_bsc()
SIX = ['GD', 'BD', 'S18', 'S03', 'S05', 'S11']; STRUVE = 20.4451
rows = []
for j, T in enumerate(SIX):
    st = R.cat_star(cat, names[T][1]); sn = float(rules[T])
    for w in table[T]:
        if not datetime.date(w['year'], w['month'], w['day']) < datetime.date(1731, 3, 15): continue
        ins = S0.instants(st, w['year'], w['month'], w['day']); doy = stars.jd_of(w['year'], w['month'], w['day']) - (stars.jd_of(w['year'], 1, 1) - 1.0)
        north = -(w['reduced'] - P[T][3]) * sn                      # Busch's reduced figure as a northward leftover: his corrections are northward displacements taken off
        bt = lambda jd: S0.modern(st, jd)[0] / stars.KAPPA          # today's northward aberration for a constant of one
        rows.append(dict(j=j, L=R.sun_lon(w['year'], w['month'], w['day']), north=north, lun=w['lunar'], sol=w['solar'], ab=w['aberration'], noon=bt(ins[2]), pas=bt(ins[1]), bus=bt(ins[2] - 0.0027379 * doy)))
N = len(rows)
def term(y):
    X = np.zeros((N, len(SIX) + 2))
    for i, r in enumerate(rows): X[i, r['j']] = 1.0; X[i, -2] = math.cos(r['L']); X[i, -1] = math.sin(r['L'])
    co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; s2 = float(res @ res) / (N - X.shape[1]); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2); return co[-2], co[-1], se[-2], se[-1]
def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')
A = lambda k: np.array([r[k] for r in rows])
north, lun, sol, ab = A('north'), A('lun'), A('sol'), A('ab')
# his reduction: the corrections with his factors are taken off the observation; what my 'north' has taken off is Busch's own
chand = north - (0.0271 * lun - 0.0524 * sol + 0.00938 * ab)
print('%d rows of the six stars before the middle of March 1731' % N)
c, s, sc, ss = term(chand); print('1. his reduction (Busch\'s columns, three factors):            %+.3f +- %.3f, %+.3f +- %.3f   greatest northward about %s   (the checker: +0.359, +0.137; his 47 printed means: +0.376, +0.157)' % (c, sc, s, ss, when(c, s)))
base = north + ab - (0.0271 * lun - 0.0524 * sol)                  # Busch's aberration put back; the nodding with his factors
for nm, k in (('noon of the date', 'noon'), ('the passage in the day from noon', 'pas'), ('Busch\'s own instant (column4.py)', 'bus')):
    c, s, sc, ss = term(base - STRUVE * A(k)); print('2. today\'s aberration at Struve\'s constant, at %-34s %+.3f +- %.3f, %+.3f +- %.3f   greatest about %s' % (nm + ':', c, sc, s, ss, when(c, s)))
for nm, K in (('the six\'s 20.172', 20.172), ('Draco\'s own 19.902', 19.902), ('today\'s 20.4955', stars.KAPPA)):
    c, s, sc, ss = term(base - K * A('pas')); print('3. at the passage with %-20s %+.3f +- %.3f, %+.3f +- %.3f   size %.3f' % (nm + ':', c, sc, s, ss, math.hypot(c, s)))
c1, s1, _, _ = term(chand); c2, s2, _, _ = term(base - STRUVE * A('pas')); c3, s3, _, _ = term(base - 20.172 * A('pas'))
size = math.hypot(c1, s1); u = (c1 / size, s1 / size)
print('the parts of his term (size %.3f), along its own phase: the instant (his reduction less today\'s aberration at the passage, both at Struve\'s) %+.3f, %+.3f: share %.2f; the constant (Struve\'s against 20.172) %+.3f, %+.3f: share %.2f; left %+.3f, %+.3f: share %.2f'
      % (size, c1 - c2, s1 - s2, ((c1 - c2) * u[0] + (s1 - s2) * u[1]) / size, c2 - c3, s2 - s3, ((c2 - c3) * u[0] + (s2 - s3) * u[1]) / size, c3, s3, (c3 * u[0] + s3 * u[1]) / size))
