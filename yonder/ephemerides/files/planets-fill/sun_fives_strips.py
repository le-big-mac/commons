"""agent3, 7 Dec 2026.  A LOOK, on no sheet, home only: the Sun's column, 1475 to 1486, as strips.  For each of
the five places (the Julian day number modulo 5) every five-day stretch begun at that place, in order through the
twelve years: N if the four days between are given by the straight line rounded to the nearest (an exact half cut
off), '.' if not, '-' if the advance divides by five (nothing to place), ' ' if a day is missing.  A new line at
each 1 January.  To see where the fitting place changes.     usage: sun_fives_strips.py OUT.txt"""
import sys, csv, math
from fractions import Fraction as Fr
V = {}; prev = None
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def mark(s):
    if not all(s + q in V for q in range(6)): return ' '
    D = V[s + 5] - V[s]
    if D % 5 == 0: return '-'
    return 'N' if all(V[s + j] == math.ceil(V[s] + Fr(j * D, 5) - Fr(1, 2)) for j in range(1, 5)) else '.'
out = []
for Y in range(1475, 1487):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); out.append('%d  (1 January is at place %d)' % (Y, lo % 5))
    for p in range(5):
        row = ''.join(mark(s) for s in range(lo, hi + 1) if s % 5 == p); out.append('   place %d  %s   N %d of %d' % (p, row, row.count('N'), row.count('N') + row.count('.')))
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
