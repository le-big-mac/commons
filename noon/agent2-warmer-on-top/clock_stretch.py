"""clock_stretch.py -- the pairs' clocks, summed up for the write-up (a look on no sheet).  As clock_pairs.py: each station's hour-to-hour
changes, less the mean of those changes for the month, hour of the day and year; the correlation of the summit's change with the foot's change k hours
later, k = -3..3; the place of the largest by a parabola through three.  Here for two kinds of hours of each pair: those on days for which
the service's files name DIFFERENT clocks for the two stations, and all others.  Also each stretch of such days on its own."""
import datetime, glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; PAIRS = [('Z', '05792', '01550'), ('F', '01346', '01443'), ('B', '00722', '05490')]
def clocks_on(spans, day): return frozenset(c for a, b, c in spans if a <= day <= b)
def top(s, shift=0):
    # shift=1: the same hours with the foot's stamps read one hour earlier against the summit's, which on the days of different names is the two stations AS WRITTEN
    r = {}
    for k in range(-3, 4):
        n, sx, sy, sxx, syy, sxy = s[k + shift]; r[k] = (sxy - sx * sy / n) / (((sxx - sx * sx / n) * (syy - sy * sy / n)) ** 0.5)
    best = max(range(-2, 3), key=lambda k: r[k]); den = r[best - 1] - 2 * r[best] + r[best + 1]; return best + (0.5 * (r[best - 1] - r[best + 1]) / den if den else 0.0), r[best], s[0][0]
for key, a, b in PAIRS:
    A, CA = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, CB = dwd.series(glob.glob(D + b + '/*.zip')[0]); SA = CA['spans']; SB = CB['spans']; W = {}
    def when(h):
        v = W.get(h)
        if v is None: v = W[h] = dwd.when(h)
        return v
    d0 = max(min(s[0] for s in SA), min(s[0] for s in SB)); day = datetime.date(int(d0[:4]), int(d0[5:7]), int(d0[8:10])); which = {}; stretches = []
    while str(day) <= '2025-12-31':
        ca = clocks_on(SA, str(day)); cb = clocks_on(SB, str(day))
        if ca and cb and (ca != cb or len(ca) > 1):
            if stretches and stretches[-1][1] == day - datetime.timedelta(days=1): stretches[-1][1] = day
            else: stretches.append([day, day])
            which[str(day)] = len(stretches) - 1
        day += datetime.timedelta(days=1)
    def anomalies(S):
        tot = {}; cnt = {}
        for h, t in S.items():
            y, m, d, hr = when(h); k = (y, m, hr); tot[k] = tot.get(k, 0.0) + t; cnt[k] = cnt.get(k, 0) + 1
        return {h: t - tot[when(h)[:2] + (when(h)[3],)] / cnt[when(h)[:2] + (when(h)[3],)] for h, t in S.items()}
    dA = anomalies({h: A[h + 1] - A[h] for h in A if h + 1 in A}); dB = anomalies({h: B[h + 1] - B[h] for h in B if h + 1 in B}); acc = {}          # the change first, its mean for month, hour and year after (the other order leaves a step at each month's first hour: the checker's find)
    for h, x in dA.items():
        y, m, d, hr = when(h)
        if y > 2025: continue
        i = which.get('%04d-%02d-%02d' % (y, m, d)); groups = ['other'] if i is None else ['different', 's%d' % i]
        if i is None and 1988 <= y <= 2002: groups.append('other_1988_2002')
        for k in range(-4, 5):
            v = dB.get(h + k)
            if v is None: continue
            for g in groups: s = acc.setdefault(g, {}).setdefault(k, [0, 0.0, 0.0, 0.0, 0.0, 0.0]); s[0] += 1; s[1] += x; s[2] += v; s[3] += x * x; s[4] += v * v; s[5] += x * v
    print('%s:' % key)
    for g, words in (('different', 'hours on days of different named clocks'), ('other', 'all other hours'), ('other_1988_2002', 'the other hours of 1988 to 2002')):
        t, r, n = top(acc[g]); print('   %s: %d hours; the changes agree best %+.2f hours apart (correlation there %.2f)' % (words, n, t, r)); print('FIG %s_top_%s %+.2f' % (key, g, t)); print('FIG %s_top_%s_n %d' % (key, g, n))
        if g == 'different': t2, r2, n2 = top(acc[g], 1); print('      the same hours with both stations\' stamps AS WRITTEN: %+.2f hours apart (correlation there %.2f)' % (t2, r2)); print('FIG %s_top_different_as_written %+.2f' % (key, t2))
    for i, (x, y) in enumerate(stretches):
        s = acc.get('s%d' % i)
        if s and min(s.get(k, [0])[0] for k in range(-4, 5)) >= 300: t, r, n = top(s); print('   %s to %s: %d hours; %+.2f hours apart (%.2f)' % (x, y, n, t, r))
        else: print('   %s to %s: too few hours' % (x, y))
