"""score3.py [count|ruler] -- the scorer of the third sheet, expectations-3.md ("Warmer on top": do the clocks of the four further stations run an
hour late in some years, and does it move the figures of the addition?).
THE INSTRUMENT (the released piece's, ../fourth.py part 1, unchanged): the service's daily archive says how a day's mean was made until 31 March
2001, from three readings a day: TMK = (TT1 + TT2 + 2 TT3) / 4.  For a station and a day with a daily mean and an hourly value at each of the
stamps 7, 14, 21, 8, 15 and 22 AS WRITTEN: the day FITS ON TIME if (X7 + X14 + 2 X21) / 4 is the daily mean to within 0.051 degrees and
(X8 + X15 + 2 X22) / 4 is not; it FITS LATE if the second is and the first is not.  A YEAR is LATE if more than 100 of its days fit late and more
than three times as many as fit on time; ON TIME if more than 100 fit on time and more than three times as many as fit late; else UNSETTLED.
THE EFFECT: Garmisch-Partenkirchen's temperature less another station's, hour by hour, on average at each hour of the day over December to
February, before the move (from the station's first year below to 27 December 1967) and after it (28 December 1967 to 1985); the CHANGE is after
less before; its mean over the hours 0 to 8 and over the hours 12 to 17.  Once by the clocks' names (as released, ../dwd.py), once with every
stamp of a LATE year put back by one hour (Garmisch-Partenkirchen's 1972 to 1975, as released, and the other station's late years by this sheet).
A line on a station is VOID if fewer than ten years of its window have 300 days or more that can be tried.
count: the days that can be tried, by station and year; no temperature is printed, nor anything reckoned from one.
ruler: the judge on three made-up worlds."""
import glob, sys, zipfile
ST = [('Oberstdorf', '03730', 1950), ('Kempten', '02559', 1955), ('Hohenpeissenberg', '02290', 1950), ('Wendelstein', '05467', 1964)]
LOWER = ['03730', '02559', '02290']          # the three stations that Garmisch-Partenkirchen is held against
ODDS = [0.60, 0.35, 0.30, 0.35, 0.70, 0.70, 0.75, 0.85]
G_LATE = (1972, 1973, 1974, 1975)
def year_kind(n, on, late):
    if late > 100 and late > 3 * on: return 'LATE'
    if on > 100 and on > 3 * late: return 'ON TIME'
    return 'UNSETTLED'
def judge(BY, EFFECT):
    """BY: {sid: {year: (days tried, days that fit on time only, days that fit late only)}}; EFFECT: {sid: (night by the names, night put back,
    afternoon by the names, afternoon put back)}.  Returns the lines' verdicts and words."""
    kinds = {sid: {y: year_kind(*v) for y, v in BY[sid].items() if v[0] >= 300} for name, sid, y0 in ST}; out = []
    void = {sid: len(kinds[sid]) < 10 for name, sid, y0 in ST}
    late = {sid: sorted(y for y, k in kinds[sid].items() if k == 'LATE') for name, sid, y0 in ST}
    for i, (name, sid, y0) in enumerate(ST):
        out.append(('VOID' if void[sid] else 'HELD' if late[sid] else 'FAILED', '%s: late years %s (of %d years that can be tried)' % (name, ' '.join(map(str, late[sid])) or 'none', len(kinds[sid]))))
    s7 = sorted(set(y for sid in late for y in late[sid] if 1970 <= y <= 1978))
    out.append(('VOID' if all(void.values()) else 'HELD' if s7 else 'FAILED', 'late years of the four among 1970 to 1978: %s' % (' '.join(map(str, s7)) or 'none')))
    shares = {sid: (sum(1 for k in kinds[sid].values() if k == 'ON TIME'), len(kinds[sid])) for name, sid, y0 in ST}
    out.append(('VOID' if any(void.values()) else 'HELD' if all(3 * a >= 2 * b for a, b in shares.values()) else 'FAILED', 'years on time, of the years that can be tried: ' + '; '.join('%s %d of %d' % (name, shares[sid][0], shares[sid][1]) for name, sid, y0 in ST)))
    da = {sid: EFFECT[sid][3] - EFFECT[sid][2] for sid in LOWER}; dn = {sid: EFFECT[sid][1] - EFFECT[sid][0] for sid in LOWER}; vv = any(void[sid] for sid in LOWER)
    out.append(('VOID' if vv else 'HELD' if all(abs(x) < 0.2 for x in da.values()) else 'FAILED', 'winter afternoons (hours 12 to 17), the change by the names and with late stamps put back: ' + '; '.join('%+.3f and %+.3f' % (EFFECT[sid][2], EFFECT[sid][3]) for sid in LOWER)))
    out.append(('VOID' if vv else 'HELD' if all(abs(x) < 0.05 for x in dn.values()) else 'FAILED', 'winter nights and early mornings (hours 0 to 8), the change by the names and with late stamps put back: ' + '; '.join('%+.3f and %+.3f' % (EFFECT[sid][0], EFFECT[sid][1]) for sid in LOWER)))
    return out, late
def report(out):
    for i, (v, words) in enumerate(out): print('LINE %d (odds %.2f): %s | %s' % (i + 1, ODDS[i], v, words))
    live = [(ODDS[i], v) for i, (v, w) in enumerate(out) if v != 'VOID']; n = len(live); held = sum(1 for o, v in live if v == 'HELD')
    print('TALLY: %d lines; %d held, %d failed, %d void' % (len(out), held, n - held, len(out) - n))
    if n:
        br = sum((o - (v == 'HELD')) ** 2 for o, v in live) / n; mo = sum(o for o, v in live) / n
        print('BRIER over the %d that are not void: mine %.3f; flat one half %.3f; flat at the mean of my odds on them (%.2f) %.3f' % (n, br, 0.25, mo, sum((mo - (v == 'HELD')) ** 2 for o, v in live) / n))
mode = sys.argv[1] if len(sys.argv) > 1 else 'score'
if mode == 'ruler':
    yrs = range(1950, 1986)
    def world(late_years, unsettled=(), few=None, eff=(0.0, 0.0)):
        BY = {}
        for name, sid, y0 in ST:
            BY[sid] = {}
            for y in yrs:
                if y < y0: continue
                if few == sid and y > y0 + 5: continue
                BY[sid][y] = (360, 5, 340) if y in late_years.get(sid, ()) else (360, 120, 110) if (sid, y) in unsettled else (360, 340, 5)
        return BY, {sid: (-1.70, -1.70 + eff[0], -1.00, -1.00 + eff[1]) for sid in LOWER}
    print('world A (no station has a late year; nothing moves): lines 1 to 5 should FAIL, 6 to 8 HOLD'); report(judge(*world({}))[0])
    print('world B (all four late in 1972 to 1975; the afternoons move by 0.3, the nights by 0.1): lines 1 to 6 should HOLD, 7 and 8 FAIL'); report(judge(*world({sid: G_LATE for n_, sid, y_ in ST}, eff=(0.1, 0.3)))[0])
    print('world C (Kempten late in 1960 only; Oberstdorf unsettled in half its years; the Wendelstein has six years): line 2 HELD, 1 and 3 FAILED, 4 VOID, 5 FAILED, 6 VOID, 7 and 8 HELD')
    report(judge(*world({'02559': (1960,)}, unsettled=[('03730', y) for y in yrs if y % 2], few='05467'))[0]); sys.exit(0)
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
BY = {}
for name, sid, y0 in ST:
    R = raw(sid); T = daily(sid); BY[sid] = {}
    for day, tm in T.items():
        y = int(day[:4])
        if not y0 <= y <= 1985: continue
        v = [R.get((day, h)) for h in (7, 14, 21, 8, 15, 22)]
        if None in v: continue
        f0 = abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051; f1 = abs((v[3] + v[4] + 2 * v[5]) / 4.0 - tm) <= 0.051
        e = BY[sid].setdefault(y, [0, 0, 0]); e[0] += 1
        if mode != 'count': e[1] += f0 and not f1; e[2] += f1 and not f0
if mode == 'count':
    for name, sid, y0 in ST:
        ys = sorted(BY[sid]); print('%s: years from %d to 1985 with days that can be tried: %d; with 300 or more: %d; days by year: %s' % (name, y0, len(ys), sum(1 for y in ys if BY[sid][y][0] >= 300), ' '.join('%d:%d' % (y % 100, BY[sid][y][0]) for y in ys)))
    sys.exit(0)
for name, sid, y0 in ST:
    print('%s, by year: days tried / fit on time only / fit late only: %s' % (name, ' '.join('%d:%d/%d/%d' % ((y % 100,) + tuple(BY[sid][y])) for y in sorted(BY[sid]))))
out0, late = judge(BY, {sid: (0, 0, 0, 0) for sid in LOWER})          # the late years first; the effect needs them
S = {sid: dwd.series(glob.glob(D + sid + '/*.zip')[0])[0] for sid in ['01550'] + LOWER}; W = {}
def when(h):
    v = W.get(h)
    if v is None: v = W[h] = dwd.when(h)
    return v
def put_back(series, years):
    out = {}
    for h, a in series.items():
        if when(h)[0] in years: out[h - 1] = a
    for h, a in series.items():
        if when(h)[0] not in years and h not in out: out[h] = a
    return out
MOVE = (1967, 12, 28)
def change(G, O, y0):
    acc = {'before': [[0.0, 0] for _ in range(24)], 'after': [[0.0, 0] for _ in range(24)]}
    for h, a in G.items():
        b = O.get(h)
        if b is None: continue
        y, m, d, hr = when(h)
        if m not in (12, 1, 2): continue
        if y0 <= y and (y, m, d) < MOVE: e = acc['before'][hr]
        elif (y, m, d) >= MOVE and y <= 1985: e = acc['after'][hr]
        else: continue
        e[0] += round(a - b, 1); e[1] += 1
    ch = [acc['after'][i][0] / acc['after'][i][1] - acc['before'][i][0] / acc['before'][i][1] for i in range(24)]
    return sum(ch[0:9]) / 9, sum(ch[12:18]) / 6
EFFECT = {}; G2 = put_back(S['01550'], set(G_LATE))
for name, sid, y0 in ST[:3]:
    n0, a0 = change(S['01550'], S[sid], y0); n1, a1 = change(G2, put_back(S[sid], set(late[sid])), y0); EFFECT[sid] = (n0, n1, a0, a1)
    print('Garmisch-Partenkirchen less %s, December to February, the change with the move: hours 0 to 8 %+.4f by the names, %+.4f with late stamps put back; hours 12 to 17 %+.4f and %+.4f' % (name, n0, n1, a0, a1))
report(judge(BY, EFFECT)[0])
