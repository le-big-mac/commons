"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at HALF the years only (1485 to 1494; the years 1495 to 1505 are kept
unseen for a sheet): how were the two outer steps of a three-day row of Mercury's table set?  For rows whose middle
step m is a third of the row's advance to the nearest minute (the fours of mercury_third.py at the tables' own
days), with the rows before and after in the same part of the same round: the first gap a = m - (first step) and
the second gap b = (last step) - m are held against simple rules made of the neighbouring rows' middle steps and
advances.  For each rule: in how many rows it gives the gap exactly, and to within a minute.
usage: outer_steps_look.py OUT.json FIRSTYEAR LASTYEAR"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a_ = src.index('import sys, io, re, json, contextlib, importlib.util'); b_ = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a_:b_], g)
bp, V, RY = g['bp'], g['V'], g['RY']; y0, y1 = int(sys.argv[2]), int(sys.argv[3]); rnd = lambda x: int(math.floor(x + 0.5)); R = []
for Y in range(y0, y1 + 1):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
    for r in RY[str(Y)]['rounds']:
        for ks in (range(0, 40, 3), range(76, 113, 3)):
            rows = []
            for k in ks:
                j = r['first_noon_jdn'] + k
                if lo <= j and j + 3 <= hi and all(j + q in V for q in (0, 1, 2, 3)) and all(abs(V[j + q + 1] - V[j + q]) < 300 for q in (0, 1, 2)): rows.append((k, [V[j + q + 1] - V[j + q] for q in (0, 1, 2)]))
                else: rows.append((k, None))
            for i in range(1, len(rows) - 1):
                if rows[i][1] is None or rows[i - 1][1] is None or rows[i + 1][1] is None: continue
                p, c, n = rows[i - 1][1], rows[i][1], rows[i + 1][1]; Dp, Dc, Dn = sum(p), sum(c), sum(n)
                if abs(Dc - 3 * c[1]) > 1: continue
                R.append({'a': c[1] - c[0], 'b': c[2] - c[1], 'mp': p[1], 'm': c[1], 'mn': n[1], 'Dp': Dp, 'D': Dc, 'Dn': Dn, 'rem': Dc - 3 * c[1], 'p3': p[2], 'n1': n[0]})
rules = {'a = a third of (this middle step less the one before)': lambda x: (x['a'], rnd((x['m'] - x['mp']) / 3.0)),
         'b = a third of (the next middle step less this one)': lambda x: (x['b'], rnd((x['mn'] - x['m']) / 3.0)),
         'a = a ninth of (this advance less the one before)': lambda x: (x['a'], rnd((x['D'] - x['Dp']) / 9.0)),
         'b = a ninth of (the next advance less this one)': lambda x: (x['b'], rnd((x['Dn'] - x['D']) / 9.0)),
         'a = an eighteenth of (the next advance less the one before)': lambda x: (x['a'], rnd((x['Dn'] - x['Dp']) / 18.0)),
         'b = an eighteenth of (the next advance less the one before)': lambda x: (x['b'], rnd((x['Dn'] - x['Dp']) / 18.0)),
         'a = a sixth of (the next middle step less the one before)': lambda x: (x['a'], rnd((x['mn'] - x['mp']) / 6.0)),
         'b = a sixth of (the next middle step less the one before)': lambda x: (x['b'], rnd((x['mn'] - x['mp']) / 6.0)),
         'the first step = the middle step before plus two thirds of the way to this one': lambda x: (x['m'] - x['a'], x['mp'] + rnd(2 * (x['m'] - x['mp']) / 3.0)),
         'the last step = this middle step plus a third of the way to the next': lambda x: (x['m'] + x['b'], x['m'] + rnd((x['mn'] - x['m']) / 3.0)),
         'the last step of the row before and the first of this one are equal or one apart, the way the middle steps go': lambda x: (1, 1 if 0 <= (x['m'] - x['a'] - x['p3']) * (1 if x['m'] >= x['mp'] else -1) <= 1 else 0)}
out = {'rows': len(R), 'rules': {}}; print('%d rows of %d to %d with the middle step a third of the advance and a row on either side' % (len(R), y0, y1))
for name, f in rules.items():
    ex = sum(1 for x in R if f(x)[0] == f(x)[1]); w1 = sum(1 for x in R if abs(f(x)[0] - f(x)[1]) <= 1); out['rules'][name] = [ex, w1]; print('   %-112s exact in %4d (%.2f), within one in %4d (%.2f)' % (name + ':', ex, ex / float(len(R)), w1, w1 / float(len(R))))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
