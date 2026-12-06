"""agent3, 6 Dec 2026.  A LOOK: how much of the two years read whole (from which the table was read off) does the
table of deal_table.py give back?  For every stretch from one tenth day to the next with all eleven days read: the
book's ten steps against the table's, the half of the year being judged from the neighbouring stretches (slowing if
the stretch before is longer than the stretch after; if they are equal or one is missing, either pattern counts).
Beside it: the year's circle rounded to the minute, judged the same way (how often does a rounded circle happen to
follow the table?).     usage: deal_check.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; R = bp.R; out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; B = {}; C = {}; lab = {}
    for x in E['rows']:
        j = jdn(y, x['month'], x['day']); t = j - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point']); c = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))); C[j] = int(round(c)); lab[j] = '%d.%d' % (x['day'], x['month'])
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        b = 60.0 * x['book_sun']; B[j] = int(round(c + ((b - c + 10800.0) % 21600.0 - 10800.0)))
    o = {}
    for nm, V in (('book', B), ('circle', C)):
        blocks = 0; whole = 0; days = 0; ok = 0; miss = []
        for a0 in sorted(j for j in V if j % 10 == 4):
            if not all(a0 + k in V for k in range(11)): continue
            st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(st); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V and a0 + 10 in V else None
            cands = [True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]; best = int(max(int(sum(np.cumsum(dt.deal(D, s))[:9] == np.cumsum(st)[:9])) for s in cands))
            blocks += 1; days += 9; ok += best; whole += best == 9
            if best < 9 and nm == 'book': miss.append('%s (D=%d, %s; the table: %s)' % (lab[a0], D, ''.join(str(s - min(st)) for s in st), ' or '.join(''.join(str(s - D // 10) for s in dt.deal(D, s)) for s in cands)))
        o[nm] = {'blocks': blocks, 'whole': whole, 'days': days, 'days_right': int(ok)}
        print('%d, %s: %d stretches of ten days; the table gives all nine days between in %d of them; of the %d days between, %d to the minute' % (y, nm, blocks, whole, days, ok))
        if nm == 'book': print('   where the book departs from the table: ' + '; '.join(miss)); o['departs'] = miss
    out[str(y)] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
