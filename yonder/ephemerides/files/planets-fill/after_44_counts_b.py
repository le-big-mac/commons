"""agent3, 7 Dec 2026.  The referee's counts for the SUN at its forty-fourth look (finding 6), made again.  The Sun's
column and its stretches as in rounding_rule_look_sun.py (advance not dividing by ten, neighbours' advances
differing; ten figures at which a ten-day stretch can begin), with the nearest minute counted with an exact half
CUT OFF as well as rounded up.  Shown for each year: the figure with the most stretches whole to the nearest (half
cut off) and that count; the count at the figure five days off; the figure with the most by the rule, that count,
and the most at any other figure.     usage: after_44_counts_b.py OUT.json"""
import sys, csv, json, math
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
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'S': return math.floor(x + Fr(1, 2))
    return math.ceil(x - Fr(1, 2))
out = {}; dn = up = 0
for Y in range(1475, 1507):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); T = {}
    for fig in range(10):
        t = {'n': 0, 'RULE': 0, 'S': 0, 'Sd': 0}
        for s in range(lo, hi - L + 1):
            if s % 10 != fig or not all(s + q in V for q in range(-L, 2 * L + 1)): continue
            vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
            if (v1 - v0) % L == 0 or (va - v1) == (v0 - vb): continue
            t['n'] += 1
            for m in ('RULE', 'S', 'Sd'): t[m] += all(fill(m, vb, v0, v1, va, j) == V[s + j] for j in range(1, L))
        T[fig] = t
    bn = max(range(10), key=lambda f: T[f]['Sd']); br = max(range(10), key=lambda f: T[f]['RULE'])
    out[str(Y)] = {'nearest figure': bn, 'nearest': T[bn]['Sd'], 'nearest n': T[bn]['n'], 'rule at it': T[bn]['RULE'], 'five off': T[(bn + 5) % 10]['Sd'], 'rule figure': br, 'rule': T[br]['RULE'], 'rule n': T[br]['n'], 'rule elsewhere': max(T[f]['RULE'] for f in range(10) if f != br), 'nearest at rule figure': T[br]['Sd']}
    if Y in [1475] + list(range(1477, 1485)):
        for s in range(lo, hi - L + 1):
            if s % 10 != bn or not all(s + q in V for q in range(-L, 2 * L + 1)): continue
            vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; Dd = v1 - v0
            if Dd % L == 0 or (va - v1) == (v0 - vb): continue
            halves = [j for j in range(1, L) if (j * Dd) % L * 2 == L]
            if halves and all(fill('S', vb, v0, v1, va, j) == V[s + j] for j in range(1, L) if j not in halves):
                dn += all(fill('Sd', vb, v0, v1, va, j) == V[s + j] for j in halves); up += all(fill('S', vb, v0, v1, va, j) == V[s + j] for j in halves)
E = [1475] + list(range(1477, 1485)); R = list(range(1486, 1495)) + list(range(1496, 1507))
print('the Sun, 1475 and 1477 to 1484, to the nearest with an exact half cut off, at each year\'s best figure: %d of %d stretches whole; a year %d to %d; at the figure five days off %d to %d' % (sum(out[str(y)]['nearest'] for y in E), sum(out[str(y)]['nearest n'] for y in E), min(out[str(y)]['nearest'] for y in E), max(out[str(y)]['nearest'] for y in E), min(out[str(y)]['five off'] for y in E), max(out[str(y)]['five off'] for y in E)))
print('   the half, in stretches right on every other day at those figures: cut off in %d, rounded up in %d' % (dn, up))
print('the Sun, 1486 to 1494 and 1496 to 1506, by the rule at each year\'s best figure: %d of %d; a year %d to %d; the most at any other figure %d; the figures %s' % (sum(out[str(y)]['rule'] for y in R), sum(out[str(y)]['rule n'] for y in R), min(out[str(y)]['rule'] for y in R), max(out[str(y)]['rule'] for y in R), max(out[str(y)]['rule elsewhere'] for y in R), sorted(set(out[str(y)]['rule figure'] for y in R))))
for y in (1476, 1485, 1495): print('   %d: %s' % (y, out[str(y)]))
out['halves'] = [dn, up]; json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 44 COUNTS B DONE')
