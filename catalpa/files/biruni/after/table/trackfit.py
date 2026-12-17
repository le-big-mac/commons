#!/usr/bin/env python3
"""trackfit.py TYPED: is the al-Farghani column, in part, the product of a one-mile figure that was cut short?
   One mile is 0;1,3,31,45,52,56... degrees. A reckoner who keeps it to fourths has 0;1,3,31,45 (cut off) or 0;1,3,31,46 (rounded) and
   multiplies by the miles, writing each product to the nearest third (or cutting it off). Sixty such ways are tried (the fourth place from 30
   to 59; each product rounded or cut off). Each way lowers some rows by one third against the exact division. A way is judged by how
   unlikely it is that so many of the 12 low entries of the print should fall on the rows it lowers, if the low entries lay at random
   (the hypergeometric tail), so that a way which lowers nearly every row gets no credit for "explaining" them.
   THE CHANCE RATE OF THE WHOLE SEARCH: tables are made up in which 12 entries are lowered at rows drawn at random, the same sixty ways are
   tried on each, and the share of made-up tables whose best way does as well as the real table's best way is printed.
   (My first scoring counted only the low entries a way gave; made-up tables did as well 16 times in 100, and it was thrown out.)"""
import sys, random
from fractions import Fraction as F
rows = [[int(x) for x in l.split()] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
th = lambda e: ((e[0] * 60 + e[1]) * 60 + e[2]) * 60 + e[3]
tab = {r[0]: th(r[5:9]) for r in rows}; ex = {m: int(F(3 * m, 170) * 216000 + F(1, 2)) for m in range(1, 61)}
low = sorted(m for m in tab if tab[m] == ex[m] - 1); slip = sorted(m for m in tab if tab[m] not in (ex[m], ex[m] - 1))
WAYS = [(c, how) for c in range(30, 60) for how in ('rounded', 'cut off')]
def track(c, how): return {m: ((m * (3811 * 60 + c) + (30 if how == 'rounded' else 0)) // 60) for m in range(1, 61)}
TR = {w: track(*w) for w in WAYS}
from math import comb
LOWER = {w: [m for m in range(1, 61) if TR[w][m] == ex[m] - 1] for w in WAYS}
def tail(n_rows, n_low, k):          # the chance that k or more of n_low low entries fall on n_rows given rows of 60
    return sum(comb(n_rows, x) * comb(60 - n_rows, n_low - x) for x in range(k, min(n_rows, n_low) + 1)) / comb(60, n_low)
def score(lows):
    best = None
    for w in WAYS:
        k = len(set(lows) & set(LOWER[w])); p = tail(len(LOWER[w]), len(lows), k)
        if best is None or p < best[0]: best = (p, w, k)
    return best
p0, w, k0 = score(low); tr = TR[w]
print('entries one third below the exact division: %d (%s); otherwise off: %s' % (len(low), ' '.join(map(str, low)), ' '.join(map(str, slip))))
print('the best way of sixty: one mile taken as 0;1,3,31,%d, each product %s. It stands one third below the exact division in %d rows (%s)' % (w[0], w[1], len(LOWER[w]), ' '.join(map(str, LOWER[w]))))
print('   of the %d low entries of the print %d fall on those rows; by chance alone that many or more would do so with a chance of %.2g' % (len(low), k0, p0))
dif = [m for m in range(1, 61) if tr[m] != ex[m]]; a = [m for m in dif if tab[m] == tr[m]]; b = [m for m in dif if tab[m] == ex[m]]; c = [m for m in dif if tab[m] not in (tr[m], ex[m])]
print('   in those rows the print has the product in %d (%s) and the exact division in %d (%s); neither in %d (%s)' % (len(a), ' '.join(map(str, a)), len(b), ' '.join(map(str, b)), len(c), ' '.join(map(str, c)) or 'none'))
print('   up to 38 miles: product %d, exact %d; from 39 miles: product %d, exact %d' % (sum(m <= 38 for m in a), sum(m <= 38 for m in b), sum(m > 38 for m in a), sum(m > 38 for m in b)))
left = [m for m in low if tab[m] != tr[m]]; print('low entries the product does not give: %s (there the product agrees with the exact division, and the print stands one third below both)' % ' '.join(map(str, left)))
print('all 60 rows: the print equals the product in %d, the exact division in %d, one or the other in %d' % (sum(tab[m] == tr[m] for m in tab), sum(tab[m] == ex[m] for m in tab), sum(tab[m] in (tr[m], ex[m]) for m in tab)))
random.seed(20261215); N = 20000; hit = 0
for _ in range(N):
    lows = random.sample(range(1, 61), len(low)); hit += score(lows)[0] <= p0
print('made-up tables (12 entries lowered at random rows; the same %d ways tried on each): %d of %d have a best way as unlikely as the real table\'s' % (len(WAYS), hit, N))
