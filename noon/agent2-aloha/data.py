"""data.py PRODUCT MLO -- the page's numbers, and nothing else of the two files: for each cruise that has carbon values, its year and
day of the year (counted from 0), its pH and its CO2 as the product prints them (pHcalc_insitu, pCO2calc_insitu); and Mauna Loa's
yearly means of CO2 in the air for 1988 to 2025.  Writes data.json.  No line of either file's heading is copied."""
import sys, os, json, datetime
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import load, MON
t, d = load(sys.argv[1])
rows = [l.rstrip('\r\n').split('\t') for l in open(sys.argv[1], encoding='utf-8', errors='replace')]
hi = next(i for i, r in enumerate(rows) if r and r[0] == 'cruise'); hdr = rows[hi]; data = [r for r in rows[hi + 1:] if r and r[0].strip()]
assert len(data) == len(t) == 355
Y, D, PH, CO = [], [], [], []
for r, tt, ph, co in zip(data, t, d['pHcalc_insitu'], d['pCO2calc_insitu']):
    if np.isnan(ph) or np.isnan(co):
        assert np.isnan(ph) and np.isnan(co); continue
    dd, mm, yy = r[hdr.index('date')].strip().split('-'); y = int(yy); y += 1900 if y >= 88 else 2000
    doy = (datetime.date(y, MON[mm], int(dd)) - datetime.date(y, 1, 1)).days
    n = (datetime.date(y + 1, 1, 1) - datetime.date(y, 1, 1)).days
    assert y + doy / n == tt                                   # the page will make its times this way: the same number, bit for bit
    assert float('%.4f' % ph) == ph and float('%.1f' % co) == co   # nothing is rounded away
    Y.append(y); D.append(doy); PH.append(float('%.4f' % ph)); CO.append(float('%.1f' % co))
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
out = {'y': Y, 'd': D, 'ph': PH, 'co2': CO, 'mlo0': 1988, 'mlo': [mlo[y] for y in range(1988, 2026)]}
s = json.dumps(out, separators=(',', ':'))
assert '@' not in s and 'http' not in s
open(os.path.join(HERE, 'data.json'), 'w', encoding='utf-8').write(s + '\n')
print('data.json: %d cruises, %d to %d; %d yearly means of the air, %d to %d; %d bytes' % (len(Y), Y[0], Y[-1], len(out['mlo']), 1988, 2025, len(s)))
