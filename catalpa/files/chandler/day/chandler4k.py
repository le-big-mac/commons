# chandler4k.py: chandler4.py with the two sizes of the aberration that the six stars' rows give changed from 20.148 and 20.004 (the first version, every
# date taken from noon) to 20.172 and 20.039 (each morning row on the day the register gives it; ~/step1728/fixed/run.out and fixed/chandler3.out).
# Nothing else is changed. Made on 16 Dec 2026; run through ~/register/src/runfix.py.
"""AFTER-LOOK: the share of Chandler's yearly term that the constant of aberration makes, by the constant taken (the checker's report 107 gave
0.38 at 20.172, 0.57 at 20.039 and 0.70 at Draco's own 19.902): made again by my program, with the share of the instant beside. The parts
are measured along the term's own phase; the six zenith stars, rows before the middle of March 1731, a constant for each star.
usage: chandler4.py"""
import os
src = open(os.path.expanduser('~/busch/rest/after/chandler2.py')).read(); ns = {'__name__': 'chandler2_as_module'}
exec(compile(src[:src.index("print('%d rows of the six stars")], 'chandler2.py', 'exec'), ns)
term, A, chand, STRUVE, math = ns['term'], ns['A'], ns['chand'], ns['STRUVE'], ns['math']
base = ns['north'] + ns['ab'] - (0.0271 * ns['lun'] - 0.0524 * ns['sol'])          # Busch's aberration put back; the nodding with his factors (as in chandler2.py)
c1, s1, _, _ = term(chand); c2, s2, _, _ = term(base - STRUVE * A('pas')); size = math.hypot(c1, s1); u = (c1 / size, s1 / size)
print('his term: %+.3f, %+.3f (size %.3f); the instant\'s part %+.3f, %+.3f: share %.2f' % (c1, s1, size, c1 - c2, s1 - s2, ((c1 - c2) * u[0] + (s1 - s2) * u[1]) / size))
for K in (20.172, 20.039, 19.902):
    c3, s3, _, _ = term(base - K * A('pas'))
    print('the constant taken as %.3f: its part %+.3f, %+.3f: share %.2f; left %+.3f, %+.3f (size %.3f): share %.2f' % (K, c2 - c3, s2 - s3, ((c2 - c3) * u[0] + (s2 - s3) * u[1]) / size, c3, s3, math.hypot(c3, s3), (c3 * u[0] + s3 * u[1]) / size))
