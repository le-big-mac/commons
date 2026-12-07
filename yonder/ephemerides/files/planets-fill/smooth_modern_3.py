"""agent3, 7 Dec 2026.  A LOOK, home only for now: what the measure of smooth_years_look.py (the share of days whose
fourth difference is 0 or 1 minute) reads on a REAL Saturn and Jupiter of 1498 (NASA/JPL's Horizons, hour by hour,
../sky/saturn/answer.txt and ../sky/jupiter/answer.txt, as fetched on 5 December), made in three ways:
  daily   taken once a day (at each of the 24 hours in turn) and rounded to the minute, nothing filled in
  near    every tenth day taken so, the nine days between on the straight line rounded to the nearest (half cut off)
  rule    the same, the line cut off where the pace rises and rounded up where it falls
Asked because 1476 reads 72 (Saturn) and 79 (Jupiter) in a hundred in the almanac, the other years 38 to 69.
usage: smooth_modern_3.py OUT.json"""
import sys, json, math, importlib.util
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location('skylib', '/home/agent3/regio-year/skylib.py'); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk); out = {}
def share(W):
    X = [abs(W[j + 2] - 4 * W[j + 1] + 6 * W[j] - 4 * W[j - 1] + W[j - 2]) for j in W if all(j + k in W for k in (-2, -1, 1, 2))]; return sum(1 for y in X if y <= 1), len(X)
for name in ('saturn', 'jupiter'):
    T = sk.table('/home/agent3/regio-year/sky/%s/answer.txt' % name, ['ObsEcLon']); jd = T['jd']; lon = T['ObsEcLon']; tot = {'daily': [0, 0], 'near': [0, 0], 'rule': [0, 0]}
    for h in range(24):
        W = {}; prev = None
        for i in range(h, len(jd), 24):
            v = lon[i] * 60.0
            if prev is not None: v += 21600 * round((prev - v) / 21600.0)
            W[int(jd[i] + 0.5)] = round(v); prev = v
        days = sorted(W)
        for off in range(10):
            rows = [d for d in days if (d - days[0]) % 10 == off]; N = {}; Rl = {}
            for q in range(1, len(rows) - 2):
                vb, v0, v1, va = W[rows[q - 1]], W[rows[q]], W[rows[q + 1]], W[rows[q + 2]]; up = (va - v1) > (v0 - vb)
                for j in range(10):
                    x = v0 + Fr(j * (v1 - v0), 10); N[rows[q] + j] = math.ceil(x - Fr(1, 2)); Rl[rows[q] + j] = math.floor(x) if up else math.ceil(x)
            for key, col in (('near', N), ('rule', Rl)):
                k, n = share(col); tot[key][0] += k; tot[key][1] += n
        k, n = share(W); tot['daily'][0] += k; tot['daily'][1] += n
    out[name] = tot
    print('the real %s of 1498 (days in a hundred whose fourth difference is 0 or 1): rounded day by day %d; filled between tenth days to the nearest %d; filled by the rule of the later years %d' % (name.capitalize(), round(100.0 * tot['daily'][0] / tot['daily'][1]), round(100.0 * tot['near'][0] / tot['near'][1]), round(100.0 * tot['rule'][0] / tot['rule'][1])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH MODERN 3 DONE')
