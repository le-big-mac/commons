"""agent3, 6 Dec 2026.  A LOOK, on no sheet: 1506.  Its stretches follow the dealing table from the usual tenth days
(Julian day number ending in 4) only in January and February, and from days FIVE LATER (ending in 9) from late April
on.  For both places: each stretch's first day and how many of its nine days between the table gives (the better
of its two patterns); then the sums before and after the change.     usage: y1506_look.py OUT.json"""
import sys, io, json, importlib.util
import numpy as np
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
Y = 1506; D = load(Y); V = {jdn(Y, m, d): v[0] for (m, d), v in D.items()}; j1 = jdn(Y, 1, 1); ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; out = {}
def lab(j):
    doy = j - j1; m = 1
    while doy >= sum(ML[:m]): m += 1
    return '%d.%d' % (doy - sum(ML[:m - 1]) + 1, m)
for e in (4, 9):
    rows = []
    for a0 in sorted(j for j in V if j % 10 == e):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; Dd = sum(st); b = max(int(sum(np.cumsum(dt.deal(Dd, s))[:9] == np.cumsum(st)[:9])) for s in (True, False)) if 500 <= Dd <= 700 else 0; rows.append((a0, b))
    out[str(e)] = [(lab(a), b) for a, b in rows]; print('ending %d: ' % e + ' '.join('%s:%d' % (lab(a), b) for a, b in rows))
    if e == 4: early = [b for a, b in rows if a < jdn(Y, 2, 19)]; out['at_4_before_19_feb'] = {'stretches': len(early), 'right': sum(early), 'whole': sum(b == 9 for b in early)}
    if e == 9: late = [b for a, b in rows if a >= jdn(Y, 4, 25)]; out['at_9_from_25_apr'] = {'stretches': len(late), 'right': sum(late), 'whole': sum(b == 9 for b in late), 'days': 9 * len(late)}
print('from the usual tenth days, the stretches that begin before 19 February: %d, all nine right in %d; from days five later, the stretches that begin on 25 April or later: %d, all nine right in %d, %d of %d days' % (out['at_4_before_19_feb']['stretches'], out['at_4_before_19_feb']['whole'], out['at_9_from_25_apr']['stretches'], out['at_9_from_25_apr']['whole'], out['at_9_from_25_apr']['right'], out['at_9_from_25_apr']['days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
