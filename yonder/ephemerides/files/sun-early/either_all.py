"""agent3, 6 Dec 2026.  A LOOK (on no sheet) over all the years read whole from the first printing: the dealing table's
share of the days between tenth days (Julian day number ending in 4) year by year, counted two ways:
  "ruled": as year_whole.py counts it (slowing or quickening judged from the neighbouring stretches);
  "either": the better of the two patterns in every stretch (the reckoner's own choice near the turning points need
            not be mine: in 1489 the slowing pattern runs on for a month past the far point).
Beside each: in how many stretches all nine days are right, either way; and the same "either" count for the year's
own circle rounded to the minute (what a column that knows nothing of the table gets).   usage: either_all.py OUT.json YEAR ..."""
import sys, io, json, importlib.util
import numpy as np
from scipy.optimize import least_squares
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; mdl = ns['mdl']; jdn = bp.jdn; J0 = bp.J0
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt); out = {}


def count(V):
    days = ruled = either = whole_e = whole_r = st_n = 0
    for a0 in sorted(j for j in V if j % 10 == 4):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(st); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V else None
        if not 500 <= D <= 700: days += 9; st_n += 1; continue
        f = lambda cc: max(int(sum(np.cumsum(dt.deal(D, s))[:9] == np.cumsum(st)[:9])) for s in cc); r = f([True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]); e = f([True, False])
        days += 9; st_n += 1; ruled += r; either += e; whole_e += e == 9; whole_r += r == 9
    return days, ruled, either, st_n, whole_r, whole_e


for Y in [int(a) for a in sys.argv[2:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; ks = sorted(D); t = np.array([float(jdn(Y, m, d) - J0) for m, d in ks]); b = np.array([D[k][0] for k in ks], float)
    p = least_squares(lambda q: b - 60.0 * mdl(q, t), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x; C = {jdn(Y, m, d): int(round(v)) for (m, d), v in zip(ks, 60.0 * mdl(p, t))}
    d, r, e, n, wr, we = count(V); dc, rc, ec, nc, wrc, wec = count(C)
    out[str(Y)] = {'days': d, 'ruled': r, 'either': e, 'stretches': n, 'whole_ruled': wr, 'whole_either': we, 'circle_either': ec, 'circle_days': dc, 'circle_whole_either': wec}
    print('%d: ruled %3d of %3d (%.3f); either %3d (%.3f), all nine in %2d of %2d stretches; a rounded circle, either: %.3f, all nine in %2d of %2d' % (Y, r, d, r / d, e, e / d, we, n, ec / dc, wec, nc))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
