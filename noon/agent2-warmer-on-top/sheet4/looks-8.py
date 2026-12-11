"""looks-8.py -- what the checker's fifth look found, run again by a program of my own (on no sheet; after the score and after its report).
 (1) What Freiburg's eight further late months do to the count: the Feldberg over Freiburg, 1950 to 2025, clocks by the files' names, with
     Freiburg's stamps put back one hour (A) in its named late stretch, 30 January 1970 to 29 December 1975, as the released count "as
     written" has it, and (B) also in the eight months; the share of all hours and the largest change in any of the 288 squares.
 (2) THE SUN at Freiburg: a month's course of the day by stamp (its mean taken off) laid on the same calendar month's course over 1958 to
     1967 and 1977 to 1986 (the eight months and February 1956's year left out of that course); the shift in hours (positive: later by the
     stamps) for the eight months, for the months beside them, for the 71 months of the named stretch, and for March to June 1968 and
     April to June 1976, where the checker finds late stamps that the three readings do not show.
 (3) THE PAIR on the Feldberg, 1954 to 1967: the Feldberg's hour-to-hour changes against Freiburg's k hours later; the k of best agreement
     in the Feldberg's months that are late by the looser rule of looks-7, in those that are on time by it (10 on-time-only days or more
     and three times as many as early-only and late-only days together), and in the months that are neither; and the same for 1979 to
     1986.  (Freiburg's own late month of those years, February 1956, left out.)"""
import glob, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 2)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'
F, _ = dwd.series(glob.glob(D + '01346/*.zip')[0]); R, _ = dwd.series(glob.glob(D + '01443/*.zip')[0]); W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
EIGHT = [(1956, 2), (1968, 6), (1968, 12), (1969, 1), (1969, 2), (1969, 12), (1976, 2), (1976, 3)]; E8 = set(EIGHT)
def named(h): y, m, d, hr = when(h); return (1970, 1, 30) <= (y, m, d) <= (1975, 12, 29)
def shifted(test):
    out = {}
    for h, a in R.items():
        if test(h): out[h - 1] = a
    for h, a in R.items():
        if not test(h) and h not in out: out[h] = a
    return out
def count(RR):
    g = [[[0, 0] for _ in range(24)] for _ in range(12)]
    for h, a in F.items():
        b = RR.get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if y > 2025: continue
        e = g[m - 1][hr]; e[1] += 1; e[0] += a > b
    return g
print('(1) the Feldberg over Freiburg, 1950 to 2025')
A = count(shifted(named)); B = count(shifted(lambda h: named(h) or when(h)[:2] in E8)); N0 = count(R)
def share(g): k = sum(c[0] for r in g for c in r); n = sum(c[1] for r in g for c in r); return k, n, 100.0 * k / n
for name, g in (('by the names', N0), ('(A) the named stretch put back', A), ('(B) and the eight months', B)): print('   %-34s %d of %d hours, %.4f of 100' % ((name,) + share(g)))
d = max(((abs(100.0 * B[m][h][0] / B[m][h][1] - 100.0 * A[m][h][0] / A[m][h][1]), m + 1, h) for m in range(12) for h in range(24)))
print('   the largest change of a square from (A) to (B): %.2f points of 100 (month %d, hour %d)' % d); print('FIG eight_share %.4f %.4f %.4f' % (share(N0)[2], share(A)[2], share(B)[2])); print('FIG eight_square %.4f %d %d' % d)
hrs = sum(1 for h in R if when(h)[:2] in E8 and h in F); alln = share(N0)[1]; print('   hours of the pair in the eight months: %d of %d (%.2f of 100)' % (hrs, alln, 100.0 * hrs / alln)); print('FIG eight_hours %d %d %.4f' % (hrs, alln, 100.0 * hrs / alln))
print('(2) THE SUN at Freiburg: the shift in hours (positive: later by the stamps)')
def course(S, test):
    acc = [[0.0, 0] for _ in range(24)]
    for h, t in S.items():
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
REF = {m: course(R, lambda y, mm, m=m: mm == m and (1958 <= y <= 1967 or 1977 <= y <= 1986)) for m in range(1, 13)}
def sh(y, m): return shift_of(course(R, lambda yy, mm: yy == y and mm == m), REF[m])
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
v8 = [sh(*k) for k in EIGHT]; print('   the eight months: ' + '; '.join('%s %d %+.2f' % (MON[m - 1], y, x) for (y, m), x in zip(EIGHT, v8)))
beside = [(1956, 1), (1956, 3), (1968, 5), (1968, 7), (1968, 11), (1969, 3), (1969, 11), (1970, 1), (1976, 1)]; vb = [sh(*k) for k in beside]
print('   the months beside them: ' + '; '.join('%s %d %+.2f' % (MON[m - 1], y, x) for (y, m), x in zip(beside, vb)))
st = [(y, m) for y in range(1970, 1976) for m in range(1, 13) if (y, m) >= (1970, 2)]; vs = sorted(sh(*k) for k in st)
print('   the %d months of February 1970 to December 1975: %+.2f to %+.2f, the middle one %+.2f' % (len(vs), vs[0], vs[-1], vs[len(vs) // 2]))
hid = [(1968, 3), (1968, 4), (1976, 4), (1976, 5), (1976, 6)]; vh = [sh(*k) for k in hid]; print('   months that the readings do not show as late: ' + '; '.join('%s %d %+.2f' % (MON[m - 1], y, x) for (y, m), x in zip(hid, vh)))
after = [(1976, m) for m in range(7, 13)] + [(1977, m) for m in range(1, 7)]; va = sorted(sh(*k) for k in after); print('   July 1976 to June 1977, for comparison: %+.2f to %+.2f, the middle one %+.2f' % (va[0], va[-1], va[len(va) // 2]))
print('FIG sun_eight %s' % ' '.join('%.2f' % x for x in v8)); print('FIG sun_beside %s' % ' '.join('%.2f' % x for x in vb)); print('FIG sun_stretch %d %.2f %.2f %.2f' % (len(vs), vs[0], vs[-1], vs[len(vs) // 2])); print('FIG sun_hidden %s' % ' '.join('%.2f' % x for x in vh)); print('FIG sun_after %.2f %.2f %.2f' % (va[0], va[-1], va[len(va) // 2]))
print('(3) THE PAIR on the Feldberg: the k (hours) at which the Feldberg\'s hour-to-hour changes agree best with Freiburg\'s changes k hours later (negative: Freiburg the earlier, as when the Feldberg\'s stamps run late)')
def raw(sid):
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); out = {}
    for line in z.read(next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_'))).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        dd = p[1].strip(); t = float(p[3])
        if t > -990: out[(dd[:8], int(dd[8:10]))] = t
    return out
def daily(sid):
    z = zipfile.ZipFile(glob.glob(DD + sid + '/*.zip')[0]); lines = z.read(next(n for n in z.namelist() if n.startswith('produkt_klima_tag_'))).decode('latin-1').split('\n'); head = [x.strip() for x in lines[0].split(';')]; i = head.index('TMK'); out = {}
    for line in lines[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) > i and float(p[i]) > -990: out[p[1][:8]] = float(p[i])
    return out
RF = raw('01346'); TF = daily('01346'); BM = {}
for day, tm in TF.items():
    y = int(day[:4])
    if not 1954 <= y <= 1986: continue
    f = []
    for k in (-1, 0, 1):
        v = [RF.get((day, h + k)) for h in (7, 14, 21)]
        f.append(None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051)
    if None in f: continue
    e = BM.setdefault((y, int(day[4:6])), [0, 0, 0, 0]); e[0] += 1; e[1] += f[0] and not f[1] and not f[2]; e[2] += f[1] and not f[0] and not f[2]; e[3] += f[2] and not f[0] and not f[1]
def kind(v): return 'late' if v[3] >= 10 and v[3] >= 3 * v[2] else 'on time' if v[2] >= 10 and v[2] >= 3 * (v[1] + v[3]) else 'neither'
KIND = {k: kind(v) for k, v in BM.items() if v[0] >= 25}
def anomalies(X):
    tot = {}; cnt = {}
    for h, t in X.items():
        y, m, d_, hr = when(h); k = (y, m, hr); tot[k] = tot.get(k, 0.0) + t; cnt[k] = cnt.get(k, 0) + 1
    return {h: t - tot[when(h)[:2] + (when(h)[3],)] / cnt[when(h)[:2] + (when(h)[3],)] for h, t in X.items()}
dF = anomalies({h: F[h + 1] - F[h] for h in F if h + 1 in F and 1954 <= when(h)[0] <= 1986}); dR = anomalies({h: R[h + 1] - R[h] for h in R if h + 1 in R and 1954 <= when(h)[0] <= 1986})
for y0, y1, key in ((1954, 1967, 'a'), (1979, 1986, 'b')):
    for kd in ('late', 'on time', 'neither'):
        ms = [k for k, q in KIND.items() if q == kd and y0 <= k[0] <= y1 and k != (1956, 2)]; S_ = set(ms); acc = {}
        for h, x in dF.items():
            if when(h)[:2] not in S_: continue
            for k in range(-4, 5):
                z = dR.get(h + k)
                if z is None: continue
                e = acc.setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); e[0] += 1; e[1] += x; e[2] += z; e[3] += x * x; e[4] += z * z; e[5] += x * z
        if not acc or acc[0][0] < 2000: print('   %d to %d, months that are %s: %d (too few hours)' % (y0, y1, kd, len(ms))); print('FIG pair_%s_%s none %d' % (key, kd.replace(' ', '_'), len(ms))); continue
        r = {k: (e[5] - e[1] * e[2] / e[0]) / (((e[3] - e[1] * e[1] / e[0]) * (e[4] - e[2] * e[2] / e[0])) ** 0.5) for k, e in acc.items()}
        best = max(range(-3, 4), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; top = best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0)
        print('   %d to %d, months that are %s: %d months; best agreement at %+.2f hours (r %.2f)' % (y0, y1, kd, len(ms), top, r[best])); print('FIG pair_%s_%s %.4f %d' % (key, kd.replace(' ', '_'), top, len(ms)))
