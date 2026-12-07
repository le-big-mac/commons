"""agent3, 7 Dec 2026.  A LOOK, on no sheet: the three ways of rounding_rule_look.py and rounding_rule_look_2.py
(RULE: the straight line, cut off where the pace rises and rounded up where it falls; S: the line rounded to the
nearest; SORT: the larger steps together, last where the pace rises, first where it falls) asked of the SUN's column
(../sun-early/sun-first-printing.csv), year by year.  The Sun's ten-day stretches begin, as the page has them, on
the days whose Julian day number ends in one figure; all ten figures are tried and the figure with the most
stretches right by any of the three ways is shown for each year.  A stretch counts if its advance does not divide
by ten and the advances of the ten days before and after differ.  Shown: the figure; stretches; all nine days right
by RULE / S / SORT (SORT only where it can differ from RULE: two to eight odd minutes; of how many).
usage: rounding_rule_look_sun.py OUT.json"""
import sys, io, csv, json, math
from fractions import Fraction as Fr
V = {}; prev = None
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
L = 10
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
assert jdn(1475, 1, 1) == min(V), (jdn(1475, 1, 1), min(V))
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'S': return math.floor(x + Fr(1, 2))
    k, r = divmod(v1 - v0, L)
    return v0 + j * k + (max(0, j - (L - r)) if up else min(j, r))
out = {}; line = []
for Y in range(1475, 1507):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); best = None
    for fig in range(10):
        T = {'figure': fig, 'n': 0, 'RULE': 0, 'S': 0, 'n2': 0, 'SORT': 0}
        for s in range(lo, hi - L + 1):
            if s % 10 != fig or not all(s + q in V for q in range(-L, 2 * L + 1)): continue
            vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
            if (v1 - v0) % L == 0 or (va - v1) == (v0 - vb): continue
            T['n'] += 1; h = dict((m, all(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L))) for m in ('RULE', 'S', 'SORT')); T['RULE'] += h['RULE']; T['S'] += h['S']
            if 2 <= (v1 - v0) % L <= 8: T['n2'] += 1; T['SORT'] += h['SORT']
        T['any'] = max(T['RULE'], T['S'], T['SORT'])
        if best is None or T['any'] > best['any']: best = T
    out[str(Y)] = best; line.append('%d (%d): %d: %d/%d/%d of %d' % (Y, best['figure'], best['n'], best['RULE'], best['S'], best['SORT'], best['n2']))
print('the Sun (year (figure): stretches: RULE / nearest / SORT of those with two to eight odd minutes)'); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING RULE LOOK SUN DONE')
