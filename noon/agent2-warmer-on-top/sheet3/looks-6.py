"""looks-6.py -- what the checker's fourth look found, run again by a program of my own (on no sheet; after the score and after its report).
 (1) Garmisch-Partenkirchen month by month, 1971 to 1976: the days on which the daily mean is made only by the stamps 7, 14, 21 and only by
     8, 15, 22.  The checker: March 1972 is on time, inside the late years.
 (2) The Hohenpeissenberg, day by day at the edges of its early months, and 24 February to 2 March 1973: which set of stamps makes the mean.
 (3) THE SUN: the Hohenpeissenberg's mean temperature by stamp, May to August, year by year from 1968 to 1975: the stamps of the lowest and
     of the highest.  (In 1971 the early months are March to August, in 1972 March to December.)
 (4) THE PAIRS, for each stretch by itself: the Hohenpeissenberg's hour-to-hour changes against Kempten's, Oberstdorf's, the Wendelstein's and
     the Zugspitze's k hours later; the k of best agreement in March to August 1971, in March to December 1972, in the two single Januaries
     (1971 and 1974) together, and in the same calendar months of the years beside them (1970 and 1973 for the stretches; the Januaries of
     1970, 1972, 1973, 1975).
 (5) THE CLOCKS SET BY THE DATA, by months: Garmisch-Partenkirchen's LATE MONTHS of (1) put back (so March 1972 stays), the Hohenpeissenberg's
     18 months and three days put forward.  The table by part of the day, and the second sheet's pairs P3, P4 and P0 that way."""
import datetime, glob, sys, zipfile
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
def fits(R, T, day):
    f = []
    for k in (-1, 0, 1):
        v = [R.get((day, h + k)) for h in (7, 14, 21)]
        f.append(None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - T[day]) <= 0.051)
    return f
print('(1) Garmisch-Partenkirchen, month by month: days tried / only 7, 14, 21 / only 8, 15, 22')
R = raw('01550'); T = daily('01550'); BM = {}
for day in T:
    y = int(day[:4])
    if not 1971 <= y <= 1976: continue
    f = fits(R, T, day)
    if None in f: continue
    e = BM.setdefault((y, int(day[4:6])), [0, 0, 0]); e[0] += 1; e[1] += f[1] and not f[2]; e[2] += f[2] and not f[1]
for y in range(1971, 1977): print('   %d: %s' % (y, ' '.join('%d:%d/%d/%d' % ((m,) + tuple(BM[(y, m)])) for m in range(1, 13))))
G_LATE = sorted(k for k, e in BM.items() if e[2] >= 20 and e[2] >= 3 * e[1]); inside = [(y, m) for y in range(1972, 1976) for m in range(1, 13) if (y, m) not in G_LATE]
print('   LATE months (20 days or more, three to one): %d, from %d-%02d to %d-%02d; months of 1972 to 1975 that are not: %s' % (len(G_LATE), G_LATE[0][0], G_LATE[0][1], G_LATE[-1][0], G_LATE[-1][1], ' '.join('%d-%02d (%d/%d/%d)' % (k + tuple(BM[k])) for k in inside) or 'none'))
print('FIG g_late_months %d %d-%02d %d-%02d' % (len(G_LATE), G_LATE[0][0], G_LATE[0][1], G_LATE[-1][0], G_LATE[-1][1])); print('FIG g_not_late %s' % (' '.join('%d-%02d:%d/%d/%d' % (k + tuple(BM[k])) for k in inside) or 'none'))
print('(2) the Hohenpeissenberg, day by day: E = only 6, 13, 20; T = only 7, 14, 21; L = only 8, 15, 22; . = none or more than one')
RH = raw('02290'); TH = daily('02290')
def mark(day):
    f = fits(RH, TH, day)
    if None in f: return '?'
    return 'E' if f[0] and not f[1] and not f[2] else 'T' if f[1] and not f[0] and not f[2] else 'L' if f[2] and not f[0] and not f[1] else '.'
def run(a, b):
    d = datetime.date(*a); out = []
    while d <= datetime.date(*b): out.append(mark(d.strftime('%Y%m%d'))); d += datetime.timedelta(days=1)
    return ''.join(out)
for a, b in (((1970, 12, 27), (1971, 1, 5)), ((1971, 1, 27), (1971, 2, 5)), ((1971, 2, 24), (1971, 3, 5)), ((1971, 8, 27), (1971, 9, 5)), ((1972, 2, 25), (1972, 3, 5)), ((1972, 12, 27), (1973, 1, 5)), ((1973, 2, 22), (1973, 3, 3)), ((1973, 12, 27), (1974, 1, 5)), ((1974, 1, 27), (1974, 2, 5))):
    print('   %04d-%02d-%02d to %04d-%02d-%02d: %s' % (a + b + (run(a, b),)))
feb = run((1973, 2, 26), (1973, 2, 28)); print('FIG h_feb_1973 %s' % feb)
EDAYS = set(); d = datetime.date(1950, 1, 1)
H_EARLY = [(1971, 1)] + [(1971, m) for m in range(3, 9)] + [(1972, m) for m in range(3, 13)] + [(1974, 1)]
n_e = {k: [0, 0] for k in H_EARLY}
for day in TH:
    k = (int(day[:4]), int(day[4:6]))
    if k in n_e:
        f = fits(RH, TH, day)
        if None not in f: n_e[k][0] += 1; n_e[k][1] += f[0] and not f[1]
print('   the 18 months: days tried %d, of them only 6, 13, 20: %d' % (sum(v[0] for v in n_e.values()), sum(v[1] for v in n_e.values()))); print('FIG h_early_days %d %d' % (sum(v[0] for v in n_e.values()), sum(v[1] for v in n_e.values())))
S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ('05792', '01550', '03730', '02559', '02290', '05467')}; W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
print('(3) THE SUN: the Hohenpeissenberg, May to August, mean temperature by hour of the day as stamped: the hour of the lowest and of the highest')
for y in range(1968, 1976):
    acc = [[0.0, 0] for _ in range(24)]
    for h, t in S['02290'].items():
        yy, m, d_, hr = when(h)
        if yy == y and 5 <= m <= 8: acc[hr][0] += t; acc[hr][1] += 1
    mean = [a[0] / a[1] for a in acc]; lo = min(range(24), key=lambda i: mean[i]); hi = max(range(24), key=lambda i: mean[i])
    print('   %d: lowest at %d, highest at %d' % (y, lo, hi)); print('FIG sun_%d %d %d' % (y, lo, hi))
print('(3b) THE SUN, finer: a month\'s course of the day by stamp (its mean taken off) laid on the same calendar month\'s course over 1961 to 1969 and 1975 to 1985; the shift in hours (negative: earlier by the stamps) at which the two agree best, the size left free')
def course(test):
    acc = [[0.0, 0] for _ in range(24)]
    for h, t in S['02290'].items():
        y, m, d_, hr = when(h)
        if test(y, m): acc[hr][0] += t; acc[hr][1] += 1
    if min(a_[1] for a_ in acc) == 0: return None
    c = [a_[0] / a_[1] for a_ in acc]; mu = sum(c) / 24; return [x - mu for x in c]
def shift_of(c, ref):
    best = None
    for i in range(-60, 61):
        s_ = i / 20.0; r_ = []
        for h in range(24):
            x = (h - s_) % 24; j = int(x); f = x - j; r_.append(ref[j] * (1 - f) + ref[(j + 1) % 24] * f)
        num = sum(c[h] * r_[h] for h in range(24)); den = sum(v * v for v in r_); a_ = num / den; res = sum((c[h] - a_ * r_[h]) ** 2 for h in range(24))
        if best is None or res < best[0]: best = (res, s_)
    return best[1]
REF = {m: course(lambda y, mm, m=m: mm == m and (1961 <= y <= 1969 or 1975 <= y <= 1985)) for m in range(1, 13)}
sh = {(y, m): shift_of(course(lambda yy, mm, y=y, m=m: yy == y and mm == m), REF[m]) for y in range(1970, 1975) for m in range(1, 13)}
HE_ = set([(1971, 1)] + [(1971, m) for m in range(3, 9)] + [(1972, m) for m in range(3, 13)] + [(1974, 1)]); long_ = sorted(k for k in HE_ if k not in ((1971, 1), (1974, 1))); rest = sorted(k for k in sh if k not in HE_)
for y in range(1970, 1975): print('   %d: %s' % (y, ' '.join('%d:%+.2f%s' % (m, sh[(y, m)], '*' if (y, m) in HE_ else '') for m in range(1, 13))))
v = sorted(sh[k] for k in long_); w = sorted(sh[k] for k in rest)
print('   the 16 months of the two long stretches: %+.2f to %+.2f, the middle one %+.2f; the two single Januaries: %+.2f and %+.2f; the other %d months of 1970 to 1974: %+.2f to %+.2f, the middle one %+.2f; of them at -0.7 or beyond: %s' % (v[0], v[-1], (v[7] + v[8]) / 2, sh[(1971, 1)], sh[(1974, 1)], len(w), w[0], w[-1], w[len(w) // 2], ' '.join('%d-%02d (%+.2f)' % (k + (sh[k],)) for k in rest if sh[k] <= -0.7) or 'none'))
print('FIG sun_long %.2f %.2f %.2f' % (v[0], v[-1], (v[7] + v[8]) / 2)); print('FIG sun_januaries %.2f %.2f' % (sh[(1971, 1)], sh[(1974, 1)])); print('FIG sun_rest %d %.2f %.2f %.2f %s' % (len(w), w[0], w[-1], w[len(w) // 2], ','.join('%d-%02d' % k for k in rest if sh[k] <= -0.7) or 'none'))
print('(4) THE PAIRS, each stretch by itself: the k (hours) at which the Hohenpeissenberg\'s changes agree best with another station\'s changes k hours later')
def anomalies(X):
    tot = {}; cnt = {}
    for h, t in X.items():
        y, m, d_, hr = when(h); k = (y, m, hr); tot[k] = tot.get(k, 0.0) + t; cnt[k] = cnt.get(k, 0) + 1
    return {h: t - tot[when(h)[:2] + (when(h)[3],)] / cnt[when(h)[:2] + (when(h)[3],)] for h, t in X.items()}
def changes(sid): return anomalies({h: S[sid][h + 1] - S[sid][h] for h in S[sid] if h + 1 in S[sid] and 1969 <= when(h)[0] <= 1975})
dH = changes('02290')
GROUPS = [('March to August 1971', lambda y, m: y == 1971 and 3 <= m <= 8, 'a71'), ('March to August 1970 and 1973', lambda y, m: y in (1970, 1973) and 3 <= m <= 8, 'a_other'),
          ('March to December 1972', lambda y, m: y == 1972 and m >= 3, 'b72'), ('March to December 1970 and 1973', lambda y, m: y in (1970, 1973) and m >= 3, 'b_other'),
          ('January 1971 and January 1974', lambda y, m: (y, m) in ((1971, 1), (1974, 1)), 'jan'), ('January 1970, 1972, 1973, 1975', lambda y, m: m == 1 and y in (1970, 1972, 1973, 1975), 'jan_other')]
for other, oname in (('02559', 'Kempten'), ('03730', 'Oberstdorf'), ('05467', 'Wendelstein'), ('05792', 'Zugspitze')):
    dO = changes(other); row = []
    for gname, test, key in GROUPS:
        acc = {}
        for h, x in dH.items():
            y, m, d_, hr = when(h)
            if not test(y, m): continue
            for k in range(-4, 5):
                z = dO.get(h + k)
                if z is None: continue
                e = acc.setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); e[0] += 1; e[1] += x; e[2] += z; e[3] += x * x; e[4] += z * z; e[5] += x * z
        r = {k: (e[5] - e[1] * e[2] / e[0]) / (((e[3] - e[1] * e[1] / e[0]) * (e[4] - e[2] * e[2] / e[0])) ** 0.5) for k, e in acc.items()}
        best = max(range(-3, 4), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; top = best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0)
        row.append('%s %+.2f (r %.2f)' % (gname, top, r[best])); print('FIG pair_%s_%s %.4f %.4f' % (other, key, top, r[best]))
    print('   against %-12s %s' % (oname + ':', '; '.join(row)))
print('(5) THE CLOCKS SET BY THE DATA, by months: Garmisch-Partenkirchen\'s late months put back, the Hohenpeissenberg\'s 18 months and 26 to 28 February 1973 put forward')
def shifted(series, test, by):
    out = {}
    for h, a in series.items():
        if test(h): out[h + by] = a
    for h, a in series.items():
        if not test(h) and h not in out: out[h] = a
    return out
GL = set(G_LATE); HE = set(H_EARLY)
G2 = shifted(S['01550'], lambda h: when(h)[:2] in GL, -1); H2 = shifted(S['02290'], lambda h: when(h)[:2] in HE or when(h)[:3] in ((1973, 2, 26), (1973, 2, 27), (1973, 2, 28)), +1)
MOVE = (1967, 12, 28)
def change(G, O, y0, months):
    acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
    for h, a in G.items():
        b = O.get(h)
        if b is None: continue
        y, m, d_, hr = when(h)
        if m not in months: continue
        if y0 <= y and (y, m, d_) < MOVE: e = acc['before'][hr]
        elif (y, m, d_) >= MOVE and y <= 1985: e = acc['after'][hr]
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
            print('      hours %d to %d: by the names %+.2f to %+.2f (mean %+.2f); by the data %+.2f to %+.2f (mean %+.2f); the largest move of an hour %+.2f' % (hours[0], hours[-1], min(a), max(a), sum(a) / len(a), min(b), max(b), sum(b) / len(b), max((b[i] - a[i] for i in range(len(a))), key=abs)))
            print('FIG set_%s_%s_%s %.4f %.4f %.4f %.4f %.4f %.4f %.4f' % (key, se, nm, min(a), max(a), sum(a) / len(a), min(b), max(b), sum(b) / len(b), max((b[i] - a[i] for i in range(len(a))), key=abs)))
def ratio(top, foot, y0):
    Y = {}
    for h, a in top.items():
        b = foot.get(h)
        if b is None: continue
        y = when(h)[0]; e = Y.setdefault(y, [0, 0]); e[0] += 1; e[1] += a > b
    sh = {y: 100.0 * e[1] / e[0] for y, e in Y.items() if e[0] >= 8000}; b_ = [sh[y] for y in range(y0, 1968) if y in sh]; a_ = [sh[y] for y in range(1968, 1986) if y in sh]
    return sum(b_) / len(b_), sum(a_) / len(a_), (sum(a_) / len(a_)) / (sum(b_) / len(b_))
for key, top, foot0, foot1, y0, words in (('p3', '05792', S['02290'], H2, 1950, 'the Zugspitze over the Hohenpeissenberg'), ('p4', '05467', S['01550'], G2, 1964, 'the Wendelstein over Garmisch-Partenkirchen'), ('p0', '05792', S['01550'], G2, 1950, 'the Zugspitze over Garmisch-Partenkirchen')):
    r0 = ratio(S[top], foot0, y0); r1 = ratio(S[top], foot1, y0)
    print('   %s: by the names %.3f and %.3f, ratio %.3f; by the data %.3f and %.3f, ratio %.3f' % ((words,) + r0 + r1)); print('FIG ratio_%s %.4f %.4f %.4f %.4f %.4f %.4f' % ((key,) + r0 + r1))
