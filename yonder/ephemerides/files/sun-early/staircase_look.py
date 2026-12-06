"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the printed Sun of one early year less another's on the same date, day by
day through the year, as a string (each figure is the difference less its least value in the pair; months set apart
by a bar).  Two years reckoned apart and rounded would flicker between neighbouring values from day to day; two
copies of one table with a smoothly changing correction would run in long stretches of one value.  Beside it: the
number of changes of value through the year, and the same number for the two years' own circles rounded to the
minute (reckoned apart).     usage: staircase_look.py YEAR YEAR"""
import sys, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('pl', '/home/agent3/regio-year/sun-early/pairs_look_lib.py'); 
import io
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; mdl = ns['mdl']; jdn = bp.jdn; J0 = bp.J0
Y1, Y2 = int(sys.argv[1]), int(sys.argv[2]); A, B = load(Y1), load(Y2)
def circle_round(Y, D):
    days = sorted(D); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); b = np.array([D[k][0] for k in days], float); p = least_squares(lambda q: b - 60.0 * mdl(q, t), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x
    return {k: int(round(v)) for k, v in zip(days, 60.0 * mdl(p, t))}
CA, CB = circle_round(Y1, A), circle_round(Y2, B)
def seq(a, b):
    out = []; 
    for m in range(1, 13):
        for d in range(1, 32):
            k = (m, d)
            if k in a and k in b and k != (2, 29): v = (b[k] - a[k]) % 21600; out.append((m, v - 21600 if v > 10800 else v))
    return out
for nm, a, b in (('the book', {k: v[0] for k, v in A.items()}, {k: v[0] for k, v in B.items()}), ('the two circles rounded', CA, CB)):
    s = seq(a, b); parts = {}; 
    for m, v in s: parts.setdefault(m, []).append(v)
    lo = {m: min(v) for m, v in parts.items()}; ch = sum(1 for i in range(1, len(s)) if s[i][1] != s[i - 1][1] and abs(s[i][1] - s[i - 1][1]) < 30)
    print('%d less %d, %s: %d changes of value through the year' % (Y2, Y1, nm, ch))
    print('   ' + ' | '.join('%+d:' % lo[m] + ''.join(str(min(9, v - lo[m])) for v in parts[m]) for m in sorted(parts)))
