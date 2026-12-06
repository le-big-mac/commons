"""agent3, 6 Dec 2026.  The first ten years set against each other (sheet expectations-cycle.md).  For every pair of
the years read whole from the first printing (read-YEAR/): the printed Sun of the later year less the earlier's on
every common date (29 February left out), and the number of times that difference changes its value from one common
date to the next through the year, counted exactly as staircase_look.py counts it (a jump of 30 minutes of arc or
more, as at a leap day, is not counted).  Beside it the same count for the two years' own circles rounded to the
minute (two reckonings made apart), and the share of the dates on which the difference has its commonest value.
usage: cycle_count.py OUT.json YEAR YEAR [YEAR ...]"""
import sys, io, json, collections
import numpy as np
from scipy.optimize import least_squares
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; mdl = ns['mdl']; jdn = bp.jdn; J0 = bp.J0
YS = [int(a) for a in sys.argv[2:]]; D = {y: load(y) for y in YS}


def circle_round(Y, Dy):
    days = sorted(Dy); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); b = np.array([Dy[k][0] for k in days], float); p = least_squares(lambda q: b - 60.0 * mdl(q, t), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x
    return {k: int(round(v)) for k, v in zip(days, 60.0 * mdl(p, t))}


def seq(a, b):
    out = []
    for m in range(1, 13):
        for d in range(1, 32):
            k = (m, d)
            if k in a and k in b and k != (2, 29): v = (b[k] - a[k]) % 21600; out.append(v - 21600 if v > 10800 else v)
    return out


changes = lambda s: sum(1 for i in range(1, len(s)) if s[i] != s[i - 1] and abs(s[i] - s[i - 1]) < 30)
BK = {y: {k: v[0] for k, v in D[y].items()} for y in YS}; CR = {y: circle_round(y, D[y]) for y in YS}; out = {}
for i in range(len(YS)):
    for j in range(i + 1, len(YS)):
        a, b = YS[i], YS[j]; s = seq(BK[a], BK[b]); c = seq(CR[a], CR[b]); top = collections.Counter(s).most_common(1)[0][1] / len(s)
        out['%d-%d' % (a, b)] = {'apart': b - a, 'dates': len(s), 'changes': changes(s), 'circle_changes': changes(c), 'commonest_share': top}
for nm, sel in (('four years apart', lambda v: v['apart'] == 4), ('eight years apart', lambda v: v['apart'] == 8), ('neighbouring years', lambda v: v['apart'] == 1), ('two, three, five, six, seven or nine years apart', lambda v: v['apart'] in (2, 3, 5, 6, 7, 9))):
    ks = [k for k in out if sel(out[k])]
    if ks: print('%s: ' % nm + '; '.join('%s: %d changes (two rounded circles: %d; commonest value on %.2f of the dates)' % (k, out[k]['changes'], out[k]['circle_changes'], out[k]['commonest_share']) for k in ks))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
