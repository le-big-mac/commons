"""agent3, 6 Dec 2026, night.  The page's referee, having read Nothaft's paper (the old texts reckon a body's place
from the first day of each month, then at intervals), counted the Sun's column of the first ten years by the days
of the MONTH and found it filled in between about every tenth day (its twenty-fourth look).  This is my own count
of that, from the whole column (sun-first-printing.csv), with the clean test of straightness of after17.py:
 (A) as the referee counted: stretches of ten days from the d-th, the (d+10)th and the (d+20)th of every month,
     for d = 1 .. 10;
 (B) whole stretches between reckoned days, whatever their length: from the 1st to the 11th, the 11th to the 21st
     and the 21st to the 1st of the next month; and the same from the 10th to the 20th, the 20th to the last day
     of the month and from there to the 10th of the next; and from the 5th, 15th, 25th (to the 5th of the next);
     and pattern (B1) moved on by k days, k = 0 .. 9, for a yardstick.
Shares by year and for groups of years.                    usage: month_days_look.py OUT.json"""
import sys, csv, json
S = '/home/agent3/regio-year/'
import importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location('bp', S + 'sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
jdn = bp.jdn; V = {}; prev = None
for r in csv.DictReader(open(S + 'sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None and j - prev[0] == 1: v += 1800 * round((prev[1] - v) / 1800.0)
    elif prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def kind(a0, L):
    if not all(a0 + i in V for i in range(L + 1)): return None
    Dd = V[a0 + L] - V[a0]; lo, hi = 0.0, 1.0
    for i in range(1, L):
        c = V[a0 + i] - V[a0]; lo = max(lo, c - i * Dd / float(L)); hi = min(hi, c + 1 - i * Dd / float(L))
    if lo < hi - 1e-9: return True
    if Dd % L and all(V[a0 + i] - V[a0] == (i * Dd) // L + 1 for i in range(1, L)): return True
    if Dd % L and all(V[a0 + i] - V[a0] == -((-i * Dd) // L) - 1 for i in range(1, L)): return True
    return False
ML = lambda y: [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def count(marks):
    a = b = 0
    for x, y in marks:
        k = kind(x, y - x)
        if k is not None: b += 1; a += k
    return [a, b]
out = {}; YEARS = list(range(1475, 1507))
for y in YEARS:
    A = [count([(jdn(y, m, d + 10 * i), jdn(y, m, d + 10 * i) + 10) for m in range(1, 13) for i in range(3)]) for d in range(1, 11)]
    def chain(days, k=0):          # reckoned days by the day of the month (a day beyond the month's end means its last day), each stretch running to the next reckoned day
        ms = []
        for m in range(1, 13):
            for d in days: ms.append(jdn(y, m, min(d, ML(y)[m - 1])) + k)
        ms.append((jdn(y + 1, 1, days[0]) if y < 1506 else ms[-1]) + (k if y < 1506 else 0)); ms = sorted(set(ms)); return count(list(zip(ms, ms[1:])))
    out[str(y)] = {'A': A, 'B_1_11_21': chain((1, 11, 21)), 'B_10_20_last': chain((10, 20, 31)), 'B_5_15_25': chain((5, 15, 25)), 'B1_moved': [chain((1, 11, 21), k) for k in range(10)]}
def tot(ys, f): 
    a = b = 0
    for y in ys: x = f(out[str(y)]); a += x[0]; b += x[1]
    return a, b
G = {'1475, 1477, 1478, 1480': [1475, 1477, 1478, 1480], '1475 to 1484 without 1476': [y for y in range(1475, 1485) if y != 1476], '1476': [1476], '1479': [1479], '1481 to 1484': [1481, 1482, 1483, 1484], '1485': [1485], '1486 to 1506': list(range(1486, 1507))}
out['groups'] = {}
for nm, ys in G.items():
    g = {'A_from_1_11_21': tot(ys, lambda o: o['A'][0]), 'A_from_5_15_25': tot(ys, lambda o: o['A'][4]), 'A_from_10_20_30': tot(ys, lambda o: o['A'][9]), 'A_by_start': [tot(ys, lambda o, d=d: o['A'][d]) for d in range(10)],
         'B_1_11_21': tot(ys, lambda o: o['B_1_11_21']), 'B_10_20_last': tot(ys, lambda o: o['B_10_20_last']), 'B_5_15_25': tot(ys, lambda o: o['B_5_15_25']), 'B1_moved': [tot(ys, lambda o, k=k: o['B1_moved'][k]) for k in range(10)]}
    out['groups'][nm] = g
    print('%s:\n   (A) ten days from the 1st, 11th, 21st: %d of %d; from the 5th, 15th, 25th: %d of %d; from the 10th, 20th, 30th: %d of %d; by first day 1 to 10: %s' % ((nm,) + g['A_from_1_11_21'] + g['A_from_5_15_25'] + g['A_from_10_20_30'] + (' '.join('%d' % a for a, b in g['A_by_start']),)))
    print('   (B) whole stretches 1st-11th-21st-1st: %d of %d; 10th-20th-last-10th: %d of %d; 5th-15th-25th-5th: %d of %d; the first pattern moved on by 0 to 9 days: %s' % (g['B_1_11_21'] + g['B_10_20_last'] + g['B_5_15_25'] + (' '.join('%d/%d' % x for x in g['B1_moved']),)))
print('by year, (B) 1st-11th-21st-1st against the same moved on by five days: ' + ' '.join('%d:%d/%d|%d/%d' % (y, out[str(y)]['B_1_11_21'][0], out[str(y)]['B_1_11_21'][1], out[str(y)]['B1_moved'][5][0], out[str(y)]['B1_moved'][5][1]) for y in YEARS))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
