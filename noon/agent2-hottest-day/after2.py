# after2.py KL-FOLDER STATIONS.tsv : looks after the blind recount's report (reader/recount/report.md), none of them sealed.
# The recount's instance found several things about the data and about how far the stations are independent; my rule is to
# run such findings again with a program of my own before they go into the write-up.  Each part names the finding it runs again.
import io, math, os, re, statistics, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clim, score
folder = sys.argv[1]; rows = score.read(sys.argv[2]); R = dict((r['id'], r) for r in rows); med = statistics.median
ids = [r['id'] for r in rows if score.num(r, 'TMK_1991_summer_lag') is not None]; files = dict((f.split('_')[2], f) for f in os.listdir(folder) if f.endswith('_hist.zip'))
isl = [i for i in ids if i in score.ISLANDS]; summ = [i for i in ids if i in score.SUMMITS]; low = [i for i in ids if i not in score.ISLANDS and float(R[i]['height_m']) < 300 and float(R[i]['lat']) < 53.0]
V = {}; PAR = {}; GEO = {}
for i in ids:
    z = zipfile.ZipFile(os.path.join(folder, files[i])); V[i] = clim.read_station(os.path.join(folder, files[i]))
    for n in z.namelist():
        if n.startswith('Metadaten_Parameter_klima_tag') and n.endswith('.txt'): PAR[i] = z.read(n).decode('latin-1')
        if n.startswith('Metadaten_Geographie') and n.endswith('.txt'): GEO[i] = z.read(n).decode('latin-1')

print('PART A (the recount\'s 4e). How the day\'s mean was formed, from each station\'s own list of parameters in its file:')
forms = {}; changes = {}; nochange = 0
for i in ids:
    spans = []
    for line in PAR[i].split('\n'):
        f = [x.strip() for x in line.split(';')]
        if len(f) > 8 and f[4] == 'TMK' and f[1].isdigit() and f[2].isdigit() and f[2] >= '19910101' and f[1] <= '20201231': spans.append((f[1], f[2], f[8]))
    spans.sort(); kinds = [s[2] for s in spans]
    for k in set(kinds): forms[k] = forms.get(k, 0) + 1
    cuts = [s[0] for s in spans[1:] if s[0] > '19910101']
    if len(set(kinds)) > 1:
        for c in cuts: changes[c] = changes.get(c, 0) + 1
    else: nochange += 1
print('  the ways of forming it that the lists name for some part of 1991-2020, with the number of stations: ' + '; '.join('"%s": %d' % kv for kv in sorted(forms.items(), key=lambda kv: (-kv[1], kv[0]))))
print('  stations whose way changed inside 1991-2020: %d of %d; the days on which a new entry begins, most frequent first: %s' % (len(ids) - nochange, len(ids), ', '.join('%s (%d stations)' % kv for kv in sorted(changes.items(), key=lambda kv: (-kv[1], kv[0]))[:5])))

print('PART B (the recount\'s 4f). Station moves inside 1991-2020, from each station\'s own list of places:')
def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1])); h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2; return 2 * 6371.0 * math.asin(math.sqrt(h))
more = h10 = h50 = k1 = k5 = 0
for i in ids:
    ent = []
    for line in GEO[i].split('\n')[1:]:
        f = [x.strip() for x in line.split(';')]
        if len(f) >= 6 and f[4].isdigit():
            end = f[5] if f[5].isdigit() else '99991231'
            if end >= '19910101' and f[4] <= '20201231': ent.append((float(f[1]), float(f[2]), float(f[3])))
    if len(ent) > 1:
        more += 1; hs = [e[0] for e in ent]; d = max(km(a[1:], b[1:]) for a in ent for b in ent)
        h10 += (max(hs) - min(hs)) >= 10; h50 += (max(hs) - min(hs)) >= 50; k1 += d >= 1.0; k5 += d >= 5.0
print('  of %d stations, %d have more than one entry of place or height that touches 1991-2020; the heights differ by 10 m or more at %d, by 50 m or more at %d; the places lie 1 km or more apart at %d, 5 km or more at %d' % (len(ids), more, h10, h50, k1, k5))

def curve_of(i, years, var='TMK'):
    ys = [y for y in years if y in V[i][var] and int(np.isnan(V[i][var][y]).sum()) <= 10]
    if len(ys) < max(5, int(0.8 * len(years))): return None
    c = np.nanmean(np.array([V[i][var][y] for y in ys]), axis=0); return None if np.isnan(c).any() else c
def S_of(c): return clim.lag(clim.fit(c)[0], clim.JUN21)
def W_of(c): return clim.lag(clim.fit(c)[1], clim.DEC21)
def O_of(c): return clim.lag(clim.fit(c)[2], clim.JUN21)

print('PART C (the recount\'s 4a, "the years"). The stations share their weather: the odd years of 1991-2020 against the even years, a split with no meaning:')
ds = []; dw = []
for i in ids:
    a = curve_of(i, range(1991, 2021, 2)); b = curve_of(i, range(1992, 2021, 2))
    if a is not None and b is not None: ds.append(S_of(a) - S_of(b)); dw.append(W_of(a) - W_of(b))
print('  summer lag, odd years less even years: larger at %d of %d stations, median %+.2f days; winter lag: larger at %d of %d, median %+.2f days' % (sum(1 for x in ds if x > 0), len(ds), med(ds), sum(1 for x in dw if x > 0), len(dw), med(dw)))

print('PART D (the recount\'s 4b). The change from 1961-1990 to 1991-2020 when the years of BOTH periods are drawn again (300 draws, seed 1, the same draw for every station):')
two = [i for i in ids if score.num(R[i], 'TMK_1961_summer_lag') is not None]; rng = np.random.default_rng(1)
Y1 = list(range(1961, 1991)); Y2 = list(range(1991, 2021)); mo = []; ms = []; later = []
for _ in range(300):
    p1 = [Y1[k] for k in rng.integers(0, 30, 30)]; p2 = [Y2[k] for k in rng.integers(0, 30, 30)]; co = []; cs = []
    for i in two:
        a = curve_of(i, p1); b = curve_of(i, p2)
        if a is None or b is None: continue
        co.append(O_of(b) - O_of(a)); cs.append(S_of(b) - S_of(a))
    mo.append(med(co)); ms.append(med(cs)); later.append(sum(1 for x in co if x > 0))
print('  over %d stations: the median change of the one-wave lag has a middle of %+.2f days over the draws, a standard deviation of %.2f, and is below nought in %d of 300 draws; the number of stations at which the wave came LATER runs from %d to %d' % (len(two), med(mo), float(np.std(mo)), sum(1 for x in mo if x < 0), min(later), max(later)))
print('  the median change of the summer lag (two waves): middle %+.2f, standard deviation %.2f, below nought in %d of 300 draws' % (med(ms), float(np.std(ms)), sum(1 for x in ms if x < 0)))
dec = [(1961, 1970), (1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020)]; per = {}
for i in ids:
    cs = [curve_of(i, range(a, b + 1)) for a, b in dec]
    if all(c is not None for c in cs): per[i] = cs
print('  by decade, over the %d stations that have every decade (8 of its 10 years or more): median one-wave lag %s; median summer lag (two waves) %s' % (len(per), ', '.join('%d-%d %.2f' % (a, b, med([O_of(per[i][k]) for i in per])) for k, (a, b) in enumerate(dec)), ', '.join('%d-%d %.2f' % (a, b, med([S_of(per[i][k]) for i in per])) for k, (a, b) in enumerate(dec))))

print('PART E (the recount\'s 4c). The day\'s mean, highest and lowest (two waves, 1991-2020; stations that qualify for all three):')
three = [i for i in ids if score.num(R[i], 'TXK_1991_summer_lag') is not None and score.num(R[i], 'TNK_1991_summer_lag') is not None]
g = lambda i, v, q: score.num(R[i], '%s_1991_%s' % (v, q))
first = sum(1 for i in three if g(i, 'TMK', 'summer_lag') < g(i, 'TXK', 'summer_lag') and g(i, 'TMK', 'summer_lag') < g(i, 'TNK', 'summer_lag'))
print('  the mean has its warmest day before BOTH the highest and the lowest at %d of %d stations' % (first, len(three)))
for v, name in (('TXK', 'highest'), ('TMK', 'mean'), ('TNK', 'lowest')): print('  %-8s median summer lag %.2f, winter lag %.2f, one-wave lag %.2f' % (name, med([g(i, v, 'summer_lag') for i in three]), med([g(i, v, 'winter_lag') for i in three]), med([g(i, v, 'onewave_lag') for i in three])))
between = sum(1 for i in three if g(i, 'TXK', 'onewave_lag') < g(i, 'TMK', 'onewave_lag') < g(i, 'TNK', 'onewave_lag')); print('  by the one-wave lag the mean lies between the highest and the lowest at %d of %d' % (between, len(three)))
c2 = []
for i in ids:
    c = PINV = None; co = clim.PINV2 @ np.nanmean(np.array([V[i]['TMK'][y] for y in clim.years_that_count(V[i]['TMK'], 1991, 2020)]), axis=0); c2.append(math.hypot(co[3], co[4]))
print('  the half-yearly wave of the fitted curve has a size of %.2f degrees at the middle station (the yearly wave: %.2f)' % (med(c2), med([score.num(R[i], 'TMK_1991_amp') for i in ids])))

print('PART F (the recount\'s 4a, differences between groups). The groups\' medians less the inland low median when the thirty years are drawn again (300 draws, seed 2, the same draw for every station; two waves):')
rng = np.random.default_rng(2); out = dict((k, []) for k in ('is', 'iw', 'ss', 'sw', 'ws')); hel = 0; sub = isl + summ + low
for _ in range(300):
    pick = [Y2[k] for k in rng.integers(0, 30, 30)]; s = {}; w = {}
    for i in sub:
        c = curve_of(i, pick)
        if c is not None: s[i] = S_of(c); w[i] = W_of(c)
    mL = med([s[i] for i in low if i in s]); mLw = med([w[i] for i in low if i in w])
    out['is'].append(med([s[i] for i in isl if i in s]) - mL); out['ss'].append(med([s[i] for i in summ if i in s]) - mL); out['iw'].append(med([w[i] for i in isl if i in w]) - mLw); out['sw'].append(med([w[i] for i in summ if i in w]) - mLw)
    out['ws'].append(mLw - mL); hel += max(s, key=s.get) == '02115'
def span(v): v = sorted(v); return '%+.2f (%+.2f to %+.2f in 95 of 100 draws)' % (med(v), v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1])
print('  islands less inland low: summer %s; winter %s' % (span(out['is']), span(out['iw'])))
print('  summits less inland low: summer %s; winter %s' % (span(out['ss']), span(out['sw'])))
print('  inland low, winter lag less summer lag: %s; below nought in %d of 300 draws' % (span(out['ws']), sum(1 for x in out['ws'] if x < 0)))
print('  Helgoland has the largest summer lag among the islands, the summits and the inland low stations in %d of 300 draws' % hel)

print('PART G (the recount\'s table by height). Winter lag and summer lag by height, stations that are not islands (two waves):')
bands = ((0, 100), (100, 300), (300, 600), (600, 1000), (1000, 3000)); notisl = [i for i in ids if i not in score.ISLANDS]
print('  ' + '; '.join('%d to %d m: %d stations, summer %.2f, winter %.2f' % (a, b, len(v), med([score.num(R[i], 'TMK_1991_summer_lag') for i in v]), med([score.num(R[i], 'TMK_1991_winter_lag') for i in v])) for a, b in bands for v in [[i for i in notisl if a <= float(R[i]['height_m']) < b]]))
