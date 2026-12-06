"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  1495 has its tenth days close to the circle and yet does not follow the
dealing table.  Is it filled by plain rounding instead?  Between two tenth days D minutes apart, day j gets the
first day's place plus j D / 10 rounded to the NEAREST whole minute (a half taken up, or a half taken down: the
better of the two in each stretch).  For every year read whole: the share of the days between that this gives to the
minute, beside the dealing table's share (the better of its two patterns).     usage: nearest_look.py OUT.json YEAR ..."""
import sys, io, json, math, importlib.util
import numpy as np
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt); out = {}
for Y in [int(a) for a in sys.argv[2:]]:
    D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; days = tab = near = wt = wn = n = 0
    for a0 in sorted(j for j in V if j % 10 == 4):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; Dd = sum(st); cum = np.cumsum(st)[:9]; n += 1; days += 9
        if not 500 <= Dd <= 700: continue
        t = max(int(sum(np.cumsum(dt.deal(Dd, s))[:9] == cum)) for s in (True, False))
        up = np.array([math.floor(j * Dd / 10.0 + 0.5) for j in range(1, 10)]); dn = np.array([math.ceil(j * Dd / 10.0 - 0.5) for j in range(1, 10)]); m_ = max(int((up == cum).sum()), int((dn == cum).sum()))
        tab += t; near += m_; wt += t == 9; wn += m_ == 9
    out[str(Y)] = {'days': days, 'table': tab, 'nearest': near, 'stretches': n, 'whole_table': wt, 'whole_nearest': wn}
    print('%d: the table %3d of %3d (%.3f; whole %2d of %2d)   nearest %3d (%.3f; whole %2d)' % (Y, tab, days, tab / days, wt, n, near, near / days, wn))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
