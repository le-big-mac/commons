#!/usr/bin/env python
"""Extra looks at possible faults.
 (a) does the count of years (28, 29, 30) go with the lag?  which years lack?
 (b) station moves inside 1991-2020, from the Metadaten_Geographie member
 (c) the day's mean against the middle of highest and lowest, decade by
     decade: does the way the mean is formed (changed on 1 April 2001)
     show in the timing?
Usage: python -I extra.py OUT_DIR KL_DIR"""
import sys
import os
import math
import zipfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hotday  # noqa: E402

out, kl = sys.argv[1], sys.argv[2]
W = 2 * math.pi / 365

tab = {}
with open(os.path.join(out, 'table.tsv')) as f:
    head = f.readline().rstrip('\n').split('\t')
    for l in f:
        p = l.rstrip('\n').split('\t')
        tab[p[0]] = dict(zip(head, p))
ids = sorted(tab)

# (a)
print('(a) YEARS THAT COUNT AND THE LAG')
for n in (30, 29, 28):
    s = np.array([float(tab[i]['summer']) for i in ids
                  if int(tab[i]['years']) == n])
    w = np.array([float(tab[i]['winter']) for i in ids
                  if int(tab[i]['years']) == n])
    o = np.array([float(tab[i]['onewave']) for i in ids
                  if int(tab[i]['years']) == n])
    print('   %d years: %3d stations; median summer %.2f, winter %.2f, '
          'one-wave %.2f' % (n, len(s), np.median(s), np.median(w),
                             np.median(o)))

DECADES = [('1971-1980', 1971, 1980), ('1981-1990', 1981, 1990),
           ('1991-2000', 1991, 2000), ('2002-2010', 2002, 2010),
           ('2011-2020', 2011, 2020)]


def onewave(curve):
    F = np.fft.rfft(curve) / 365
    a1, b1 = 2 * F[1].real, -2 * F[1].imag
    return ((math.atan2(b1, a1) / W - 171 + 182.5) % 365 - 182.5,
            math.hypot(a1, b1))


lack_year = {y: 0 for y in range(1991, 2021)}
moves = []
dec = {d[0]: [] for d in DECADES}
geo_header = None
for name in sorted(os.listdir(kl)):
    sid = name.split('_')[2]
    if sid not in tab:
        continue
    path = os.path.join(kl, name)
    data, _ = hotday.read_station(path)
    for y in range(1991, 2021):
        if y not in data or np.isnan(data[y][0]).sum() > 10:
            lack_year[y] += 1
    # (b) geography
    with zipfile.ZipFile(path) as z:
        g = [n for n in z.namelist()
             if os.path.basename(n).startswith('Metadaten_Geographie')]
        txt = z.open(g[0]).read().decode('latin-1') if g else ''
    rows = [[x.strip() for x in l.split(';')] for l in txt.split('\n')
            if l.strip()]
    if rows:
        if geo_header is None:
            geo_header = rows[0]
        inside = []
        for r in rows[1:]:
            if len(r) < 6 or not r[4].isdigit():
                continue
            von = int(r[4])
            bis = int(r[5]) if r[5].isdigit() else 99999999
            if bis >= 19910101 and von <= 20201231:
                inside.append((von, bis, float(r[1]), float(r[2]),
                               float(r[3])))
        if len(inside) > 1:
            h = [x[2] for x in inside]
            la = [x[3] for x in inside]
            lo = [x[4] for x in inside]
            dist = max(math.hypot((a - la[0]) * 111.2,
                                  (b - lo[0]) * 111.2
                                  * math.cos(math.radians(la[0])))
                       for a, b in zip(la, lo))
            moves.append((sid, len(inside), max(h) - min(h), dist))
    # (c) decades: years in which all three temperatures count
    for dname, y0, y1 in DECADES:
        good = [y for y in range(y0, y1 + 1) if y in data
                and all(np.isnan(data[y][k]).sum() <= 10 for k in range(3))]
        if len(good) < y1 - y0:          # at most one year lacking
            continue
        st = np.array([data[y] for y in good])       # years x 3 x 365
        have = ~np.isnan(st)
        cv = np.where(have, st, 0).sum(axis=0) / have.sum(axis=0)
        if not np.isfinite(cv).all():
            continue
        lm, am = onewave(cv[0])
        lx, ax = onewave(cv[1])
        ln, an = onewave(cv[2])
        lmid, amid = onewave((cv[1] + cv[2]) / 2)
        dec[dname].append((sid, lm, lx, ln, lmid, am, amid,
                           cv[0].mean() - ((cv[1] + cv[2]) / 2).mean()))

print('   stations of the table whose year does not count, year by year:')
print('   ' + ' '.join('%d:%d' % (y, lack_year[y]) for y in range(1991, 2021)))

print('\n(b) STATION MOVES inside 1991-2020 (Metadaten_Geographie; header %s)'
      % geo_header)
print('   stations of the table with more than one place or height in '
      '1991-2020: %d of %d' % (len(moves), len(ids)))
hch = np.array([m[2] for m in moves])
dst = np.array([m[3] for m in moves])
print('   height changed by 10 m or more: %d; by 50 m or more: %d; moved by '
      '1 km or more: %d; by 5 km or more: %d'
      % ((hch >= 10).sum(), (hch >= 50).sum(), (dst >= 1).sum(),
         (dst >= 5).sum()))
for m in sorted(moves, key=lambda m: -m[3])[:8]:
    print('     %s: %d entries, height range %.0f m, farthest %.1f km; '
          'summer %s winter %s' % (m[0], m[1], m[2], m[3],
                                   tab[m[0]]['summer'], tab[m[0]]['winter']))

print('\n(c) THE MEAN AGAINST THE MIDDLE OF HIGHEST AND LOWEST, by decade '
      '(one-wave lag; stations of the table with all three temperatures in at '
      'least all but one year of the decade)')
common = None
for dname, _, _ in DECADES:
    s = set(r[0] for r in dec[dname])
    common = s if common is None else common & s
print('   stations present in all five decades: %d' % len(common))
for label, pick in (('every station the decade has', None),
                    ('the same stations in all decades', common)):
    print('   ' + label)
    for dname, _, _ in DECADES:
        r = [x for x in dec[dname] if pick is None or x[0] in pick]
        a = np.array([x[1:] for x in r])
        print('     %s n=%3d  one-wave lag: mean %6.2f  highest %6.2f  lowest '
              '%6.2f  middle %6.2f | mean less middle: median %5.2f '
              '(quartiles %5.2f %5.2f) | half-range mean less middle %6.3f | '
              'level mean less middle %6.3f'
              % (dname, len(r), np.median(a[:, 0]), np.median(a[:, 1]),
                 np.median(a[:, 2]), np.median(a[:, 3]),
                 np.median(a[:, 0] - a[:, 3]),
                 np.percentile(a[:, 0] - a[:, 3], 25),
                 np.percentile(a[:, 0] - a[:, 3], 75),
                 np.median(a[:, 4] - a[:, 5]), np.median(a[:, 6])))
