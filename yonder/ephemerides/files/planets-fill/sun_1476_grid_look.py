"""agent3, 7 Dec 2026.  A LOOK, on no sheet, home only: on what days was the Sun's column of 1476 reckoned, if on
any?  Its sheet (expectations-sun-1476.md) came 0 of 3, but the figures of that count have 1476 reading like the
Sun's years from 1486 on and unlike its neighbours.  For stretch lengths of 5 to 15 days and every place at which
such a stretch can begin (the Julian day number modulo the length), and beside them the stretches by the days of
the month (from the 1st, 11th and 21st): how many stretches of the year are given whole (every day between) by the
straight line rounded to the nearest with an exact half cut off (N), by the line cut by the pace as in the later
years (R), and how many are evenly filled at any one height (E).  The same for 1475, 1477 and 1486, to compare.
usage: sun_1476_grid_look.py OUT.json"""
import sys, csv, json, math
from fractions import Fraction as Fr
V = {}; prev = None; DATE = {}
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def test(s, L):
    if not all(s + q in V for q in range(-L, 2 * L + 1)): return None
    vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]; D = v1 - v0
    if D % L == 0: return None
    up = (va - v1) > (v0 - vb); n = r = True; lo, hi = Fr(0), Fr(1)
    for j in range(1, L):
        x = v0 + Fr(j * D, L); c = V[s + j]
        n = n and c == math.ceil(x - Fr(1, 2)); r = r and (va - v1) != (v0 - vb) and c == (math.floor(x) if up else math.ceil(x))
        lo = max(lo, (c - v0) - Fr(j * D, L)); hi = min(hi, (c - v0) + 1 - Fr(j * D, L))
    return n, r, lo < hi
out = {}
for Y in (1476, 1475, 1477, 1486):
    lo_y, hi_y = jdn(Y, 1, 1), jdn(Y, 12, 31); best = []
    for L in range(5, 16):
        for off in range(L):
            T = [test(s, L) for s in range(lo_y, hi_y - L + 1) if s % L == off]; T = [t for t in T if t]
            if T: best.append((sum(t[0] for t in T), sum(t[1] for t in T), sum(t[2] for t in T), len(T), L, off))
    # by the days of the month: from the 1st to the 11th and from the 11th to the 21st (ten days each)
    T = [test(jdn(Y, m, d), 10) for m in range(1, 13) for d in (1, 11)]; T = [t for t in T if t]; md = (sum(t[0] for t in T), sum(t[1] for t in T), sum(t[2] for t in T), len(T))
    out[str(Y)] = {'by N': sorted(best, key=lambda b: -b[0])[:3], 'by R': sorted(best, key=lambda b: -b[1])[:3], 'by E': sorted(best, key=lambda b: -b[2])[:3], 'days of the month': md}
    f = lambda b: 'length %d, place %d: N %d, R %d, E %d of %d' % (b[4], b[5], b[0], b[1], b[2], b[3])
    print('%d  the most by N: %s' % (Y, '; '.join(f(b) for b in out[str(Y)]['by N']))); print('      the most by R: %s' % '; '.join(f(b) for b in out[str(Y)]['by R'])); print('      the most by E: %s' % '; '.join(f(b) for b in out[str(Y)]['by E']))
    print('      from the 1st and the 11th of each month: N %d, R %d, E %d of %d' % md)
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN 1476 GRID LOOK DONE')
