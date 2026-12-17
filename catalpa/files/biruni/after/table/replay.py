#!/usr/bin/env python3
"""replay.py TYPED: al-Biruni's table of miles into degrees divided again. Habash: 56 miles to the degree; al-Farghani: 56 and two thirds.
   For each entry: the quotient in sixtieths to thirds, cut off and rounded; the entry is 'as the division gives' if it equals the rounded
   figure, 'cut off' if it equals the figure cut off, else it is listed with how far it stands from the true quotient, in thirds."""
import sys
from fractions import Fraction as F
def sx(v):
    d = int(v); v = (v - d) * 60; m = int(v); v = (v - m) * 60; s = int(v); v = (v - s) * 60
    return (d, m, s, int(v)), v - int(v)
def val(e): return F(e[0]) + F(e[1], 60) + F(e[2], 3600) + F(e[3], 216000)
rows = [[int(x) for x in l.split()] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
assert len(rows) == 60 and [r[0] for r in rows] == list(range(1, 61)) and all(len(r) == 9 for r in rows)
tot = {'rounded': 0, 'cut off': 0, 'other': 0}; odd = []
for name, per, c in (('Habash', F(56), 1), ('al-Farghani', F(170, 3), 5)):
    for r in rows:
        e = tuple(r[c:c + 4]); q = F(r[0]) / per; cut, rest = sx(q); rnd = sx(q + F(1, 432000))[0]          # half a third added, then cut off
        if e == rnd: tot['rounded'] += 1; kind = 'rounded' if rnd != cut else 'either'
        elif e == cut: tot['cut off'] += 1; kind = 'cut off'
        else:
            tot['other'] += 1; kind = 'other'; odd.append((name, r[0], e, rnd, float((val(e) - q) * 216000)))
        if kind == 'cut off': odd.append((name, r[0], e, rnd, float((val(e) - q) * 216000)))
print('entries: %d; as the division gives when rounded to the nearest third: %d; equal to the figure cut off and not to the rounded one: %d; neither: %d' % (2 * len(rows), tot['rounded'], tot['cut off'], tot['other']))
for name, m, e, rnd, d in odd:
    print('  %-11s %2d miles: the table %d %d %d %d; the division %d %d %d %d; the table stands %+.1f thirds from the quotient' % ((name, m) + e + rnd + (d,)))
