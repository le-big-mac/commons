"""agent3, 6 Dec 2026.  [deal_test.py with the cut of the years moved from 1482/1483 to 1484/1485 by make_85.py; nothing else is changed.]
  The table of dealing tried on the other thirty years (sheet expectations-5.md).
Rows: the first printing's aspect-day rows as in behind_print.py (the one circle of sun-year/; rows more than 3
minutes of arc off left out), the years 1493 and 1498 left out.  A stretch: a tenth day (Julian day number ending in
4) and the next, both read.  The table of deal_table.py makes the nine days between from the two printed places; a
read day between is right if the table gives its printed minute.  Slowing or quickening is judged from the circle:
its ten days before the stretch less its ten days after, more than +0.5 minutes of arc: slowing; less than -0.5:
quickening; otherwise either pattern counts (the one that gives more days right).  The same count is made on the
circle (with each year's line) rounded to the minute on the same days.     usage: deal_test.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; BK = {}; CI = {}; YR = {}; LAB = {}
for y in bp.YEARS:
    if y in (1493, 1498): continue
    for (m, d), (r, P) in bp.BOOK[y].items():
        j = jdn(y, m, d); b = P + r; assert abs(b - round(b)) < 1e-6, (y, m, d, b); BK[j] = int(round(b)); CI[j] = int(round(P)); YR[j] = y; LAB[j] = '%d.%d.%d' % (d, m, y)
circ = lambda j: 60.0 * float(bp.model(np.array([float(j - J0)]))[0])


def count(V, lo, hi):
    days = right = st2 = st2ok = stretches = 0; miss = []; per = {}
    for a0 in sorted(j for j in V if j % 10 == 4 and lo <= YR[j] <= hi):
        if a0 + 10 not in V: continue
        between = [q for q in range(a0 + 1, a0 + 10) if q in V]
        if not between: continue
        D = V[a0 + 10] - V[a0]; g = (circ(a0) - circ(a0 - 10)) - (circ(a0 + 20) - circ(a0 + 10)); cands = [True] if g > 0.5 else ([False] if g < -0.5 else [True, False]); best = -1
        for s in cands:
            cs = np.cumsum(dt.deal(D, s)) if 500 <= D <= 700 else np.zeros(10); ok = [int(V[a0] + cs[q - a0 - 1]) == V[q] for q in between]
            if sum(ok) > best: best = sum(ok); okb = ok
        stretches += 1; days += len(between); right += best; per.setdefault(YR[a0], [0, 0]); per[YR[a0]][0] += len(between); per[YR[a0]][1] += best
        if len(between) >= 2: st2 += 1; st2ok += best == len(between)
        if best < len(between): miss.append('%s (D=%d; %d of %d between wrong)' % (LAB[a0], D, len(between) - best, len(between)))
    return {'stretches': stretches, 'days': days, 'right': int(right), 'share': right / days if days else None, 'stretches_2': st2, 'stretches_2_all_right': int(st2ok), 'share_stretches': st2ok / st2 if st2 else None, 'miss': miss, 'by_year': {str(k): v for k, v in sorted(per.items())}}


out = {}
for nm, lo, hi in (('1485 to 1506', 1485, 1506), ('1475 to 1484', 1475, 1484)):
    o = {'book': count(BK, lo, hi), 'circle': count(CI, lo, hi)}; out[nm] = o
    for w in ('book', 'circle'):
        c = o[w]; print('%s, %s: %d stretches with both tenth days read; %d read days between, the table gives %d to the minute (%.3f); of %d stretches with two read days between or more, every one right in %d (%.3f)' % (nm, w, c['stretches'], c['days'], c['right'], c['share'], c['stretches_2'], c['stretches_2_all_right'], c['share_stretches']))
    print('   by year (book; read days between: right): ' + ' '.join('%s:%d/%d' % (k, v[1], v[0]) for k, v in o['book']['by_year'].items()))
    print('   the book\'s stretches with a day wrong: ' + '; '.join(o['book']['miss'][:60]))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
