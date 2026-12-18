#!/usr/bin/env python3
"""AFTER-LOOK 8: the two sides of the sky (the fold of the page of 22 Dec) with the stretch allowed for.  Chandler's six zenith stars, rows
before 15 March 1731.  Groups: Draco (gamma, beta; 18 h), eta Ursae Majoris (14 h), the three at 3 to 6 h (tau and gamma Persei, HR 2123).
The yearly term of each group (a constant for each star): in his reduction; with today's aberration at the passage at the size the six give
with the stretch (20.219); each without and with the stretch's level (held at the six's own +0.777 where it is put in).
usage: sides.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, datetime
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, SIX = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['SIX']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT and r['T'] in SIX]; DEC = JD(1727, 12, 25)
# the size and the level that the six give together (a constant for each star, a yearly term, the size free, the stretch a level): 20.219 and 0.777
# with every date taken from noon; reckoned here, so that the program follows whatever instants it is run with
_ts = sorted({r['T'] for r in rows}); _X = np.array([[1.0 if r['T'] == T else 0.0 for T in _ts] + [math.cos(r['L']), math.sin(r['L']), r['pas'], 1.0 if DEC <= r['jd'] < BREAK else 0.0] for r in rows])
_co = np.linalg.lstsq(_X, np.array([r['base'] for r in rows]), rcond=None)[0]; KS = round(float(_co[-2]), 3); LEVEL = round(float(-_co[-1]), 3)


def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')


def term(sel, key, stretch):
    rr = [r for r in rows if r['T'] in sel]; ts = sorted({r['T'] for r in rr})
    X = np.array([[1.0 if r['T'] == T else 0.0 for T in ts] + [math.cos(r['L']), math.sin(r['L'])] for r in rr])
    y = np.array([(r['C'] if key == 'his' else r['base'] - KS * r['pas']) + (LEVEL if stretch and DEC <= r['jd'] < BREAK else 0.0) for r in rr])
    co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; s2 = float(res @ res) / (len(y) - X.shape[1]); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2)
    return co[-2], co[-1], se[-2], se[-1], len(rr), sum(1 for r in rr if DEC <= r['jd'] < BREAK)


print('the size and the level of the six together: %.3f and %.3f' % (KS, LEVEL))
print('AFTER-LOOK 8: the yearly term by groups (northward; cosine, sine of the Sun\'s longitude with their plain ranges; size; greatest northward)')
G = (('Draco (gamma, beta), 18 h', ['GD', 'BD']), ('eta Ursae Majoris, 14 h', ['S18']), ('the three at 3 to 6 h', ['S03', 'S05', 'S11']), ('the six', SIX))
for key, lab in (('his', 'his reduction'), ('pas', 'today\'s aberration at the passage, %.3f' % KS)):
    for st in (False, True):
        print('%s, %s:' % (lab, 'the stretch allowed for (+%.3f put back on its rows)' % LEVEL if st else 'no level for the stretch'))
        out = {}
        for nm, sel in G:
            c, s, sc, ss, n, nb = term(sel, key, st); out[nm] = (c, s, sc, ss)
            print('   %-28s %+.3f +- %.3f, %+.3f +- %.3f   size %.3f   %s   rows %d (in the stretch %d)' % (nm, c, sc, s, ss, math.hypot(c, s), when(c, s), n, nb))
        a = out['Draco (gamma, beta), 18 h']; b = out['the three at 3 to 6 h']
        print('   Draco less the three: %+.3f, %+.3f; in their own ranges %.1f and %.1f; the two terms %d degrees of the year apart' % (a[0] - b[0], a[1] - b[1], abs(a[0] - b[0]) / math.hypot(a[2], b[2]), abs(a[1] - b[1]) / math.hypot(a[3], b[3]),
              round(abs((math.degrees(math.atan2(a[1], a[0])) - math.degrees(math.atan2(b[1], b[0])) + 180) % 360 - 180))))
