"""looks-3.py -- what the checker's third look found, run again by a program of my own (on no sheet; after the score and after its report).
 (1) THE DAY: Garmisch-Partenkirchen less Oberstdorf at night (hours 0 to 6), 1 to 27 December 1967 and 28 December 1967 to 31 January 1968;
     and winter by winter (December of the year before, January, February; hours 0 to 6) less Oberstdorf, Kempten and the Hohenpeissenberg,
     and Kempten less Oberstdorf.
 (2) YEAR BY YEAR: a summit's share over Garmisch-Partenkirchen divided by its share over Oberstdorf, for the Wendelstein and the Zugspitze.
 (3) January at 7 o'clock, the Zugspitze over Oberstdorf, by Oberstdorf's own sites and by decade.
 (4) Garmisch-Partenkirchen less each of the three, the change with the move by hour of the day, winter and summer: the ranges that the
     write-up's sentence names.
 (5) The three stations against one another at night, before and after: did one of THEM change at the date?
 (6) The clocks: Garmisch-Partenkirchen's stamps of 1972 to 1975 moved back an hour; those years left out.
 (7) Garmisch-Partenkirchen's lowest and highest hourly value of a day less the daily file's lowest and highest, before and after the move.
Clocks by the files' names (../dwd.py)."""
import glob, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ('05792', '01550', '03730', '02559', '02290', '05467')}
NAME = {'01550': 'Garmisch-Partenkirchen', '03730': 'Oberstdorf', '02559': 'Kempten', '02290': 'Hohenpeissenberg', '05792': 'Zugspitze', '05467': 'Wendelstein'}
W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
MOVE = (1967, 12, 28)
def fig(k, v): print('FIG %s %s' % (k, v))

print('(1) THE DAY.  Garmisch-Partenkirchen less Oberstdorf, hours 0 to 6, mean over the hours with both')
acc = {'a': [0.0, 0], 'b': [0.0, 0]}
for h, a in S['01550'].items():
    b = S['03730'].get(h)
    if b is None: continue
    y, m, d, hr = when(h)
    if hr > 6: continue
    if (1967, 12, 1) <= (y, m, d) < MOVE: e = acc['a']
    elif MOVE <= (y, m, d) <= (1968, 1, 31): e = acc['b']
    else: continue
    e[0] += round(a - b, 1); e[1] += 1
print('   1 to 27 December 1967: %+.2f (%d hours); 28 December 1967 to 31 January 1968: %+.2f (%d hours)' % (acc['a'][0] / acc['a'][1], acc['a'][1], acc['b'][0] / acc['b'][1], acc['b'][1]))
fig('day_before', '%.4f' % (acc['a'][0] / acc['a'][1])); fig('day_before_n', acc['a'][1]); fig('day_after', '%.4f' % (acc['b'][0] / acc['b'][1])); fig('day_after_n', acc['b'][1])
def winters(x, yy):
    out = {}
    for h, a in S[x].items():
        b = S[yy].get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if hr > 6 or m not in (12, 1, 2): continue
        w = y + 1 if m == 12 else y; e = out.setdefault(w, [0.0, 0]); e[0] += round(a - b, 1); e[1] += 1
    return {w: e[0] / e[1] for w, e in out.items() if e[1] >= 500}
for x, yy, key in (('01550', '03730', 'g_o'), ('01550', '02559', 'g_k'), ('01550', '02290', 'g_h'), ('02559', '03730', 'k_o')):
    w = winters(x, yy); first = 1956; bef = [w[i] for i in range(first, 1968) if i in w]; aft = [w[i] for i in range(1969, 1986) if i in w]
    print('   %s less %s, by winter (of the January\'s year), hours 0 to 6:' % (NAME[x], NAME[yy])); print('      ' + ' '.join('%d:%+.1f' % (i, w[i]) for i in range(1951, 1986) if i in w))
    print('      winters %d to 1967 (%d): %+.2f to %+.2f; the winter of the move (1968): %+.2f; winters 1969 to 1985 (%d): %+.2f to %+.2f' % (first, len(bef), min(bef), max(bef), w[1968], len(aft), min(aft), max(aft)))
    for nm, v in (('before_min', min(bef)), ('before_max', max(bef)), ('move', w[1968]), ('after_min', min(aft)), ('after_max', max(aft))): fig('winter_%s_%s' % (key, nm), '%.4f' % v)
    fig('winter_%s_n' % key, '%d %d' % (len(bef), len(aft)))

print('(2) YEAR BY YEAR.  A summit\'s share of hours warmer than Garmisch-Partenkirchen divided by its share warmer than Oberstdorf (years with 8,000 hours at both pairs)')
def shares(top, foot):
    Y = {}
    for h, a in S[top].items():
        b = S[foot].get(h)
        if b is None: continue
        y = when(h)[0]; e = Y.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    return {y: 100.0 * e[1] / e[0] for y, e in Y.items() if e[0] >= 8000}
for top, key, spans in (('05467', 'w', ((1957, 1963), (1964, 1967), (1968, 1985))), ('05792', 'z', ((1950, 1967), (1968, 1985)))):
    g = shares(top, '01550'); o = shares(top, '03730'); r = {y: g[y] / o[y] for y in g if y in o}
    print('   %s: ' % NAME[top] + ' '.join('%d:%.2f' % (y, r[y]) for y in sorted(r) if y <= 1985))
    for y0, y1 in spans:
        v = [r[y] for y in range(y0, y1 + 1) if y in r]; print('      %d to %d (%d years): %.2f to %.2f' % (y0, y1, len(v), min(v), max(v))); fig('ratio_%s_%d_%d' % (key, y0, y1), '%.4f %.4f %d' % (min(v), max(v), len(v)))

print('(3) January at 7 o\'clock, the Zugspitze warmer than Oberstdorf: by Oberstdorf\'s own sites, over 1968 to 1985, and by decade')
c = {}
for h, a in S['05792'].items():
    b = S['03730'].get(h)
    if b is None: continue
    y, m, d, hr = when(h)
    if not (m == 1 and hr == 7 and y <= 2025): continue
    ks = ['site1' if (y, m, d) < MOVE else ('site1b' if (y, m, d) <= (1994, 7, 16) else 'site2'), 'dec%d' % (y // 10 * 10)] + (['y6885'] if 1968 <= y <= 1985 else [])
    for k in ks: e = c.setdefault(k, [0, 0]); e[1] += 1; e[0] += a > b
for k, words in (('site1', 'before 28 December 1967'), ('site1b', '28 December 1967 to 16 July 1994'), ('site2', 'from 17 July 1994 (Oberstdorf\'s station moved)'), ('y6885', '1968 to 1985')):
    print('   %-48s %d of %d (%.1f of 100)' % (words, c[k][0], c[k][1], 100.0 * c[k][0] / c[k][1])); fig('jan7_o_%s' % k, '%d %d' % tuple(c[k]))
dec = sorted(k for k in c if k.startswith('dec')); print('   by decade: ' + '; '.join('%ss %d of %d (%.0f)' % (k[3:], c[k][0], c[k][1], 100.0 * c[k][0] / c[k][1]) for k in dec))
full = [k for k in dec if c[k][1] >= 300]; fig('jan7_o_decade_min', '%.4f %s' % min((100.0 * c[k][0] / c[k][1], k[3:]) for k in full)); fig('jan7_o_decade_max', '%.4f %s' % max((100.0 * c[k][0] / c[k][1], k[3:]) for k in full))

print('(4) Garmisch-Partenkirchen less a station that stood still: the change with the move (28 December 1967 to 1985, less the years before), by hour of the day')
def change(sid, y0, months, g=None):
    g = g or S['01550']; acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
    for h, a in g.items():
        b = S[sid].get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if m not in months: continue
        if y0 <= y and (y, m, d) < MOVE: e = acc['before'][hr]
        elif (y, m, d) >= MOVE and y <= 1985: e = acc['after'][hr]
        else: continue
        e[0] += round(a - b, 1); e[1] += 1
    return [acc['after'][i][0] / acc['after'][i][1] - acc['before'][i][0] / acc['before'][i][1] for i in range(24)]
def rng(ch, hours): v = [ch[i] for i in hours]; return min(v), max(v)
for sid, y0, key in (('03730', 1950, 'o'), ('02559', 1955, 'k'), ('02290', 1950, 'h')):
    for season, months, se, parts in (('December to February', (12, 1, 2), 'djf', (('night', range(0, 9)), ('afternoon', range(12, 18)))), ('June to August', (6, 7, 8), 'jja', (('night', range(0, 6)), ('day', range(10, 17))))):
        ch = change(sid, y0, months); print('   less %-17s %s, from %d: %s' % (NAME[sid] + ',', season, y0, ' '.join('%+.2f' % x for x in ch)))
        for nm, hours in parts:
            lo, hi = rng(ch, hours); print('      hours %d to %d: %+.2f to %+.2f (mean %+.2f)' % (hours[0], hours[-1], lo, hi, sum(ch[i] for i in hours) / len(hours))); fig('chg_%s_%s_%s' % (key, se, nm), '%.4f %.4f %.4f' % (lo, hi, sum(ch[i] for i in hours) / len(hours)))

print('(5) The three stations against one another at night (hours 0 to 6): mean 1955 to 27 December 1967, mean 28 December 1967 to 1985, the change')
for x, yy, key in (('02559', '03730', 'k_o'), ('03730', '02290', 'o_h'), ('02559', '02290', 'k_h')):
    for season, months, se in (('December to February', (12, 1, 2), 'djf'), ('June to August', (6, 7, 8), 'jja')):
        ch = change(yy, 1955, months, S[x]); v = sum(ch[i] for i in range(0, 7)) / 7
        print('   %s less %s, %s: change %+.2f at night; by day (hours 11 to 15) %+.2f' % (NAME[x], NAME[yy], season, v, sum(ch[i] for i in range(11, 16)) / 5)); fig('still_%s_%s' % (key, se), '%.4f %.4f' % (v, sum(ch[i] for i in range(11, 16)) / 5))

print('(6) THE CLOCKS.  Garmisch-Partenkirchen\'s stamps of 1972 to 1975 an hour back; those four years left out: mean yearly share, 1968 to 1985')
def late(h): y = when(h)[0]; return 1972 <= y <= 1975
G2 = {}
for h, a in S['01550'].items():
    if late(h): G2[h - 1] = a
for h, a in S['01550'].items():
    if not late(h) and h not in G2: G2[h] = a
def mean_share(top, G, skip=()):
    Y = {}
    for h, a in S[top].items():
        b = G.get(h)
        if b is None: continue
        y = when(h)[0]; e = Y.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    ys = [y for y in range(1968, 1986) if y in Y and Y[y][0] >= 8000 and y not in skip]; return sum(100.0 * Y[y][1] / Y[y][0] for y in ys) / len(ys), len(ys)
for top, key in (('05467', 'w'), ('05792', 'z')):
    a = mean_share(top, S['01550']); b = mean_share(top, G2); cc = mean_share(top, S['01550'], (1972, 1973, 1974, 1975))
    print('   %s over Garmisch-Partenkirchen: by the names %.2f (%d years); stamps an hour back %.2f (%d); the four years left out %.2f (%d)' % ((NAME[top],) + a + b + cc)); fig('clock_%s' % key, '%.4f %.4f %.4f' % (a[0], b[0], cc[0]))

print('(7) Garmisch-Partenkirchen: the lowest and highest of a day\'s 24 hourly values less the daily file\'s lowest (TNK) and highest (TXK)')
z = zipfile.ZipFile(glob.glob(DD + '01550/*.zip')[0]); name = next(n for n in z.namelist() if n.startswith('produkt_klima_tag_')); lines = z.read(name).decode('latin-1').split('\n')
head = [x.strip() for x in lines[0].split(';')]; i_x, i_n = head.index('TXK'), head.index('TNK'); DAY = {}
for line in lines[1:]:
    p = [x.strip() for x in line.split(';')]
    if len(p) > max(i_x, i_n) and float(p[i_x]) > -990 and float(p[i_n]) > -990: DAY[(int(p[1][:4]), int(p[1][4:6]), int(p[1][6:8]))] = (float(p[i_x]), float(p[i_n]))
byday = {}
for h, t in S['01550'].items():
    y, m, d, hr = when(h)
    if 1960 <= y <= 1971: byday.setdefault((y, m, d), []).append(t)
acc = {'before': [0.0, 0.0, 0], 'after': [0.0, 0.0, 0]}
for day, v in byday.items():
    if len(v) != 24 or day not in DAY: continue
    e = acc['before' if day < MOVE else 'after']; e[0] += min(v) - DAY[day][1]; e[1] += max(v) - DAY[day][0]; e[2] += 1
for k, words in (('before', '1960 to 27 December 1967'), ('after', '28 December 1967 to 1971')):
    e = acc[k]; print('   %s (%d days): lowest %+.2f, highest %+.2f' % (words, e[2], e[0] / e[2], e[1] / e[2])); fig('extremes_%s' % k, '%.4f %.4f %d' % (e[0] / e[2], e[1] / e[2], e[2]))
