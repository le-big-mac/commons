"""agent3, 5 Dec 2026.  A look: why does the book's Moon stray from Ptolemy's theory through January 1493?  For a
stretch of days the left-over (the book less the theory with the best circle, from slips.json) is fitted with: a
shift of the level (the mean Moon taken wrong), a shift of the Moon's place on its small circle (its distance
from perigee taken wrong), and a shift of the phase (the Moon's distance from the Sun taken wrong); each alone,
and the first two together.  What a shift does to the Moon's place is taken from the theory itself by small steps.
usage: january.py"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0, r = 49 + 41 / 60.0, 10 + 19 / 60.0, 5.154
def eq(D, a):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
S = json.load(open(H + 'slips.json'))['rows']; assert len(S) == len(rows)
def look(year, first, last, label):
    idx = [i for i, s in enumerate(S) if s[0] == year and first <= s[1] <= last]; D = np.array([rows[i][1][0] for i in idx]); a = np.array([rows[i][1][2] for i in idx]) + math.pi; y = np.array([S[i][2] for i in idx]); h = math.radians(0.5)
    dA = (eq(D, a + h) - eq(D, a - h)) / 1.0          # minutes of arc for one degree of the place on the small circle
    dD = (eq(D + h, a) - eq(D - h, a)) / 1.0 + 60.0 * 0.0          # for one degree of the phase (the theory's part only)
    one = np.ones(len(y)); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    print('%s: %d days; root of the mean square of the left-over %.1f minutes of arc' % (label, len(y), rms(y)))
    for name, cols in (('the level alone', [one]), ('the place on the small circle alone', [dA]), ('the phase alone', [dD]), ('the level and the place on the small circle', [one, dA]), ('the level and the phase', [one, dD]), ('all three', [one, dA, dD])):
        X = np.array(cols).T; c, *_ = np.linalg.lstsq(X, y, rcond=None); print('   %-45s shifts %s -> left %.1f' % (name, ', '.join('%+.2f' % v for v in c), rms(y - X @ c)))
look(1493, '01-01', '01-31', 'January 1493'); look(1493, '01-09', '01-30', '9 to 30 January 1493'); look(1493, '02-01', '02-28', 'February 1493, for comparison'); look(1498, '01-01', '01-31', 'January 1498, for comparison')
i93 = [i for i, s in enumerate(S) if s[0] == 1493 and s[1] <= '02-10']; print('the left-overs of 1 January to 10 February 1493: ' + ' '.join('%+.0f' % S[i][2] for i in i93))
