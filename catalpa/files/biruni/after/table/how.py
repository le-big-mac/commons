#!/usr/bin/env python3
"""how.py TYPED: how might each column have been made? For each way of carrying the figure of ONE mile (so many sixtieth-places, cut off or
   rounded) and each way of finishing an entry (the product cut off at thirds, or rounded), how many of the 60 entries come out as printed."""
import sys
from fractions import Fraction as F
rows = [[int(x) for x in l.split()] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
def thirds(e): return ((e[0] * 60 + e[1]) * 60 + e[2]) * 60 + e[3]          # an entry in thirds
def show(n): return '%d;%d,%d,%d' % (n // 216000, n // 3600 % 60, n // 60 % 60, n % 60)
for name, per, c in (('Habash (56 miles to the degree)', F(56), 1), ('al-Farghani (56 and two thirds)', F(170, 3), 5)):
    tab = {r[0]: thirds(r[c:c + 4]) for r in rows}; one = F(1) / per * 216000          # one mile in thirds, exact
    print('==', name, '; one mile is %s thirds, i.e. 0;%d,%d,%d and then %s' % (float(one), int(one) // 3600, int(one) // 60 % 60, int(one) % 60, ','.join(str(int(one * 60 ** k) % 60) for k in (1, 2, 3, 4))))
    res = []
    for places in (0, 1, 2, 3):          # sixtieth-places kept beyond thirds
        for how_p in ('cut off', 'rounded'):
            sc = 60 ** places; p = int(one * sc) if how_p == 'cut off' else int(one * sc + F(1, 2)); 
            for how_e in ('cut off', 'rounded', 'rounded, a half down'):
                miss = []
                for m in range(1, 61):
                    v = F(m * p, sc); e = int(v) if how_e == 'cut off' else (int(v + F(1, 2)) if how_e == 'rounded' else -int(-v + F(1, 2)))
                    if e != tab[m]: miss.append((m, e - tab[m]))
                res.append((len(miss), places, how_p, how_e, p, miss))
    res.sort(key=lambda r: (r[0], r[1]))
    for n, places, how_p, how_e, p, miss in res[:6]:
        print('  one mile carried %d place%s beyond thirds, %s (%s); each entry %s: %d of 60 as printed; the others: %s' % (places, '' if places == 1 else 's', how_p, show(p // 60 ** places) + (',' + ','.join(str(p // 60 ** (places - k - 1) % 60) for k in range(places)) if places else ''), how_e, 60 - n, ', '.join('%d miles (%+d)' % mm for mm in miss) or 'none'))
    # by adding: each entry the one before plus one mile's figure carried so far, printed to thirds
