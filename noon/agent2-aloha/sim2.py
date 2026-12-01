"""sim2.py PRODUCT -- a ruler for the rules of the second sheet, not a forecast of the sea: made-up records at the real dates of the
cruises from 2013 on (the dates alone are read), under two rival rules, put through the sheet's own program.
   OLD LINE: the sea goes on along the first part's line (380.8 at 2019.0, rising 1.80 a year).
   THE AIR:  the sea keeps its distance of 12 below the air, whose yearly means are known (385.6 at 2019.0, rising 2.45 a year).
Seasons and leftovers as the first part has them (swing 28.4 at a level of 347 and growing with the level under THE AIR; spread 7.7;
likeness 0.32).  How often does each statement that could tell the two apart come true under each?"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import decimal_year
import sheet2
rows = [l.rstrip('\r\n').split('\t') for l in open(sys.argv[1], encoding='utf-8', errors='replace')]
hi = next(i for i, r in enumerate(rows) if r and r[0] == 'cruise')
t = np.array([decimal_year(r[2]) for r in rows[hi + 1:] if r and r[0].strip()]); t = t[t >= 2013.0]
print('%d cruises from %.2f to %.2f (dates only)' % (len(t), t.min(), t.max()))
rng = np.random.default_rng(20261201)
def made(rule, sd=7.7, r1=0.32):
    lvl = (380.8 + 1.80 * (t - 2019)) if rule == 'old' else (385.6 + 2.45 * (t - 2019))
    seas = 14.2 * (lvl / 347 if rule == 'air' else 1.0) * np.cos(2 * np.pi * (t - 0.71))
    e = np.zeros(len(t)); z = rng.standard_normal(len(t)) * sd * np.sqrt(1 - r1 * r1); e[0] = rng.standard_normal() * sd
    for i in range(1, len(t)): e[i] = r1 * e[i - 1] + z[i]
    p = lvl + seas + e
    return {'pCO2calc_insitu': p, 'pHcalc_insitu': 8.0623 - 0.0016894 / 1.8049 * 347 * np.log(p / 380.8) * (1 / 1.0)}
F = dict(sheet2.S); N = 400
for name in ('1', '2', '3', '4', '9', '14', '16'):
    c = {}
    for rule in ('old', 'air'):
        c[rule] = sum(F[name](t, made(rule))[1] for _ in range(N))
    print('  statement %2s: true in %3d of %d under OLD LINE, in %3d under THE AIR' % (name, c['old'], N, c['air']), flush=True)
