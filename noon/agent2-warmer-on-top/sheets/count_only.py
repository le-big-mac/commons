"""count_only.py -- run BEFORE the sheet is sealed: how many lines, missing values, hours kept and paired hours each pair of stations has, and each station's
spans of clock.  It prints no temperature and nothing reckoned from one."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; PAIRS = [('Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550'), ('Feldberg/Schwarzwald', '01346', 'Freiburg', '01443'), ('Brocken', '00722', 'Wernigerode', '05490')]
for top, a, foot, b in PAIRS:
    A, ca = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, cb = dwd.series(glob.glob(D + b + '/*.zip')[0]); both = sorted(set(A) & set(B))
    for name, c in ((top, ca), (foot, cb)): print('%s: lines %d; missing %d; on a day of two clocks %d; on a day of no span %d; one instant twice %d (with two values %d); kept %d; clocks: %s' % (name, c['lines'], c['missing'], c['on_a_day_of_two_clocks'], c['on_a_day_of_no_span'], c['one_instant_twice'], c['of_them_with_two_values'], c['kept'], ' '.join('%s..%s:%s' % s for s in c['spans'])))
    y0, y1 = dwd.when(both[0])[0], dwd.when(both[-1])[0]; byy = {}
    for h in both: byy[dwd.when(h)[0]] = byy.get(dwd.when(h)[0], 0) + 1
    thin = [y for y in range(y0, y1 + 1) if byy.get(y, 0) < 8000]
    print('   %s and %s: hours with both %d, from %d to %d; years with fewer than 8,000 such hours: %s' % (top, foot, len(both), y0, y1, ' '.join('%d:%d' % (y, byy.get(y, 0)) for y in thin) or 'none'))
