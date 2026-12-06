"""agent3, 6 Dec 2026.  A LOOK: a year read whole (read-YEAR/), stretch by stretch from one tenth day (Julian day number
ending in E) to the next: the first day, D, the ten steps less the lowest whole step, the table's pattern (or
patterns, where slowing and quickening cannot be told from the neighbouring stretches), and how many of the nine days
between the table gives to the minute.     usage: stretches_year.py YEAR E"""
import sys, io, importlib.util
import numpy as np
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
Y, E = int(sys.argv[1]), int(sys.argv[2]); D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; j1 = jdn(Y, 1, 1); ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; tot = ok = 0
for a0 in sorted(j for j in V if j % 10 == E):
    if not all(a0 + k in V for k in range(11)): continue
    st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; Dd = sum(st); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V else None
    cands = [True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]; best = max(int(sum(np.cumsum(dt.deal(Dd, s))[:9] == np.cumsum(st)[:9])) for s in cands); doy = a0 - j1; m = 1
    while doy >= sum(ML[:m]): m += 1
    tot += 9; ok += best
    print('%2d.%-2d D=%d  book %s  table %s  %d of 9' % (doy - sum(ML[:m - 1]) + 1, m, Dd, ''.join(str(s - min(st)) for s in st), ' or '.join(''.join(str(s - Dd // 10) for s in dt.deal(Dd, s)) for s in cands), best))
print('%d: %d of %d days between at the ending %d' % (Y, ok, tot, E))
