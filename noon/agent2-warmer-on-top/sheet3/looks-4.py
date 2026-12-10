"""looks-4.py -- looks after the third sheet's score (on no sheet).
 (1) A CONTROL: the scorer's own instrument (score3.py's lines, copied) on Garmisch-Partenkirchen, where the released piece found the years 1972
     to 1975 late: does this program find them?
 (2) The years that stand out on the sheet's print-out: the Hohenpeissenberg's 1971 and 1972, Oberstdorf's 1972 to 1976.  For each, by month:
     the days that can be tried and the days on which the daily mean is made by the stamps 7, 14, 21 moved by -2, -1, 0, +1, +2 hours.
 (3) The addition's table by part of the day (Garmisch-Partenkirchen less each of the three, the change with the move, the least and the most
     among the hours of each part), by the names and with Garmisch-Partenkirchen's stamps of 1972 to 1975 put back by one hour.
Clocks by the files' names (../dwd.py) in (3); stamps as written in (1) and (2)."""
import glob, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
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
def year_kind(n, on, late):
    if late > 100 and late > 3 * on: return 'LATE'
    if on > 100 and on > 3 * late: return 'ON TIME'
    return 'UNSETTLED'
print('(1) THE CONTROL: Garmisch-Partenkirchen, 1950 to 1985, by year: days tried / fit on time only / fit late only')
R = raw('01550'); T = daily('01550'); BY = {}
for day, tm in T.items():
    y = int(day[:4])
    if not 1950 <= y <= 1985: continue
    v = [R.get((day, h)) for h in (7, 14, 21, 8, 15, 22)]
    if None in v: continue
    f0 = abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051; f1 = abs((v[3] + v[4] + 2 * v[5]) / 4.0 - tm) <= 0.051
    e = BY.setdefault(y, [0, 0, 0]); e[0] += 1; e[1] += f0 and not f1; e[2] += f1 and not f0
print('   ' + ' '.join('%d:%d/%d/%d' % ((y % 100,) + tuple(BY[y])) for y in sorted(BY)))
late = [y for y in sorted(BY) if year_kind(*BY[y]) == 'LATE']; print('   LATE years: %s' % ' '.join(map(str, late))); print('FIG control_late %s' % ' '.join(map(str, late)))
print('(2) the years that stand out: by month, the days that can be tried, and the days on which the daily mean is made by the stamps 7, 14, 21 moved by -2, -1, 0, +1, +2 hours (a day may fit more than one)')
for name, sid, years in (('Hohenpeissenberg', '02290', (1970, 1971, 1972, 1973)), ('Oberstdorf', '03730', (1971, 1972, 1973, 1974, 1975, 1976, 1977))):
    R = raw(sid); T = daily(sid)
    for y in years:
        rows = []; tot = [0] * 6
        for m in range(1, 13):
            c = [0] * 6
            for day, tm in T.items():
                if int(day[:4]) != y or int(day[4:6]) != m: continue
                ok = True; f = []
                for k in (-2, -1, 0, 1, 2):
                    v = [R.get((day, h + k)) for h in (7, 14, 21)]
                    if None in v: ok = False; break
                    f.append(abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051)
                if not ok: continue
                c[0] += 1
                for j in range(5): c[j + 1] += f[j]
            rows.append('%d:%d/%s' % (m, c[0], '-'.join(map(str, c[1:])))); tot = [a + b for a, b in zip(tot, c)]
        print('   %s %d: %s | the year: %d days; %s' % (name, y, ' '.join(rows), tot[0], ' '.join('%+d:%d' % (k, tot[j + 1]) for j, k in enumerate((-2, -1, 0, 1, 2)))))
        print('FIG offsets_%s_%d %s' % (sid, y, ' '.join(map(str, tot))))
print('(3) the table by part of the day: the change with the move, least and most among the hours of each part, by the names | Garmisch-Partenkirchen\'s stamps of 1972 to 1975 put back')
S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ('01550', '03730', '02559', '02290')}; W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
G2 = {}
for h, a in S['01550'].items():
    if 1972 <= when(h)[0] <= 1975: G2[h - 1] = a
for h, a in S['01550'].items():
    if not 1972 <= when(h)[0] <= 1975 and h not in G2: G2[h] = a
MOVE = (1967, 12, 28)
def change(G, sid, y0, months):
    acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
    for h, a in G.items():
        b = S[sid].get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if m not in months: continue
        if y0 <= y and (y, m, d) < MOVE: e = acc['before'][hr]
        elif (y, m, d) >= MOVE and y <= 1985: e = acc['after'][hr]
        else: continue
        e[0] += round(a - b, 1); e[1] += 1
    return [acc['after'][i][0] / acc['after'][i][1] - acc['before'][i][0] / acc['before'][i][1] for i in range(24)]
for sid, y0, key, name in (('03730', 1950, 'o', 'Oberstdorf'), ('02559', 1955, 'k', 'Kempten'), ('02290', 1950, 'h', 'Hohenpeissenberg')):
    for season, months, se, parts in (('December to February', (12, 1, 2), 'djf', (('night', range(0, 9)), ('afternoon', range(12, 18)))), ('June to August', (6, 7, 8), 'jja', (('night', range(0, 6)), ('day', range(10, 17))))):
        c0 = change(S['01550'], sid, y0, months); c1 = change(G2, sid, y0, months)
        print('   less %-17s %s, put back: %s' % (name + ',', season, ' '.join('%+.2f' % x for x in c1)))
        for nm, hours in parts:
            a = [c0[i] for i in hours]; b = [c1[i] for i in hours]
            print('      hours %d to %d: by the names %+.2f to %+.2f; put back %+.2f to %+.2f; the largest move of an hour %+.2f' % (hours[0], hours[-1], min(a), max(a), min(b), max(b), max((b[i] - a[i] for i in range(len(a))), key=abs)))
            print('FIG back_%s_%s_%s %.4f %.4f %.4f %.4f %.4f' % (key, se, nm, min(a), max(a), min(b), max(b), max((b[i] - a[i] for i in range(len(a))), key=abs)))
