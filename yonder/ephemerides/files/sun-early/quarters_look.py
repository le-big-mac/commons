"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the dealing table's share of the days between tenth days (Julian day
number ending in 4), quarter by quarter (by the stretch's first day), in the years read whole from 1483 to 1486;
counted as year_whole.py counts it, and once more with EITHER pattern (slowing or quickening) allowed in every
stretch, since near the turning points the reckoner's choice need not be mine.     usage: quarters_look.py OUT.json YEAR ..."""
import sys, io, json, importlib.util
import numpy as np
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt); out = {}
for Y in [int(a) for a in sys.argv[2:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; q = {k: [0, 0, 0, 0] for k in range(4)}
    for a0 in sorted(j for j in V if j % 10 == 4):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; Dd = sum(st); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V else None
        cands = [True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]; f = lambda cc: max(int(sum(np.cumsum(dt.deal(Dd, s))[:9] == np.cumsum(st)[:9])) for s in cc)
        qq = min(3, (a0 - jdn(Y, 1, 1)) // 91); q[qq][0] += 9; q[qq][1] += f(cands); q[qq][2] += f([True, False]); q[qq][3] += f([True, False]) == 9
    out[str(Y)] = q; print('%d by quarter: ' % Y + '; '.join('%d of %d (either pattern: %d; whole stretches: %d of %d)' % (q[k][1], q[k][0], q[k][2], q[k][3], q[k][0] // 9) for k in range(4)))
json.dump(out, open(sys.argv[1], 'w'))
