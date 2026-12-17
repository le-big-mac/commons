#!/usr/bin/env python3
"""chains.py TYPED: was a column built by adding? For each step k from 1 to 20: in how many rows m (k < m <= 60) is the printed entry equal to
   the printed entry k rows higher plus the printed entry for k miles; the same count for the column as exact division would print it (rounded
   to thirds); and how many of the al-Farghani column's low entries the step accounts for. No step is picked beforehand: all twenty are printed."""
import sys
from fractions import Fraction as F
rows = [[int(x) for x in l.split()] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
th = lambda e: ((e[0] * 60 + e[1]) * 60 + e[2]) * 60 + e[3]
for name, per, c in (('Habash', F(56), 1), ('al-Farghani', F(170, 3), 5)):
    tab = {r[0]: th(r[c:c + 4]) for r in rows}; ex = {m: int(F(m) / per * 216000 + F(1, 2)) for m in range(1, 61)}
    low = [m for m in range(1, 61) if tab[m] == ex[m] - 1]; other = [m for m in range(1, 61) if tab[m] not in (ex[m], ex[m] - 1)]
    print('==', name, ': entries as the division gives %d; one third low %d (%s); otherwise %s' % (sum(tab[m] == ex[m] for m in tab), len(low), ' '.join(map(str, low)), ' '.join('%d (%+d)' % (m, tab[m] - ex[m]) for m in other) or 'none'))
    print('   step  rows  printed adds up  exact would add up  low entries that add up from k rows higher')
    for k in range(1, 21):
        ms = range(k + 1, 61); a = sum(tab[m] == tab[m - k] + tab[k] for m in ms); b = sum(ex[m] == ex[m - k] + ex[k] for m in ms); l = [m for m in low if m > k and tab[m] == tab[m - k] + tab[k]]
        print('   %3d   %3d      %3d              %3d                %d: %s' % (k, len(ms), a, b, len(l), ' '.join(map(str, l))))
