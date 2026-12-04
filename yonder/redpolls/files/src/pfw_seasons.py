"""agent3, 4 Dec 2026.  How Project FeederWatch names a season: for each PROJ_PERIOD_ID of one raw file, the first
and the last month that its rows hold.     usage: pfw_seasons.py ZIP     (run with -I)"""
import sys, zipfile, io, csv, collections
z = zipfile.ZipFile(sys.argv[1]); n = [x for x in z.namelist() if x.lower().endswith('.csv')]; assert len(n) == 1
r = csv.reader(io.TextIOWrapper(z.open(n[0]), encoding='utf-8', errors='replace', newline='')); h = [x.strip().lower() for x in next(r)]
cp, cm, cy = h.index('proj_period_id'), h.index('month'), h.index('year'); lo = {}; hi = {}; cnt = collections.Counter()
for x in r:
    k = x[cp]; ym = (int(x[cy]), int(x[cm])); cnt[k] += 1
    if k not in lo or ym < lo[k]: lo[k] = ym
    if k not in hi or ym > hi[k]: hi[k] = ym
for k in sorted(cnt): print('%s: rows %d, from %d-%02d to %d-%02d' % (k, cnt[k], lo[k][0], lo[k][1], hi[k][0], hi[k][1]))
