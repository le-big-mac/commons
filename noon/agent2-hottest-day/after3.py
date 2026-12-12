# after3.py KL-FOLDER STATIONS.tsv : looks after the checker's READING (reader/second-look-report.md), none of them sealed.
# The checker's "one thing" overturned my first finding (that the date of the warmest day hangs on the smoothing because
# thirty years are few): it found that the gap between the two-wave day and the running means' day repeats in independent
# years, so it is the shape of the year.  My rule is to run such a check again with a program of my own before the
# write-up takes it up.  Each part names what it runs again.  Days after 21 June (summer) or 21 December (winter).
import math, os, statistics, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
folder = sys.argv[1]; rows = score.read(sys.argv[2]); R = dict((r['id'], r) for r in rows); med = statistics.median
ids = [r['id'] for r in rows if score.num(r, 'TMK_1991_summer_lag') is not None]; files = dict((f.split('_')[2], f) for f in os.listdir(folder) if f.endswith('_hist.zip'))
isl = [i for i in ids if i in score.ISLANDS]; summ = [i for i in ids if i in score.SUMMITS]; low = [i for i in ids if i not in score.ISLANDS and float(R[i]['height_m']) < 300 and float(R[i]['lat']) < 53.0]
two = [i for i in ids if score.num(R[i], 'TMK_1961_summer_lag') is not None]
V = {}; PAR = {}
for i in ids:
    V[i] = clim.read_station(os.path.join(folder, files[i])); z = zipfile.ZipFile(os.path.join(folder, files[i]))
    for n in z.namelist():
        if n.startswith('Metadaten_Parameter_klima_tag') and n.endswith('.txt'): PAR[i] = z.read(n).decode('latin-1')
T = np.arange(365); W = clim.W; G = clim.G
def design(n, t): return np.column_stack([np.ones(len(t))] + [f(k * W * t) for k in range(1, n + 1) for f in (np.cos, np.sin)])
FIT = dict((n, (np.linalg.pinv(design(n, T)), design(n, G))) for n in (1, 2, 3, 4))
def running(c, k): h = k // 2; return np.convolve(np.concatenate([c[-h:], c, c[:h]]), np.ones(k) / k, mode='valid')
def ext(c, how, sign):          # the day of the top (sign 1) or the bottom (sign -1), as a lag after its solstice
    start = clim.JUN21 if sign > 0 else clim.DEC21
    if how[0] == 'w': P, XG = FIT[int(how[1:])]; y = sign * (XG @ (P @ c)); return clim.lag(float(G[int(np.argmax(y))]), start)
    if how == 'mid':
        r = sign * running(c, 11); on = sorted(clim.lag(float(d), start) for d in np.where(r >= r.max() - 1.0)[0]); return (on[0] + on[-1]) / 2
    return clim.lag(float(np.argmax(sign * running(c, int(how[1:])))), start)
HOWS = (('w1', 'the yearly wave alone'), ('w2', 'two waves (the sealed measure)'), ('w3', 'three waves'), ('w4', 'four waves'), ('r31', 'running mean of 31 days'), ('r15', 'running mean of 15 days'), ('r5', 'running mean of 5 days'), ('mid', 'the middle of the top'))
def date(day):
    d = int(round(day)) % 365; m, dd = clim.DAYS[d]; return '%d %s' % (dd, ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')[m - 1])
def curve_of(i, years, var='TMK', need=None):
    ys = [y for y in years if y in V[i][var] and int(np.isnan(V[i][var][y]).sum()) <= 10]
    if len(ys) < (need if need is not None else max(5, int(0.8 * len(years)))): return None
    c = np.nanmean(np.array([V[i][var][y] for y in ys]), axis=0); return None if np.isnan(c).any() else c
def mean_curve(stations, years):
    cs = [curve_of(i, years) for i in stations]; cs = [c for c in cs if c is not None]; return np.mean(np.array(cs), axis=0), len(cs)
Y1 = list(range(1961, 1991)); Y2 = list(range(1991, 2021))

print('PART A (the checker\'s one thing). Is the two-wave day early by luck or by the shape of the year?  The mean curve of the %d stations that qualify in both periods:' % len(two))
for a, b in ((1961, 1975), (1976, 1990), (1991, 2005), (2006, 2020)):
    c, n = mean_curve(two, range(a, b + 1)); t2 = ext(c, 'w2', 1); d = int(round(clim.JUN21 + t2))
    after = float(np.mean([c[(d + k) % 365] for k in range(1, 15)])); before = float(np.mean([c[(d - k) % 365] for k in range(1, 15)]))
    print('  %d-%d (%d stations): two waves %s; a month\'s mean %s; 15 days\' mean %s; the middle of the top %s; the 14 days after the two-wave top are %+.2f degrees against the 14 days before' % (a, b, n, date(clim.JUN21 + t2), date(clim.JUN21 + ext(c, 'r31', 1)), date(clim.JUN21 + ext(c, 'r15', 1)), date(clim.JUN21 + ext(c, 'mid', 1)), after - before))
for name, years, seed in (('1991-2020', Y2, 11), ('1961-1990', Y1, 12)):
    rng = np.random.default_rng(seed); later31 = later15 = latermid = 0; gap15 = []; gap31 = []; above = []; wl31 = wl15 = 0; week15 = week31 = 0; AUG1 = clim.lag(clim.IDX[(8, 1)], clim.JUN21)
    for _ in range(400):
        pick = [years[k] for k in rng.integers(0, 30, 30)]; c, n = mean_curve(two, pick); t2 = ext(c, 'w2', 1)
        later31 += ext(c, 'r31', 1) > t2; later15 += ext(c, 'r15', 1) > t2; latermid += ext(c, 'mid', 1) > t2; gap15.append(ext(c, 'r15', 1) - t2); gap31.append(ext(c, 'r31', 1) - t2); week15 += abs(ext(c, 'r15', 1) - AUG1) <= 7; week31 += abs(ext(c, 'r31', 1) - AUG1) <= 7
        fit2 = FIT[2][1][::100] @ (FIT[2][0] @ c); a0, b0 = clim.IDX[(7, 26)], clim.IDX[(8, 8)]; above.append(float(np.mean(c[a0:b0 + 1] - fit2[a0:b0 + 1])))
        w2 = ext(c, 'w2', -1); wl31 += ext(c, 'r31', -1) > w2; wl15 += ext(c, 'r15', -1) > w2
    print('  the years of %s drawn again 400 times (seed %d): the top by a month\'s mean is later than by two waves in %d draws, by 15 days\' mean in %d, by the middle of the top in %d; the gap to the 15 days\' mean has a middle of %+.1f days; from 26 July to 8 August the curve lies %+.2f degrees above the two-wave curve at the middle of the draws, above it in %d draws; in WINTER the bottom by a month\'s mean is later than by two waves in %d draws, by 15 days\' mean in %d' % (name, seed, later31, later15, latermid, med(gap15), med(above), sum(1 for x in above if x > 0), wl31, wl15))
    g15 = sorted(gap15); g31 = sorted(gap31); print('  %s, the same draws: the gap from the two-wave top to the 15 days\' mean lies between %+.1f and %+.1f days in 95 of 100 draws, to a month\'s mean between %+.1f and %+.1f (middle %+.1f); the top by 15 days\' mean lies within a week of 1 August in %d of 400 draws, by a month\'s mean in %d' % (name, g15[10], g15[389], g31[10], g31[389], med(gap31), week15, week31))
for name, years in (('1991-2020', Y2), ('1961-1990', Y1)):
    c, n = mean_curve(two, years); r = running(c, 31); top = int(np.argmax(r)); print('  %s: the month\'s running mean has its top on %s; 30 days before it lies %.2f degrees lower, 30 days after %.2f lower' % (name, date(top), r[top] - r[(top - 30) % 365], r[top] - r[(top + 30) % 365]))

print('PART B. The top and the bottom of the mean curve of those %d stations, by eight ways, in the two periods:' % len(two))
for name, years in (('1961-1990', Y1), ('1991-2020', Y2)):
    c, n = mean_curve(two, years)
    print('  %s: top %s' % (name, '; '.join('%s %s' % (h, date(clim.JUN21 + ext(c, h, 1))) for h, _ in HOWS)))
    print('  %s: bottom %s' % (name, '; '.join('%s %s' % (h, date(clim.DEC21 + ext(c, h, -1))) for h, _ in HOWS)))
    hs = [h for h, _ in HOWS if h != 'w1']; s = [ext(c, h, 1) for h in hs]; w = [ext(c, h, -1) for h in hs]          # the yearly wave alone cannot tell: its two lags differ by half a day by construction
    print('  %s: ways by which the bottom follows its solstice more closely than the top follows its own: %d of the %d that can tell the two apart' % (name, sum(1 for a, b in zip(s, w) if b < a), len(hs)))

print('PART C. The yearly wave alone, the eighth way (the sealed table\'s one-wave lag), and the groups by each way when the thirty years are drawn again (300 draws, seed 3, the same draw for every station):')
O = lambda i: score.num(R[i], 'TMK_1991_onewave_lag')
print('  medians, 1991-2020: all %.2f (%s); inland low %.2f; islands %.2f; summits %.2f; islands less inland low %+.2f; summits less inland low %+.2f' % (med([O(i) for i in ids]), date(clim.JUN21 + med([O(i) for i in ids])), med([O(i) for i in low]), med([O(i) for i in isl]), med([O(i) for i in summ]), med([O(i) for i in isl]) - med([O(i) for i in low]), med([O(i) for i in summ]) - med([O(i) for i in low])))
rng = np.random.default_rng(3); sub = isl + summ + low; D = dict(((h, g, s), []) for h, _ in HOWS for g in ('isl', 'summ') for s in (1, -1)); WS = dict((h, 0) for h, _ in HOWS); helmax = dict((h, 0) for h, _ in HOWS)
for _ in range(300):
    pick = [Y2[k] for k in rng.integers(0, 30, 30)]; cs = dict((i, curve_of(i, pick)) for i in sub); cs = dict((i, c) for i, c in cs.items() if c is not None)
    for h, _n in HOWS:
        s = dict((i, ext(c, h, 1)) for i, c in cs.items()); w = dict((i, ext(c, h, -1)) for i, c in cs.items())
        mL = med([s[i] for i in low if i in s]); mLw = med([w[i] for i in low if i in w])
        D[(h, 'isl', 1)].append(med([s[i] for i in isl if i in s]) - mL); D[(h, 'summ', 1)].append(med([s[i] for i in summ if i in s]) - mL)
        D[(h, 'isl', -1)].append(med([w[i] for i in isl if i in w]) - mLw); D[(h, 'summ', -1)].append(med([w[i] for i in summ if i in w]) - mLw)
        WS[h] += mLw < mL; helmax[h] += max(s, key=s.get) == '02115'
def span(v): v = sorted(v); return '%+.1f (%+.1f to %+.1f; above nought in %d of 300)' % (med(v), v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1], sum(1 for x in v if x > 0))
for h, name in HOWS:
    print('  %-32s summer: islands %s, summits %s' % (name, span(D[(h, 'isl', 1)]), span(D[(h, 'summ', 1)])))
    print('  %-32s winter: islands %s, summits %s' % ('', span(D[(h, 'isl', -1)]), span(D[(h, 'summ', -1)])))
    print('  %-32s the inland low stations\' winter lag is smaller than their summer lag in %d of 300 draws; Helgoland has the largest summer lag of these stations in %d of 300' % ('', WS[h], helmax[h]))

print('PART D. The islands and the summits one by one (1991-2020), by two waves, by the yearly wave alone and by a month\'s running mean:')
C91 = dict((i, curve_of(i, Y2, need=28)) for i in ids)
for i in sorted(isl + summ, key=lambda i: (i in summ, -float(R[i]['height_m']))):
    c = C91[i]; print('  %-22s %5d m: warmest day two waves %s, yearly wave %s, month\'s mean %s; coldest day two waves %s, month\'s mean %s' % (R[i]['name'], float(R[i]['height_m']), date(clim.JUN21 + ext(c, 'w2', 1)), date(clim.JUN21 + ext(c, 'w1', 1)), date(clim.JUN21 + ext(c, 'r31', 1)), date(clim.DEC21 + ext(c, 'w2', -1)), date(clim.DEC21 + ext(c, 'r31', -1))))
r31 = dict((i, ext(C91[i], 'r31', 1)) for i in ids); top = sorted(ids, key=lambda i: -r31[i])[:5]
print('  the five latest warmest days of all %d stations by a month\'s running mean: %s' % (len(ids), '; '.join('%s %s' % (R[i]['name'], date(clim.JUN21 + r31[i])) for i in top)))

print('PART E. Between the lowlands and the summits: the stations from 800 m to 1,000 m, and the five summits, against the inland low median (two waves):')
mLs = med([score.num(R[i], 'TMK_1991_summer_lag') for i in low]); mLw = med([score.num(R[i], 'TMK_1991_winter_lag') for i in low])
mid = sorted((i for i in ids if 800 <= float(R[i]['height_m']) < 1000), key=lambda i: float(R[i]['height_m']))
for i in mid + sorted(summ, key=lambda i: float(R[i]['height_m'])):
    print('  %-28s %5d m: winter %+.1f days, summer %+.1f days' % (R[i]['name'], float(R[i]['height_m']), score.num(R[i], 'TMK_1991_winter_lag') - mLw, score.num(R[i], 'TMK_1991_summer_lag') - mLs))
wm = [score.num(R[i], 'TMK_1991_winter_lag') - mLw for i in mid]; wsu = [score.num(R[i], 'TMK_1991_winter_lag') - mLw for i in summ]
print('  the %d stations from 800 to 1,000 m: winter %+.1f to %+.1f days against the inland low median; the %d summits: %+.1f to %+.1f; highest station under 1,000 m %d m, lowest summit %d m' % (len(mid), min(wm), max(wm), len(summ), min(wsu), max(wsu), max(float(R[i]['height_m']) for i in mid), min(float(R[i]['height_m']) for i in summ)))
others = sorted(((score.num(R[i], 'TMK_1991_winter_lag') - mLw, R[i]['name'], float(R[i]['height_m'])) for i in ids if i not in isl and i not in summ and float(R[i]['lat']) < 53.0 and 300 <= float(R[i]['height_m']) < 800), reverse=True)[:3]
print('  the three latest winters among inland stations from 300 to 800 m: ' + '; '.join('%s (%d m) %+.1f' % (n, h, d) for d, n, h in others))

print('PART F (the checker\'s 5, the forming of the mean). Each station\'s own first day of hourly means, and what the change did to the timing: the day\'s mean against the middle of the day\'s highest and lowest, after the change less before it:')
res = dict((k, []) for k in ('one', 'summer', 'winter', 'level')); firsts = {}
for i in ids:
    first = None
    for line in PAR[i].split('\n'):
        f = [x.strip() for x in line.split(';')]
        if len(f) > 8 and f[4] == 'TMK' and 'Stundenwerten' in f[8] and f[1].isdigit(): first = f[1] if first is None else min(first, f[1])
    if first is None: continue
    firsts[i] = first; y0 = int(first[:4]) + (0 if first[4:] == '0101' else 1)
    def pair(years):
        ys = [y for y in years if all(y in V[i][v] and int(np.isnan(V[i][v][y]).sum()) <= 10 for v in ('TMK', 'TXK', 'TNK'))]
        if len(ys) < 10: return None
        m = np.nanmean(np.array([V[i]['TMK'][y] for y in ys]), axis=0); mm = (np.nanmean(np.array([V[i]['TXK'][y] for y in ys]), axis=0) + np.nanmean(np.array([V[i]['TNK'][y] for y in ys]), axis=0)) / 2
        if np.isnan(m).any() or np.isnan(mm).any(): return None
        return (ext(m, 'w1', 1) - ext(mm, 'w1', 1), ext(m, 'w2', 1) - ext(mm, 'w2', 1), ext(m, 'w2', -1) - ext(mm, 'w2', -1), float(np.mean(m - mm)))
    a = pair(range(1961, int(first[:4]))); b = pair(range(y0, 2021))
    if a is None or b is None: continue
    for k, x, y in zip(('one', 'summer', 'winter', 'level'), a, b): res[k].append(y - x)
bydate = {}
for i, f in firsts.items(): bydate[f[:4]] = bydate.get(f[:4], 0) + 1
same = 0
for i in firsts:
    fx = None
    for line in PAR[i].split('\n'):
        f = [x.strip() for x in line.split(';')]
        if len(f) > 8 and f[4] == 'TXK' and '00:00 - 24:00' in f[8] and f[1].isdigit(): fx = f[1] if fx is None else min(fx, f[1])
    same += fx == firsts[i]
print('  the reading of the day\'s highest (from 0 to 24 o\'clock in place of from one evening to the next) begins on the same day as the hourly means at %d of %d stations' % (same, len(firsts)))
print('  first day of hourly means: on 1 April 2001 at %d stations; by year: %s' % (sum(1 for f in firsts.values() if f == '20010401'), ', '.join('%s: %d' % kv for kv in sorted(bydate.items()))))
q = lambda v: (sorted(v)[len(v) // 4], sorted(v)[3 * len(v) // 4])
print('  over %d stations with ten years or more on each side: the yearly wave %+.2f day (quartiles %+.2f, %+.2f); the two-wave summer lag %+.2f day (%+.2f, %+.2f); the two-wave winter lag %+.2f day (%+.2f, %+.2f); the level %+.2f degree (%+.2f, %+.2f)' % (len(res['one']), med(res['one']), *q(res['one']), med(res['summer']), *q(res['summer']), med(res['winter']), *q(res['winter']), med(res['level']), *q(res['level'])))

print('PART G (the checker\'s answer to "cannot be a fact about the weather"). The day\'s mean against the middle of the day\'s highest and lowest, month by month, and how often the mean has its warmest day before both:')
three = [i for i in ids if score.num(R[i], 'TXK_1991_summer_lag') is not None and score.num(R[i], 'TNK_1991_summer_lag') is not None]
cm = {}; 
for i in three:
    a = curve_of(i, Y2, 'TMK', need=28); b = curve_of(i, Y2, 'TXK', need=28); c = curve_of(i, Y2, 'TNK', need=28)
    if a is not None and b is not None and c is not None: cm[i] = (a, b, c)
mon = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]; names = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
diff = np.mean(np.array([a - (b + c) / 2 for a, b, c in cm.values()]), axis=0)
print('  over %d stations, 1991-2020: the mean less the middle of highest and lowest, in degrees: %s' % (len(cm), ', '.join('%s %+.2f' % (n, float(np.mean(diff[x:y]))) for n, x, y in zip(names, mon, mon[1:]))))
for how, label in (('w1', 'the yearly wave alone'), ('w2', 'two waves'), ('r31', 'a month\'s running mean')):
    k = sum(1 for a, b, c in cm.values() if ext(a, how, 1) < ext(b, how, 1) and ext(a, how, 1) < ext(c, how, 1)); print('  by %s the mean has its warmest day before both the highest and the lowest at %d of %d stations' % (label, k, len(cm)))

print('PART H (the checker\'s check of "winters differ more from year to year than summers"). The mean of all stations for each month of each year from 1991 to 2020, and how much it differs from year to year:')
mon = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]; names = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'); sd = []
for k in range(12):
    per_year = []
    for y in Y2:
        v = [float(np.nanmean(V[i]['TMK'][y][mon[k]:mon[k + 1]])) for i in ids if y in V[i]['TMK'] and int(np.isnan(V[i]['TMK'][y]).sum()) <= 10]
        per_year.append(sum(v) / len(v))
    sd.append(float(np.std(per_year, ddof=1)))
print('  standard deviation over the thirty years, in degrees: ' + ', '.join('%s %.2f' % (n, x) for n, x in zip(names, sd)))
