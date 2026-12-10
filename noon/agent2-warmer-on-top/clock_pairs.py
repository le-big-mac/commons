"""clock_pairs.py -- do the two stations of a pair keep the same clock?  (a look on no sheet)
For each pair and each year: the hour-to-hour changes of each station's temperature, after taking away that station's mean for the month and hour
of the day in that year; the correlation of the summit's changes with the foot's changes k hours later, k = -3..3; the k at which it is largest,
and the place of the top by a parabola through the three values round it.  If one station's clock were an hour off in a span, the top would
move by one hour there and back.  Printed: one mark a year for the best k ('.' 0, '+' +1, '-' -1, '#' other, '_' too few hours), then the place
of the top by year, then its mean over each of the stretches cut at the service's dates of a change of clock at either station."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; PAIRS = [('Z', '05792', '01550'), ('F', '01346', '01443'), ('B', '00722', '05490')]
only = sys.argv[1] if len(sys.argv) > 1 else 'all'                                   # 'all' or 'winter' (November to February)
for key, a, b in PAIRS:
    A, CA = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, CB = dwd.series(glob.glob(D + b + '/*.zip')[0])
    def anomalies(S):
        tot = {}; cnt = {}
        for h, t in S.items():
            y, m, d, hr = dwd.when(h); k = (y, m, hr); tot[k] = tot.get(k, 0.0) + t; cnt[k] = cnt.get(k, 0) + 1
        out = {}
        for h, t in S.items():
            y, m, d, hr = dwd.when(h); k = (y, m, hr); out[h] = t - tot[k] / cnt[k]
        return out
    dA = anomalies({h: A[h + 1] - A[h] for h in A if h + 1 in A}); dB = anomalies({h: B[h + 1] - B[h] for h in B if h + 1 in B})          # the change first, its mean after (the other order leaves a step at each month's first hour: the checker's find)
    acc = {}                                                                          # year -> k -> [n, sx, sy, sxx, syy, sxy]
    for h, x in dA.items():
        y, m, d, hr = dwd.when(h)
        if only == 'winter' and m not in (11, 12, 1, 2): continue
        for k in range(-3, 4):
            v = dB.get(h + k)
            if v is None: continue
            s = acc.setdefault(y, {}).setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); s[0] += 1; s[1] += x; s[2] += v; s[3] += x * x; s[4] += v * v; s[5] += x * v
    marks = ''; tops = {}
    for y in range(1948, 2026):
        if y not in acc or min(acc[y].get(k, [0])[0] for k in range(-3, 4)) < 1000: marks += '_'; continue
        r = {}
        for k in range(-3, 4):
            n, sx, sy, sxx, syy, sxy = acc[y][k]; r[k] = (sxy - sx * sy / n) / (((sxx - sx * sx / n) * (syy - sy * sy / n)) ** 0.5)
        best = max(range(-2, 3), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; top = best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0)
        marks += {0: '.', 1: '+', -1: '-'}.get(best, '#'); tops[y] = (top, r[best])
    print('%s (%s hours)  %s' % (key, only, marks)); print('%s             %s' % (' ' * len(only), ''.join(str(y)[2] if y % 10 == 0 else ' ' for y in range(1948, 2026))))
    print('   place of the top by year (hours; the correlation there): ' + ' '.join('%d:%+.2f(%.2f)' % (y, t, r) for y, (t, r) in sorted(tops.items())))
    q = {}                                                                            # (year, quarter) -> k -> sums, 1988 to 2002, all hours
    for h, x in dA.items():
        y, m, d, hr = dwd.when(h)
        if not 1988 <= y <= 2002: continue
        for k in range(-3, 4):
            v = dB.get(h + k)
            if v is None: continue
            s = q.setdefault((y, (m - 1) // 3 + 1), {}).setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); s[0] += 1; s[1] += x; s[2] += v; s[3] += x * x; s[4] += v * v; s[5] += x * v
    if only == 'all':
        out = []
        for (y, qq), kk in sorted(q.items()):
            if min(kk.get(k, [0])[0] for k in range(-3, 4)) < 500: out.append('%dq%d:__' % (y, qq)); continue
            r = {}
            for k in range(-3, 4):
                n, sx, sy, sxx, syy, sxy = kk[k]; r[k] = (sxy - sx * sy / n) / (((sxx - sx * sx / n) * (syy - sy * sy / n)) ** 0.5)
            best = max(range(-2, 3), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; out.append('%dq%d:%+.1f' % (y, qq, best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0)))
        print('   place of the top by quarter of a year, 1988 to 2002: ' + ' '.join(out))
        print('   the summit\'s spans: ' + '; '.join('%s..%s %s' % s for s in CA['spans'])); print('   the foot\'s spans: ' + '; '.join('%s..%s %s' % s for s in CB['spans']))
    cuts = sorted(set(int(s[0][:4]) for s in CA['spans'] + CB['spans'])); edges = [1948] + [c for c in cuts if 1948 < c <= 2025] + [2026]; out = []
    for e0, e1 in zip(edges, edges[1:]):
        v = [tops[y][0] for y in range(e0 + 1, e1) if y in tops]                      # whole years strictly inside a stretch
        if v: out.append('%d-%d: %+.2f (%d years, from %+.2f to %+.2f)' % (e0 + 1, e1 - 1, sum(v) / len(v), len(v), min(v), max(v)))
    print('   mean place of the top in the whole years between the service\'s dates of a change of clock: ' + '; '.join(out))
