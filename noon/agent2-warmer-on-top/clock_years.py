"""clock_years.py -- the clock, year by year (a look on no sheet).  For each station and each year with at least 60 whole days from May to August:
the mean course of such a day (24 means less their own mean), and the whole number of hours (-2..2) by which it must be turned to lie best on the
station's own course of 2005 to 2025 (least sum of squares).  Printed as one mark a year: '.' for 0, '+' for +1 (stamped an hour late), '-' for -1
(stamped an hour early), '#' for two; '_' for a year with too few days.  Under it, the service's own spans of clock for the station."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; ST = [('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')]
Y0, Y1 = 1948, 2025; allturned = []
for name, sid in ST:
    S, C = dwd.series(glob.glob(D + sid + '/*.zip')[0]); days = {}
    for h, t in S.items():
        y, m, d, hr = dwd.when(h)
        if 5 <= m <= 8: days.setdefault((y, m, d), {})[hr] = t
    course = {}; nd = {}
    for (y, m, d), v in days.items():
        if len(v) == 24:
            c = course.setdefault(y, [0.0] * 24); nd[y] = nd.get(y, 0) + 1
            for i in range(24): c[i] += v[i]
    def centred(c, k): mean = [x / k for x in c]; mu = sum(mean) / 24; return [x - mu for x in mean]
    ref = [0.0] * 24; kk = 0
    for y in range(2005, 2026):
        if nd.get(y, 0) >= 60:
            for i in range(24): ref[i] += course[y][i]
            kk += nd[y]
    ref = centred(ref, kk); marks = ''; turned = []
    for y in range(Y0, Y1 + 1):
        if nd.get(y, 0) < 60: marks += '_'; continue
        c = centred(course[y], nd[y]); best = min(range(-2, 3), key=lambda sh: sum((c[(i + sh) % 24] - ref[i]) ** 2 for i in range(24)))
        marks += {0: '.', 1: '+', -1: '-'}.get(best, '#')
        if best: turned.append('%d(%+d)' % (y, best)); allturned.append((sid, y, best))
    print('%-23s %s' % (name, marks)); print('%-23s %s' % ('', ''.join(str(y)[2] if y % 10 == 0 else ' ' for y in range(Y0, Y1 + 1))))
    print('   years turned: %s' % (' '.join(turned) or 'none')); print('   the service\'s spans: %s' % '; '.join('%s..%s %s' % s for s in C['spans']))
print('FIG years_turned %d' % len(allturned))
