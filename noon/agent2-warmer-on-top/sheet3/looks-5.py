"""looks-5.py -- further looks after the third sheet's score (on no sheet), after looks-4 showed months at the Hohenpeissenberg in which the three
readings that make the daily mean sit an hour EARLY (at the stamps 6, 13, 20), which the sheet's instrument, made for late years, does not ask.
 (1) MONTH BY MONTH, all four further stations, their years to 1985: a month is EARLY if on 20 days or more the daily mean is made by the stamps
     6, 13, 20 and not by 7, 14, 21, and on three times as many days as the other way round; LATE likewise with 8, 15, 22.  The months so found.
 (2) A SECOND TEST that does not use the daily file: the Hohenpeissenberg's hour-to-hour changes (less their mean for the month, hour of the day
     and year) against Kempten's and Oberstdorf's changes k hours later, k = -3..3: at which k do they agree best (a parabola through three), in
     the EARLY months of (1) and in the other months of 1970 to 1973?  Stamps as the files name them (all MEZ in those years).
 (3) THE CLOCKS SET BY THE DATA: Garmisch-Partenkirchen's stamps of 1972 to 1975 put back one hour (the released finding), the Hohenpeissenberg's
     EARLY months put forward one hour.  The addition's table by part of the day that way, beside the one by the names.
 (4) The Zugspitze over the Hohenpeissenberg, of 100 hours of a year: 1971, 1972 and the mean of 1968 to 1985, by the names and with the EARLY
     months put forward (the second sheet's pair P3)."""
import glob, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
ST = [('Oberstdorf', '03730', 1950), ('Kempten', '02559', 1955), ('Hohenpeissenberg', '02290', 1950), ('Wendelstein', '05467', 1964)]
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def raw(sid):
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); out = {}
    for line in z.read(next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_'))).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        d = p[1].strip(); t = float(p[3])
        if t > -990: out[(d[:8], int(d[8:10]))] = t
    return out
def daily(sid):
    z = zipfile.ZipFile(glob.glob(DD + sid + '/*.zip')[0]); lines = z.read(next(n for n in z.namelist() if n.startswith('produkt_klima_tag_'))).decode('latin-1').split('\n'); head = [x.strip() for x in lines[0].split(';')]; i = head.index('TMK'); out = {}
    for line in lines[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) > i and float(p[i]) > -990: out[p[1][:8]] = float(p[i])
    return out
print('(1) MONTH BY MONTH: months that are EARLY (the daily mean made by the stamps 6, 13, 20) or LATE (8, 15, 22), by 20 days or more and three to one')
EARLY = {}
for name, sid, y0 in ST:
    R = raw(sid); T = daily(sid); BM = {}
    for day, tm in T.items():
        y = int(day[:4])
        if not y0 <= y <= 1985: continue
        f = []
        for k in (-1, 0, 1):
            v = [R.get((day, h + k)) for h in (7, 14, 21)]
            f.append(None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051)
        if None in f: continue
        e = BM.setdefault((y, int(day[4:6])), [0, 0, 0, 0]); e[0] += 1; e[1] += f[0] and not f[1]; e[2] += f[1] and not f[0] and not f[2]; e[3] += f[2] and not f[1]
    early = sorted(k for k, e in BM.items() if e[1] >= 20 and e[1] >= 3 * e[2]); late = sorted(k for k, e in BM.items() if e[3] >= 20 and e[3] >= 3 * e[2])
    EARLY[sid] = set(early)
    print('   %-17s months tried %d; EARLY %d: %s; LATE %d: %s' % (name + ':', len(BM), len(early), ' '.join('%s %d (%d of %d days)' % (MON[m - 1], y, BM[(y, m)][1], BM[(y, m)][0]) for y, m in early) or 'none', len(late), ' '.join('%s %d' % (MON[m - 1], y) for y, m in late) or 'none'))
    print('FIG early_months_%s %s' % (sid, ' '.join('%d-%02d' % k for k in early) or 'none')); print('FIG late_months_%s %s' % (sid, ' '.join('%d-%02d' % k for k in late) or 'none')); print('FIG months_tried_%s %d' % (sid, len(BM)))
S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ('05792', '01550', '03730', '02559', '02290')}; W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
print('(2) A SECOND TEST, without the daily file: the Hohenpeissenberg\'s hour-to-hour changes against another station\'s changes k hours later')
def anomalies(X):
    tot = {}; cnt = {}
    for h, t in X.items():
        y, m, d, hr = when(h); k = (y, m, hr); tot[k] = tot.get(k, 0.0) + t; cnt[k] = cnt.get(k, 0) + 1
    return {h: t - tot[when(h)[:2] + (when(h)[3],)] / cnt[when(h)[:2] + (when(h)[3],)] for h, t in X.items()}
def changes(sid, y0, y1): return anomalies({h: S[sid][h + 1] - S[sid][h] for h in S[sid] if h + 1 in S[sid] and y0 <= when(h)[0] <= y1})
dH = changes('02290', 1970, 1973)
for other, oname in (('02559', 'Kempten'), ('03730', 'Oberstdorf')):
    dO = changes(other, 1970, 1973); acc = {'early': {}, 'other': {}}
    for h, x in dH.items():
        y, m, d, hr = when(h); g = acc['early' if (y, m) in EARLY['02290'] else 'other']
        for k in range(-3, 4):
            z = dO.get(h + k)
            if z is None: continue
            e = g.setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); e[0] += 1; e[1] += x; e[2] += z; e[3] += x * x; e[4] += z * z; e[5] += x * z
    for gname in ('early', 'other'):
        r = {k: (e[5] - e[1] * e[2] / e[0]) / (((e[3] - e[1] * e[1] / e[0]) * (e[4] - e[2] * e[2] / e[0])) ** 0.5) for k, e in acc[gname].items()}
        best = max(range(-2, 3), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; top = best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0)
        print('   against %-10s the %s months of 1970 to 1973 (%d hours): correlation at k = -2..2: %s; largest at %+.2f hours' % (oname + ',', 'EARLY' if gname == 'early' else 'other', acc[gname][0][0], ' '.join('%.3f' % r[k] for k in range(-2, 3)), top))
        print('FIG lag_%s_%s %.4f %d' % (other, gname, top, acc[gname][0][0]))
print('(3) THE CLOCKS SET BY THE DATA (Garmisch-Partenkirchen 1972 to 1975 put back, the Hohenpeissenberg\'s EARLY months put forward): the change with the move, least and most among the hours of each part')
def shifted(series, test, by):
    out = {}
    for h, a in series.items():
        if test(h): out[h + by] = a
    for h, a in series.items():
        if not test(h) and h not in out: out[h] = a
    return out
G2 = shifted(S['01550'], lambda h: 1972 <= when(h)[0] <= 1975, -1); H2 = shifted(S['02290'], lambda h: when(h)[:2] in EARLY['02290'], +1)
MOVE = (1967, 12, 28)
def change(G, O, y0, months):
    acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
    for h, a in G.items():
        b = O.get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if m not in months: continue
        if y0 <= y and (y, m, d) < MOVE: e = acc['before'][hr]
        elif (y, m, d) >= MOVE and y <= 1985: e = acc['after'][hr]
        else: continue
        e[0] += round(a - b, 1); e[1] += 1
    return [acc['after'][i][0] / acc['after'][i][1] - acc['before'][i][0] / acc['before'][i][1] for i in range(24)]
for sid, y0, key, name in (('03730', 1950, 'o', 'Oberstdorf'), ('02559', 1955, 'k', 'Kempten'), ('02290', 1950, 'h', 'Hohenpeissenberg')):
    O2 = H2 if sid == '02290' else S[sid]
    for season, months, se, parts in (('December to February', (12, 1, 2), 'djf', (('night', range(0, 9)), ('afternoon', range(12, 18)))), ('June to August', (6, 7, 8), 'jja', (('night', range(0, 6)), ('day', range(10, 17))))):
        c0 = change(S['01550'], S[sid], y0, months); c1 = change(G2, O2, y0, months)
        print('   less %-17s %s: %s' % (name + ',', season, ' '.join('%+.2f' % x for x in c1)))
        for nm, hours in parts:
            a = [c0[i] for i in hours]; b = [c1[i] for i in hours]
            print('      hours %d to %d: by the names %+.2f to %+.2f (mean %+.2f); by the data %+.2f to %+.2f (mean %+.2f)' % (hours[0], hours[-1], min(a), max(a), sum(a) / len(a), min(b), max(b), sum(b) / len(b)))
            print('FIG set_%s_%s_%s %.4f %.4f %.4f %.4f %.4f %.4f' % (key, se, nm, min(a), max(a), sum(a) / len(a), min(b), max(b), sum(b) / len(b)))
print('(4) the Zugspitze over the Hohenpeissenberg, of 100 hours of a year, by the names and with the EARLY months put forward')
def shares(H):
    Y = {}
    for h, a in S['05792'].items():
        b = H.get(h)
        if b is None: continue
        y = when(h)[0]; e = Y.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    return {y: 100.0 * e[1] / e[0] for y, e in Y.items() if e[0] >= 8000}
a = shares(S['02290']); b = shares(H2)
def mean(Y, y0, y1): v = [Y[y] for y in range(y0, y1 + 1) if y in Y]; return sum(v) / len(v), len(v)
print('   1971: %.3f and %.3f; 1972: %.3f and %.3f; mean of 1968 to 1985: %.3f (%d years) and %.3f (%d); mean of 1950 to 1967: %.3f; the ratio %.3f and %.3f' % (a[1971], b[1971], a[1972], b[1972], mean(a, 1968, 1985)[0], mean(a, 1968, 1985)[1], mean(b, 1968, 1985)[0], mean(b, 1968, 1985)[1], mean(a, 1950, 1967)[0], mean(a, 1968, 1985)[0] / mean(a, 1950, 1967)[0], mean(b, 1968, 1985)[0] / mean(b, 1950, 1967)[0]))
print('FIG p3_names %.4f %.4f %.4f' % (mean(a, 1950, 1967)[0], mean(a, 1968, 1985)[0], mean(a, 1968, 1985)[0] / mean(a, 1950, 1967)[0])); print('FIG p3_set %.4f %.4f %.4f' % (mean(b, 1950, 1967)[0], mean(b, 1968, 1985)[0], mean(b, 1968, 1985)[0] / mean(b, 1950, 1967)[0]))
