"""daily_check.py -- the hourly files held against the service's DAILY files (another product: the day's mean, highest and lowest temperature),
a look on no sheet.  (1) For the day of each record hour: the day's lowest and highest at both stations, beside the hour's values.  (2) For
every whole day of hours: my mean of the 24 against the service's daily mean; how many days differ by more than 2 degrees.  (3) December to
February, days on which the summit's DAILY MEAN by the service's daily file is above the foot's, beside my count from the hours."""
import glob, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550'), ('F', 'Feldberg', '01346', 'Freiburg', '01443'), ('B', 'Brocken', '00722', 'Wernigerode', '05490')]
RECORDS = {'Z': [(1972, 12, 15, 6), (1997, 1, 14, None)], 'F': [(2013, 12, 3, 7)], 'B': [(1964, 1, 12, 8)]}
def daily(sid):
    z = zipfile.ZipFile(glob.glob(DD + sid + '/*.zip')[0]); name = next(n for n in z.namelist() if n.startswith('produkt_klima_tag_')); lines = z.read(name).decode('latin-1').split('\n')
    head = [x.strip() for x in lines[0].split(';')]; i_m, i_x, i_n = head.index('TMK'), head.index('TXK'), head.index('TNK'); out = {}
    for line in lines[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) <= max(i_m, i_x, i_n): continue
        v = [float(p[i]) for i in (i_m, i_x, i_n)]; out[(int(p[1][:4]), int(p[1][4:6]), int(p[1][6:8]))] = [None if x <= -990 else x for x in v]
    return out
for key, top, a, foot, b in PAIRS:
    A, _ = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, _ = dwd.series(glob.glob(D + b + '/*.zip')[0]); DA = daily(a); DB = daily(b); print('%s: %s over %s' % (key, top, foot))
    byday = {}
    for S, which in ((A, 0), (B, 1)):
        for h, t in S.items():
            y, m, d, hr = dwd.when(h)
            if y <= 2025: byday.setdefault((y, m, d), ({}, {}))[which][hr] = t
    for (y, m, d, hr) in RECORDS[key]:
        ha, hb = byday[(y, m, d)]; lead = {x: ha[x] - hb[x] for x in ha if x in hb}; hh = hr if hr is not None else max(lead, key=lambda x: lead[x])
        print('   %04d-%02d-%02d at %d o\'clock: summit %.1f, foot %.1f, lead %.1f.  The daily file: summit mean %s, highest %s, lowest %s; foot mean %s, highest %s, lowest %s' % ((y, m, d, hh, ha[hh], hb[hh], lead[hh]) + tuple(DA[(y, m, d)]) + tuple(DB[(y, m, d)])))
        ok = (DA[(y, m, d)][1] is None or ha[hh] <= DA[(y, m, d)][1] + 0.05) and (DB[(y, m, d)][2] is None or hb[hh] >= DB[(y, m, d)][2] - 0.05)
        print('      the hour lies inside the day\'s lowest and highest at both stations: %s' % ('yes' if ok else 'NO')); print('FIG %s_record_%04d%02d%02d_inside %s' % (key, y, m, d, 'yes' if ok else 'no'))
    for S, DS, name in ((0, DA, top), (1, DB, foot)):
        n = far = 0; s = 0.0
        for day, v in byday.items():
            if len(v[S]) == 24 and day in DS and DS[day][0] is not None: mine = sum(v[S].values()) / 24; n += 1; far += abs(mine - DS[day][0]) > 2; s += mine - DS[day][0]
        print('   %s: whole days with a daily mean in the daily file %d; my mean of the 24 hours less the file\'s, on average %+.2f; days more than 2 degrees apart %d' % (name, n, s / n, far))
        print('FIG %s_%d_days_compared %d' % (key, S, n)); print('FIG %s_%d_days_far %d' % (key, S, far)); print('FIG %s_%d_mean_diff %+.2f' % (key, S, s / n))
    n = k = n2 = k2 = both = 0
    for day, v in byday.items():
        if day[1] in (12, 1, 2) and len(v[0]) == 24 and len(v[1]) == 24:
            mine = sum(v[0].values()) > sum(v[1].values()); n2 += 1; k2 += mine
            if day in DA and day in DB and DA[day][0] is not None and DB[day][0] is not None: n += 1; x = DA[day][0] > DB[day][0]; k += x; both += x and mine
    print('   December to February: by the daily file the summit\'s daily mean is above the foot\'s on %d of %d days (%.1f of 100); by my hours on %d of %d (%.1f); on %d days by both' % (k, n, 100.0 * k / n, k2, n2, 100.0 * k2 / n2, both))
    print('FIG %s_daily_k %d' % (key, k)); print('FIG %s_daily_n %d' % (key, n)); print('FIG %s_daily_share %.1f' % (key, 100.0 * k / n)); print('FIG %s_daily_both %d' % (key, both))
