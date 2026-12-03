# Referee ta, T200, second look, run 3: the gap between the two top rows of (I*) at every even size from 150 to 200;
# and, as an ASSUMPTION only (no text gives NP beyond 200), the same rules carried to 300 with NP(m)/Z(m) held at its value of 200,
# to see whether "the top row of (I*) should be expected to change" holds under the condition that the text names.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab3 import *
from fractions import Fraction

t0 = time.time()
star, circ = read_sa()
print('closing bound for O/Z at 200: %.9f; at 150: %.9f; sqrt(pi/2) - 1 = %.9f; (bound at 200 + 1) / sqrt(pi/2) = %.9f' % (
    largestX(200) / Z(200) - 1, largestX(150) / Z(150) - 1, (3.141592653589793 / 2) ** 0.5 - 1, (largestX(200) / Z(200)) / (3.141592653589793 / 2) ** 0.5))
print('bound falls at every even step from 26 to 400:', all(Fraction(largestX(m), Z(m)) > Fraction(largestX(m + 2), Z(m + 2)) for m in range(26, 400, 2)))
for name, tab in (('star', star), ('circ', circ)):
    nu = Fraction(tab[200], Z(200))
    f = lambda m, tab=tab, nu=nu: tab[m] if m <= 200 else 2 * ((nu * Z(m)) // 2)
    S, R = run_I(18, 300, npfun=f, keep=True)
    print('=== statement', name, ': to 300 with NP(m) = 2*floor(nu*Z(m)/2) beyond 200, nu = NP(200)/Z(200) = %.6f (an assumption, not a statement of a text); run %.0f s' % (float(nu), time.time() - t0))
    out = []
    for m in range(150, 301, 2):
        rows = sorted(R[m]['rows'], key=lambda x: -x['num'])[:2]
        gap = (rows[0]['num'] - rows[1]['num']) / Z(m)
        out.append((m, rows[0]['split'], rows[1]['split'], gap, (S.b[m] - Z(m)) / Z(m), share_up(S.b[m], m)))
    print('  sizes 150 to 200 (the table itself): top, second, (top - second)/Z:')
    for m, a, b2, gap, o, sh in out:
        if m <= 200 and m % 10 == 0:
            print('     %d %s %s %.6f  O/Z %.6f' % (m, a, b2, gap, o))
    g = [x[3] for x in out if x[0] <= 200 and x[1] == (x[0] - 12, 6, 6) and x[2] == (x[0] - 4, 2, 2)]
    print('  sizes 150..200 with top (m-12,6,6) and second (m-4,2,2):', len(g), '; the gap falls at every step:', all(g[i + 1] < g[i] for i in range(len(g) - 1)) if g else None)
    print('  beyond 200 under the assumption:')
    last = None
    for m, a, b2, gap, o, sh in out:
        if m > 200:
            shape = 'm-12,6,6' if a == (m - 12, 6, 6) else 'm-4,2,2' if a == (m - 4, 2, 2) else 'm-20,10,10' if a == (m - 20, 10, 10) else str(a)
            if shape != last:
                print('     from %d the top row is %s (second %s, gap %.6f, O/Z %.6f, share %s)' % (m, shape, b2, gap, o, fmt5(sh)))
                last = shape
    print('     at 300: top %s second %s gap %.6f O/Z %.6f share %s; all sizes 202..300 close: %s' % (out[-1][1], out[-1][2], out[-1][3], out[-1][4], fmt5(out[-1][5]),
          all(closes(S.b[m], m) for m in range(202, 301, 2))))
    del S, R
print('time %.0f s' % (time.time() - t0))
