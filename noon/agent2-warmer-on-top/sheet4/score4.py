"""score4.py [count|ruler] -- the scorer of the fourth sheet, expectations-4.md ("Warmer on top": the six stations of the released piece, asked for
EARLY months as well as late ones).
THE INSTRUMENT (sheet3/looks-5.py part 1, its rule made strict as the checker read it): for a station and a day from 1950 to 1986 that has a
daily mean and an hourly value at each of the stamps 6, 13, 20, 7, 14, 21, 8, 15 and 22 as written, three trials: is the daily mean
(Xa + Xb + 2 Xc) / 4 to within 0.051 degrees for the stamps 6/13/20, for 7/14/21, for 8/15/22?  A day is EARLY-ONLY if the first is and
the other two are not; ON-TIME-ONLY and LATE-ONLY likewise.  A MONTH is EARLY if it has 20 or more early-only days and three times as many
as on-time-only days; LATE likewise with late-only days; ON TIME if it has 20 or more on-time-only days and three times as many as early-only
and late-only days together; else UNSETTLED.
NAMED LATE STRETCHES, as the released piece's program has them (../fourth.py, LATE), in whole months: Garmisch-Partenkirchen January 1972 to
December 1975; Freiburg February 1970 to December 1975; the Feldberg January 1952 to December 1953 and January 1973 to April 1978.  Lines 1 to
4 are about the months from 1950 to 1986; line 5 about the Brocken's months of 1991, where the released piece has the readings at 8, 15 and 22
from January to October.  A line on a station is VOID if fewer than 200 of its months from 1950 to 1986 have 25 days or more that can be tried.
count: the months that can be tried, by station; no temperature is printed, nor anything reckoned from one.
ruler: the judge on four made-up worlds."""
import glob, sys, zipfile
ST = [('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')]
def span(a, b): return set((y, m) for y in range(a[0], b[0] + 1) for m in range(1, 13) if a <= (y, m) <= b)
NAMED = {'01550': span((1972, 1), (1975, 12)), '01443': span((1970, 2), (1975, 12)), '01346': span((1952, 1), (1953, 12)) | span((1973, 1), (1978, 4))}
ODDS = [0.30, 0.80, 0.75, 0.60, 0.80]
def month_kind(n, early, on, late):
    if early >= 20 and early >= 3 * on: return 'EARLY'
    if late >= 20 and late >= 3 * on: return 'LATE'
    if on >= 20 and on >= 3 * (early + late): return 'ON TIME'
    return 'UNSETTLED'
def judge(BM):
    """BM: {sid: {(year, month): (days tried, early-only, on-time-only, late-only)}}"""
    kinds = {sid: {k: month_kind(*v) for k, v in BM[sid].items() if v[0] >= 25} for name, sid in ST}; void = {sid: sum(1 for k in kinds[sid] if k[0] <= 1986) < 200 for name, sid in ST}; out = []
    early = {sid: sorted(k for k, x in kinds[sid].items() if x == 'EARLY' and k[0] <= 1986) for name, sid in ST}; late = {sid: sorted(k for k, x in kinds[sid].items() if x == 'LATE' and k[0] <= 1986) for name, sid in ST}
    def months(L): return ' '.join('%d-%02d' % k for k in L) if len(L) <= 12 else '%d months, %d-%02d to %d-%02d' % ((len(L),) + L[0] + L[-1])
    out.append(('VOID' if all(void.values()) else 'HELD' if any(early.values()) else 'FAILED', 'EARLY months: ' + '; '.join('%s %s' % (name, months(early[sid]) or 'none') for name, sid in ST)))
    out.append(('VOID' if void['05792'] else 'HELD' if not early['05792'] and not late['05792'] else 'FAILED', 'the Zugspitze: EARLY %s; LATE %s (of %d months that can be tried)' % (months(early['05792']) or 'none', months(late['05792']) or 'none', sum(1 for k in kinds['05792'] if k[0] <= 1986))))
    stray = {sid: [k for k in late[sid] if k not in NAMED.get(sid, set())] for name, sid in ST}; n_stray = sum(len(v) for v in stray.values())
    out.append(('VOID' if any(void.values()) else 'HELD' if n_stray <= 6 else 'FAILED', 'LATE months outside the named late stretches, 1950 to 1986: %d (%s)' % (n_stray, '; '.join('%s %s' % (name, months(stray[sid])) for name, sid in ST if stray[sid]) or 'none')))
    inside = {sid: [k for k in sorted(NAMED[sid]) if k in kinds[sid] and kinds[sid][k] != 'LATE'] for sid in NAMED}
    out.append(('VOID' if any(void[sid] for sid in NAMED) else 'HELD' if all(len(v) <= 6 for v in inside.values()) else 'FAILED', 'months inside the named late stretches that are not LATE: ' + '; '.join('%s %d (%s)' % (name, len(inside[sid]), months(inside[sid]) or 'none') for name, sid in ST if sid in NAMED)))
    b91 = sorted(k for k, x in kinds['00722'].items() if x == 'LATE' and k[0] == 1991)
    out.append(('VOID' if void['00722'] else 'HELD' if len(b91) >= 8 else 'FAILED', 'the Brocken\'s LATE months of 1991: %d (%s)' % (len(b91), months(b91) or 'none')))
    return out
def report(out):
    for i, (v, words) in enumerate(out): print('LINE %d (odds %.2f): %s | %s' % (i + 1, ODDS[i], v, words))
    live = [(ODDS[i], v) for i, (v, w) in enumerate(out) if v != 'VOID']; n = len(live); held = sum(1 for o, v in live if v == 'HELD')
    print('TALLY: %d lines; %d held, %d failed, %d void' % (len(out), held, n - held, len(out) - n))
    if n:
        br = sum((o - (v == 'HELD')) ** 2 for o, v in live) / n; mo = sum(o for o, v in live) / n
        print('BRIER over the %d that are not void: mine %.3f; flat one half %.3f; flat at the mean of my odds on them (%.2f) %.3f' % (n, br, 0.25, mo, sum((mo - (v == 'HELD')) ** 2 for o, v in live) / n))
mode = sys.argv[1] if len(sys.argv) > 1 else 'score'
if mode == 'ruler':
    def world(early=(), late_extra=(), holes=(), brocken91=10, few=None):
        BM = {}
        for name, sid in ST:
            BM[sid] = {}
            for y in range(1950, 1987):
                if few == sid and y > 1960: continue
                for m in range(1, 13):
                    k = (sid, y, m); v = (30, 0, 27, 0)
                    if (y, m) in NAMED.get(sid, ()) and k not in holes: v = (30, 0, 1, 26)
                    if k in early: v = (30, 25, 1, 0)
                    if k in late_extra: v = (30, 0, 2, 24)
                    BM[sid][(y, m)] = v
            if sid == '00722':
                for m in range(1, 13): BM[sid][(1991, m)] = (30, 0, 1, 26) if m <= brocken91 else (30, 0, 27, 0)
        return BM
    print('world A (no early month; late months only in the named stretches, every one of them; the Brocken late in ten months of 1991): line 1 FAILED, 2 to 5 HELD'); report(judge(world()))
    print('world B (as A, but the Brocken late in three months of 1991 only): line 1 FAILED, 2 to 4 HELD, 5 FAILED'); report(judge(world(brocken91=3)))
    print('world C (the Zugspitze early in May and June 1960; Freiburg has eight months on time inside its late stretch; Wernigerode has eleven years only; the Brocken as in B): line 1 HELD, 2 FAILED, 3 VOID, 4 FAILED, 5 FAILED')
    report(judge(world(early=[('05792', 1960, 5), ('05792', 1960, 6)], holes=[('01443', 1971, m) for m in range(1, 9)], brocken91=3, few='05490')))
    print('world D (as A, but the Feldberg late in seven months of 1960, outside its named stretches): line 1 FAILED, 2 HELD, 3 FAILED, 4 and 5 HELD'); report(judge(world(late_extra=[('01346', 1960, m) for m in range(1, 8)]))); sys.exit(0)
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
BM = {}
for name, sid in ST:
    R = raw(sid); T = daily(sid); BM[sid] = {}
    for day, tm in T.items():
        y = int(day[:4])
        if not 1950 <= y <= 1991: continue          # 1987 to 1991 only for the Brocken's line 5; the other lines' months end with 1986
        if y > 1986 and not (sid == '00722' and y == 1991): continue
        f = []
        for k in (-1, 0, 1):
            v = [R.get((day, h + k)) for h in (7, 14, 21)]
            f.append(None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - tm) <= 0.051)
        if None in f: continue
        e = BM[sid].setdefault((y, int(day[4:6])), [0, 0, 0, 0]); e[0] += 1
        if mode != 'count': e[1] += f[0] and not f[1] and not f[2]; e[2] += f[1] and not f[0] and not f[2]; e[3] += f[2] and not f[0] and not f[1]
if mode == 'count':
    for name, sid in ST:
        ks = [k for k in BM[sid] if k[0] <= 1986]; print('%s: months from 1950 to 1986 with days that can be tried: %d; with 25 or more: %d; first %d-%02d, last %d-%02d%s' % ((name, len(ks), sum(1 for k in ks if BM[sid][k][0] >= 25)) + min(ks) + max(ks) + (('; months of 1991 with 25 or more: %d' % sum(1 for k in BM[sid] if k[0] == 1991 and BM[sid][k][0] >= 25),) if sid == '00722' else ('',))))
    sys.exit(0)
for name, sid in ST:
    kinds = {k: month_kind(*v) for k, v in BM[sid].items() if v[0] >= 25}; c = {x: sum(1 for k, q in kinds.items() if q == x and k[0] <= 1986) for x in ('EARLY', 'ON TIME', 'LATE', 'UNSETTLED')}
    print('%s, 1950 to 1986: months tried %d; EARLY %d, ON TIME %d, LATE %d, UNSETTLED %d' % (name, sum(c.values()), c['EARLY'], c['ON TIME'], c['LATE'], c['UNSETTLED']))
    odd = sorted(k for k, q in kinds.items() if q in ('EARLY', 'UNSETTLED') and k[0] <= 1986); print('   EARLY or UNSETTLED: ' + (' '.join('%d-%02d:%s(%d/%d/%d/%d)' % (k + (kinds[k][0],) + tuple(BM[sid][k])) for k in odd[:60]) or 'none') + (' ... and %d more' % (len(odd) - 60) if len(odd) > 60 else ''))
report(judge(BM))
