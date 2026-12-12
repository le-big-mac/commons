# after.py STATIONS.tsv CURVES.npz : looks after the score, none of them sealed (the sheet named four of them in outline;
# the rest came to mind when the first looks showed that the DATE of the warmest day hangs on how the curve is smoothed).
# Every part says what it counts.  Days are counted after 21 June (summer) or 21 December (winter).
import math, os, random, statistics, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
rows = score.read(sys.argv[1]); Z = np.load(sys.argv[2]); ids = [str(x) for x in Z['ids']]; C = dict(zip(ids, Z['TMK91'])); C61 = dict(zip(ids, Z['TMK61']))
R = dict((r['id'], r) for r in rows); med = statistics.median
S = lambda i: score.num(R[i], 'TMK_1991_summer_lag')
isl = [i for i in ids if i in score.ISLANDS]; summ = [i for i in ids if i in score.SUMMITS]
low = [i for i in ids if i not in score.ISLANDS and float(R[i]['height_m']) < 300 and float(R[i]['lat']) < 53.0]
T = np.arange(365); W = clim.W; G = clim.G
def waves(n):
    X = np.column_stack([np.ones(365)] + [f(k * W * T) for k in range(1, n + 1) for f in (np.cos, np.sin)]); XG = np.column_stack([np.ones(len(G))] + [f(k * W * G) for k in range(1, n + 1) for f in (np.cos, np.sin)])
    return np.linalg.pinv(X), XG
FIT = dict((n, waves(n)) for n in (1, 2, 3, 4))
def running(c, k):
    h = k // 2; return np.convolve(np.concatenate([c[-h:], c, c[:h]]), np.ones(k) / k, mode='valid')
def date(day):
    d = int(round(day)) % 365; m, dd = clim.DAYS[d]; return '%d %s' % (dd, ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')[m - 1])
def warm(c, how):
    if how[0] == 'w': P, XG = FIT[int(how[1:])]; return clim.lag(float(G[int(np.argmax(XG @ (P @ c)))]), clim.JUN21)
    return clim.lag(float(np.argmax(running(c, int(how[1:])))), clim.JUN21)
HOWS = (('w2', 'two waves (the sealed measure)'), ('w3', 'three waves'), ('w4', 'four waves'), ('r31', 'running mean of 31 days'), ('r15', 'running mean of 15 days'), ('r5', 'running mean of 5 days'))
M = dict((h, dict((i, warm(C[i], h)) for i in ids)) for h, _ in HOWS)
assert max(abs(M['w2'][i] - S(i)) for i in ids) < 0.011, 'the curves file does not give the sealed measure back'

print('PART 1. The warmest day, found six ways (median over stations, days after 21 June, and the date that is):')
for h, name in HOWS:
    print('  %-32s all %5.1f (%s); inland low %5.1f; islands %5.1f; summits %5.1f' % (name, med(M[h].values()), date(clim.JUN21 + med(M[h].values())), med([M[h][i] for i in low]), med([M[h][i] for i in isl]), med([M[h][i] for i in summ])))

print('PART 2. How flat the top is. For each station, the days on which its year\'s curve (running mean of 31 days) lies within half a degree of its highest:')
flat = {}
for i in ids:
    r = running(C[i], 31); top = r.max(); on = np.where(r >= top - 0.5)[0]; flat[i] = (len(on), clim.lag(float(on.min()), clim.JUN21), clim.lag(float(on.max()), clim.JUN21))
print('  median over all stations: %d days, from %s to %s; inland low %d days; islands %d; summits %d' % (med([flat[i][0] for i in ids]), date(clim.JUN21 + med([flat[i][1] for i in ids])), date(clim.JUN21 + med([flat[i][2] for i in ids])), med([flat[i][0] for i in low]), med([flat[i][0] for i in isl]), med([flat[i][0] for i in summ])))
allc = np.mean(np.array([C[i] for i in ids]), axis=0); r31 = running(allc, 31)
print('  the mean curve of all %d stations: highest single calendar day %s (%.2f degrees); days of the 31-day running mean: 21 June %.2f, 1 July %.2f, 11 July %.2f, 21 July %.2f, 31 July %.2f, 10 August %.2f, 20 August %.2f, 30 August %.2f' % (
    len(ids), date(int(np.argmax(allc))), allc.max(), *[r31[clim.IDX[md]] for md in ((6, 21), (7, 1), (7, 11), (7, 21), (7, 31), (8, 10), (8, 20), (8, 30))]))
top5 = sorted(range(365), key=lambda d: -allc[d])[:8]; print('  its eight warmest single calendar days: ' + ', '.join('%s %.2f' % (date(d), allc[d]) for d in top5))

print('PART 3. The groups against the inland low stations, by each way, with a null case (groups of the same size drawn 5,000 times from the inland low stations, seed 1):')
rng = random.Random(1)
for h, name in HOWS:
    lowv = [M[h][i] for i in low]; mL = med(lowv)
    for title, grp in (('islands', isl), ('summits', summ)):
        d = med([M[h][i] for i in grp]) - mL; draws = [med(rng.sample(lowv, len(grp))) - mL for _ in range(5000)]; more = sum(1 for x in draws if x >= d)
        print('  %-32s %s: %+.2f days against the inland low median; draws as large or larger: %d of 5,000' % (name, title, d, more))

print('PART 4. Winter: the coldest day after 21 December (the sealed measure, two waves), and the summer lag beside it:')
Wn = lambda i: score.num(R[i], 'TMK_1991_winter_lag')
for title, grp in (('all stations', ids), ('inland low', low), ('islands', isl), ('summits', summ)):
    print('  %-12s %3d stations: winter lag %5.2f (%s), summer lag %5.2f (%s); winter spread (years drawn again), median %.2f days' % (title, len(grp), med([Wn(i) for i in grp]), date(clim.DEC21 + med([Wn(i) for i in grp])), med([S(i) for i in grp]), date(clim.JUN21 + med([S(i) for i in grp])), med([score.num(R[i], 'TMK_1991_winter_spread') for i in grp])))
for i in isl + summ: print('     %-22s %5d m: summer %5.2f, winter %5.2f, half-range %.2f degrees' % (R[i]['name'], float(R[i]['height_m']), S(i), Wn(i), score.num(R[i], 'TMK_1991_amp')))
later = sum(1 for i in ids if S(i) > Wn(i)); print('  stations whose summer lag is larger than their winter lag: %d of %d' % (later, len(ids)))

print('PART 4b. The coldest day, found six ways (median over stations, days after 21 December), and the groups against the inland low stations with the same null case:')
def cold(c, how):
    if how[0] == 'w': P, XG = FIT[int(how[1:])]; return clim.lag(float(G[int(np.argmin(XG @ (P @ c)))]), clim.DEC21)
    return clim.lag(float(np.argmin(running(c, int(how[1:])))), clim.DEC21)
K = dict((h, dict((i, cold(C[i], h)) for i in ids)) for h, _ in HOWS)
for h, name in HOWS:
    lowv = [K[h][i] for i in low]; mL = med(lowv); txt = []
    for title, grp in (('islands', isl), ('summits', summ)):
        d = med([K[h][i] for i in grp]) - mL; draws = [med(rng.sample(lowv, len(grp))) - mL for _ in range(5000)]; txt.append('%s %+.2f (draws as large or larger: %d of 5,000)' % (title, d, sum(1 for x in draws if x >= d)))
    print('  %-32s all %5.1f (%s); inland low %5.1f; %s' % (name, med(K[h].values()), date(clim.DEC21 + med(K[h].values())), mL, '; '.join(txt)))
allr31 = running(allc, 31); print('  the mean curve of all stations, 31-day running mean: 21 December %.2f, 1 January %.2f, 11 January %.2f, 21 January %.2f, 31 January %.2f, 10 February %.2f, 20 February %.2f' % tuple(allr31[clim.IDX[md]] for md in ((12, 21), (1, 1), (1, 11), (1, 21), (1, 31), (2, 10), (2, 20))))
for title, grp in (('summits', summ), ('inland low', low), ('islands', isl)):
    gc = running(np.mean(np.array([C[i] for i in grp]), axis=0), 31); print('  the mean curve of the %s, 31-day running mean: 1 January %.2f, 11 January %.2f, 21 January %.2f, 31 January %.2f, 10 February %.2f, 20 February %.2f; and 11 July %.2f, 21 July %.2f, 31 July %.2f, 10 August %.2f, 20 August %.2f' % ((title,) + tuple(gc[clim.IDX[md]] for md in ((1, 1), (1, 11), (1, 21), (1, 31), (2, 10), (2, 20), (7, 11), (7, 21), (7, 31), (8, 10), (8, 20)))))
print('PART 4c. How flat the top is, by other curves: the days within half a degree of the highest, median over stations:')
for label, f in (('running mean of 11 days', lambda c: running(c, 11)), ('running mean of 31 days', lambda c: running(c, 31)), ('two waves fitted', lambda c: FIT[2][1][::100] @ (FIT[2][0] @ c)), ('three waves fitted', lambda c: FIT[3][1][::100] @ (FIT[3][0] @ c))):
    n_ = [int((f(C[i]) >= f(C[i]).max() - 0.5).sum()) for i in ids]; print('  %-26s %d days (the stations: from %d to %d)' % (label, med(n_), min(n_), max(n_)))
print('PART 4d. A seventh way that does not ask for the single highest point: the MIDDLE of the warm top, the day half-way between the first and the last day on which the 11-day running mean lies within one degree of its highest (and the same for the cold bottom):')
def middle(c, sign):
    r = running(c, 11) * sign; on = np.where(r >= r.max() - 1.0)[0]; start = clim.JUN21 if sign > 0 else clim.DEC21
    lags = sorted(clim.lag(float(d), start) for d in on); return (lags[0] + lags[-1]) / 2, len(on)
MID = dict((i, middle(C[i], 1)) for i in ids); MIDW = dict((i, middle(C[i], -1)) for i in ids)
for label, D in (('warm top', MID), ('cold bottom', MIDW)):
    lowv = [D[i][0] for i in low]; mL = med(lowv); txt = []
    for title, grp in (('islands', isl), ('summits', summ)):
        d = med([D[i][0] for i in grp]) - mL; draws = [med(rng.sample(lowv, len(grp))) - mL for _ in range(5000)]; txt.append('%s %+.2f (draws as large or larger: %d of 5,000)' % (title, d, sum(1 for x in draws if x >= d)))
    start = clim.JUN21 if label == 'warm top' else clim.DEC21
    print('  middle of the %-12s all %5.1f (%s), the stretch %d days long at the median; inland low %5.1f; %s' % (label, med([D[i][0] for i in ids]), date(start + med([D[i][0] for i in ids])), med([D[i][1] for i in ids]), mL, '; '.join(txt)))
print('  rank correlation of the stations\' order by the middle of the warm top with their order by the sealed measure: %.3f' % score.spearman([MID[i][0] for i in ids], [S(i) for i in ids]))
for i in isl + summ: print('     %-22s middle of the warm top %5.1f (%s), of the cold bottom %5.1f (%s)' % (R[i]['name'], MID[i][0], date(clim.JUN21 + MID[i][0]), MIDW[i][0], date(clim.DEC21 + MIDW[i][0])))
print('PART 5. The stations with the largest and the smallest summer lags (sealed measure):')
order = sorted(ids, key=S)
for i in order[-12:][::-1]: print('  %5.2f  %-28s %5d m  %.2f N %.2f E  %s' % (S(i), R[i]['name'], float(R[i]['height_m']), float(R[i]['lat']), float(R[i]['lon']), 'island of the sheet' if i in score.ISLANDS else 'summit of the sheet' if i in score.SUMMITS else ''))
print('  ...')
for i in order[:6]: print('  %5.2f  %-28s %5d m  %.2f N %.2f E' % (S(i), R[i]['name'], float(R[i]['height_m']), float(R[i]['lat']), float(R[i]['lon'])))

print('PART 6. What the summer lag goes with (rank correlations over the %d stations):' % len(ids))
for key, name in (('height_m', 'height'), ('lat', 'latitude'), ('lon', 'longitude'), ('TMK_1991_amp', 'half-range of the yearly wave'), ('TMK_1991_mean', 'mean temperature')):
    print('  with %-30s %+.3f; among stations that are neither islands nor north of 53 degrees: %+.3f' % (name, score.spearman([float(R[i][key]) for i in ids], [S(i) for i in ids]), score.spearman([float(R[i][key]) for i in ids if i not in isl and float(R[i]['lat']) < 53.0], [S(i) for i in ids if i not in isl and float(R[i]['lat']) < 53.0])))
bands = ((0, 150), (150, 300), (300, 500), (500, 800), (800, 1100), (1100, 3000))
print('  by height, stations south of 53 degrees north: ' + '; '.join('%d to %d m: %d stations, median %.1f' % (a, b, len(v), med(v)) for a, b in bands for v in [[S(i) for i in ids if i not in isl and float(R[i]['lat']) < 53.0 and a <= float(R[i]['height_m']) < b]] if v))
north = [i for i in ids if float(R[i]['lat']) >= 53.0 and i not in isl]; print('  north of 53 degrees, not islands: %d stations, median %.1f; of them north of 54 degrees: %d, median %.1f' % (len(north), med([S(i) for i in north]), len([i for i in north if float(R[i]['lat']) >= 54.0]), med([S(i) for i in north if float(R[i]['lat']) >= 54.0])))

print('PART 7. The two periods, by each way (stations that qualify in both: median change from 1961-1990 to 1991-2020, days):')
two = [i for i in ids if not np.isnan(C61[i]).any()]
for h, name in HOWS:
    ch = [warm(C[i], h) - warm(C61[i], h) for i in two]; print('  %-32s %+.2f over %d stations; earlier at %d of them' % (name, med(ch), len(two), sum(1 for x in ch if x < 0)))
mc91 = np.mean(np.array([C[i] for i in two]), axis=0); mc61 = np.mean(np.array([C61[i] for i in two]), axis=0); mon = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
print('  warming of the mean curve of these stations, month by month (degrees): ' + ', '.join('%s %+.2f' % (n, float(np.mean(mc91[a:b] - mc61[a:b]))) for n, a, b in zip(('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'), mon, mon[1:])))
