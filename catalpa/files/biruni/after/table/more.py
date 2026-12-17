#!/usr/bin/env python3
"""more.py TYPED (after my checker's report 87): its figures made again by my own program.
   (1) up to 38 miles: the rows whose quotient must be rounded up; which of them the print leaves cut off; which the short figure leaves cut off
   (2) the chance rate in a fairer made-up world: nine entries lowered among the rows whose quotient must be rounded up, three among the others
       (as the print's low entries lie), the same sixty ways tried on each table
   (3) Habash's column with a one-mile figure cut off after its fourth place: how many rows would stand low"""
import sys, random
from fractions import Fraction as F
from math import comb
rows = [[int(x) for x in l.split()] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
th = lambda e: ((e[0] * 60 + e[1]) * 60 + e[2]) * 60 + e[3]
tab = {r[0]: th(r[5:9]) for r in rows}; q = {m: F(3 * m, 170) * 216000 for m in range(1, 61)}; ex = {m: int(q[m] + F(1, 2)) for m in q}
up = [m for m in q if q[m] - int(q[m]) >= F(1, 2)]          # rows whose quotient must be rounded up
tr = {m: (m * (3811 * 60 + 45) + 30) // 60 for m in q}
low = sorted(m for m in tab if tab[m] == ex[m] - 1)
u38 = [m for m in up if m <= 38]; cutp = [m for m in u38 if tab[m] == int(q[m])]; cuts = [m for m in u38 if tr[m] == int(q[m])]
print('(1) rows up to 38 miles whose quotient must be rounded up: %d (%s)' % (len(u38), ' '.join(map(str, u38))))
print('    left cut off by the print: %s; left cut off by the short figure: %s; the same rows: %s; the print rounds up the other %d but for the slip at 9 miles (%s)' % (' '.join(map(str, cutp)), ' '.join(map(str, cuts)), cutp == cuts, len(u38) - len(cutp), 'so' if all(tab[m] == ex[m] or m == 9 for m in u38 if m not in cutp) else 'NOT so'))
print('    six rows drawn at random of the %d would be those six once in %d' % (len(u38), comb(len(u38), len(cuts))))
print('    of the 12 low entries, in rows whose quotient must be rounded up: %d (%s); in the other rows: %d (%s)' % (len([m for m in low if m in up]), ' '.join(str(m) for m in low if m in up), len([m for m in low if m not in up]), ' '.join(str(m) for m in low if m not in up)))
WAYS = [(c, how) for c in range(30, 60) for how in ('rounded', 'cut off')]
TR = {w: {m: ((m * (3811 * 60 + w[0]) + (30 if w[1] == 'rounded' else 0)) // 60) for m in q} for w in WAYS}; LOWER = {w: set(m for m in q if TR[w][m] == ex[m] - 1) for w in WAYS}
def tail(n_rows, n_low, k): return sum(comb(n_rows, x) * comb(60 - n_rows, n_low - x) for x in range(k, min(n_rows, n_low) + 1)) / comb(60, n_low)
def score(lows): return min(tail(len(LOWER[w]), len(lows), len(set(lows) & LOWER[w])) for w in WAYS)
p0 = score(low); others = [m for m in q if m not in up]; nu = len([m for m in low if m in up]); no = len(low) - nu
for name, draw, seed in (('twelve rows drawn from all sixty (the world of trackfit.py, drawn afresh)', lambda: random.sample(range(1, 61), 12), 1), ('%d drawn among the %d rows whose quotient must be rounded up and %d among the other %d' % (nu, len(up), no, len(others)), lambda: random.sample(up, nu) + random.sample(others, no), 2)):
    random.seed(20261215 + seed); N = 20000; hit = sum(score(draw()) <= p0 for _ in range(N))
    print('(2) made-up tables, %s: %d of %d have a best way of the sixty as unlikely as the real table\'s' % (name, hit, N))
h = {r[0]: th(r[1:5]) for r in rows}; qh = {m: F(m, 56) * 216000 for m in h}; exh = {m: int(qh[m] + F(1, 2)) for m in h}; oneh = int(F(1, 56) * 216000 * 60)          # one mile in fourths, cut off
trh = {m: (m * oneh + 30) // 60 for m in h}
print('(3) Habash: one mile is 0;1,4,17,%d cut off after its fourth place; its products rounded would stand one third below the exact division in %d rows; the print stands low in %d' % (oneh % 60, sum(trh[m] == exh[m] - 1 for m in h), sum(h[m] == exh[m] - 1 for m in h)))
