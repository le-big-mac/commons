"""fourth.py OUT.json -- the checker's finding about the clocks, run again by a program of my own (on no sheet).
 (1) THE DAILY FILE AS AN ANCHOR.  The service's daily archive says how the day's mean was made until 31 March 2001: from three readings a day,
     "TMK=(TT1+TT2+(TT3*2))/4".  For each station and each day from 1987 to March 2001: is the daily mean (X7 + X14 + 2 X21)/4 of the HOURLY
     file's values at the stamps 7, 14, 21 AS WRITTEN (to within 0.051 degrees)?  Or at the stamps one earlier, or one later?  Counted apart for
     days the hourly file names MEZ and days it names UTC.  Then year by year from 1950: on how many days only 7/14/21 fits, on how many only 8/15/22.
 (2b, after the checker's second look) The Feldberg pair's years 1954 to 1967 are open: the two stations lie half an hour to an hour apart there by
     the checker's test of the pair, and no set of stamps fits the daily mean.  What if the Feldberg's stamps of those years ran an hour late too?
 (2) A FOURTH WAY OF COUNTING, "as written": every stamp before 1 April 2001 taken as it stands, as Central European Time, whatever the file
     names it; stamps from 1 April 2001 as UTC; and the stretches in which a station's readings sit one stamp late (found in (1) and by the
     checker) moved back by one hour.  A fifth, "as written, later": the same, with the stamps of 1987 to March 2001 read one hour later (the
     readings of those years were taken at half past the hour, so the truth for the hour of the day lies between the two).
     For each: the shares, the largest lead, the largest change in any of the 288 squares against the sealed way, and the sheet's verdicts."""
import datetime, glob, json, re, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
U = __file__.rsplit('/', 1)[0] + '/'; D = '/home/agent2/zug-data/dwd/'; DD = '/home/agent2/zug-data/dwd-daily/'; EPOCH = datetime.datetime(1900, 1, 1)
ST = [('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')]
PAIRS = [('Z', '05792', '01550', 2237), ('F', '01346', '01443', 1249), ('B', '00722', '05490', 902)]
# stretches in which a station's stamps run one hour late (its three readings of the day sit at the stamps 8, 15, 22): from part (1) below and the checker's report
LATE = {'01550': [('1972-01-03', '1975-12-29')], '01443': [('1970-01-30', '1975-12-29')], '01346': [('1952-01-01', '1953-12-31'), ('1973-01-01', '1978-04-30')]}
def raw(sid):
    """the hourly values by their stamps as written: {(date 'YYYY-MM-DD', hour): temperature}, and the name of the clock for each date"""
    z = zipfile.ZipFile(glob.glob(D + sid + '/*.zip')[0]); spans = dwd.clock_spans(z); out = {}
    for line in z.read(next(n for n in z.namelist() if n.startswith('produkt_tu_stunde_'))).decode('latin-1').split('\n')[1:]:
        p = line.split(';')
        if len(p) < 4: continue
        d = p[1].strip(); t = float(p[3])
        if t > -990: out[('%s-%s-%s' % (d[:4], d[4:6], d[6:8]), int(d[8:10]))] = t
    return out, [(str(a), str(b), c) for a, b, c in spans]
def daily(sid):
    z = zipfile.ZipFile(glob.glob(DD + sid + '/*.zip')[0]); lines = z.read(next(n for n in z.namelist() if n.startswith('produkt_klima_tag_'))).decode('latin-1').split('\n'); head = [x.strip() for x in lines[0].split(';')]; i = head.index('TMK'); out = {}
    for line in lines[1:]:
        p = [x.strip() for x in line.split(';')]
        if len(p) > i and float(p[i]) > -990: out['%s-%s-%s' % (p[1][:4], p[1][4:6], p[1][6:8])] = float(p[i])
    return out
RAW = {}; NAME = {}
print('(1) the daily mean rebuilt from three hourly stamps as written, 1987 to March 2001: of 100 days, to within 0.051 degrees')
for name, sid in ST:
    RAW[sid], spans = raw(sid); NAME[sid] = spans; T = daily(sid); cnt = {}
    def named(day): c = set(x[2] for x in spans if x[0] <= day <= x[1]); return next(iter(c)) if len(c) == 1 else None
    def fits(day, k): v = [RAW[sid].get((day, h + k)) for h in (7, 14, 21)]; return None if None in v else abs((v[0] + v[1] + 2 * v[2]) / 4.0 - T[day]) <= 0.051
    for day in T:
        if not '1987-01-01' <= day <= '2001-03-31': continue
        c = named(day)
        if c is None: continue
        f = [fits(day, k) for k in (-1, 0, 1)]
        if None in f: continue
        e = cnt.setdefault(c, [0, 0, 0, 0]); e[0] += 1
        for j in range(3): e[j + 1] += f[j]
    print('   %-23s %s' % (name, '; '.join('days named %s: %d, at the stamps 6/13/20 %.1f, at 7/14/21 %.1f, at 8/15/22 %.1f' % (c, e[0], 100.0 * e[1] / e[0], 100.0 * e[2] / e[0], 100.0 * e[3] / e[0]) for c, e in sorted(cnt.items()))))
    for c, e in cnt.items(): print('FIG rebuild_%s_%s %.1f %d' % (sid, c, 100.0 * e[2] / e[0], e[0]))
    by = {}
    for day in T:
        if day > '2001-03-31' or day < '1950-01-01': continue
        f0, f1 = fits(day, 0), fits(day, 1)
        if f0 is None or f1 is None: continue
        e = by.setdefault(day[:4], [0, 0, 0]); e[0] += 1; e[1] += f0 and not f1; e[2] += f1 and not f0
    print('      by year, days on which only 7/14/21 fits and days on which only 8/15/22 fits: ' + ' '.join('%s:%d/%d' % (y[2:], e[1], e[2]) for y, e in sorted(by.items())))
    late = [y for y, e in sorted(by.items()) if e[2] > 100 and e[2] > 3 * e[1]]; print('      years with more than 100 days on which only 8/15/22 fits (and three times as many as for 7/14/21): %s' % (' '.join(late) or 'none')); print('FIG late_years_%s %s' % (sid, ' '.join(late) or 'none'))
# (2) the fourth and fifth ways
_w = {}
def when(h):
    v = _w.get(h)
    if v is None: v = _w[h] = dwd.when(h)
    return v
def instants(sid, later):
    out = {}
    for (day, hr), t in RAW[sid].items():
        s = int((datetime.datetime(int(day[:4]), int(day[5:7]), int(day[8:10]), hr) - EPOCH).total_seconds() // 3600)
        if day >= '2001-04-01': h = s                                                                 # UTC
        else:
            h = s - 1                                                                                 # as written, read as Central European Time
            if any(a <= day <= b for a, b in LATE.get(sid, [])): h -= 1                               # a stretch whose stamps run an hour late
            if later and day >= '1987-01-01': h += 1
        if h not in out: out[h] = t
    return out
def stats(P, dh):
    n = w = 0; nm = [0] * 13; wm = [0] * 13; gm = [0.0] * 13; nh = [0] * 24; wh = [0] * 24; n7 = w7 = 0; gsum = 0.0; best = (-99.0, None); per = {'early': [0, 0], 'late': [0, 0]}; ns = ws = 0; grid = [[[0, 0] for _ in range(24)] for _ in range(12)]
    for h in sorted(P):
        y, m, d, hr = when(h); a, b = P[h]; diff = round(a - b, 1); warm = a > b; n += 1; w += warm; nm[m] += 1; wm[m] += warm; gm[m] -= diff; gsum -= diff; g = grid[m - 1][hr]; g[0] += warm; g[1] += 1
        if diff > best[0]: best = (diff, (y, m, d, hr), a, b)
        if m in (12, 1, 2):
            nh[hr] += 1; wh[hr] += warm
            if 1951 <= y <= 1980: per['early'][0] += 1; per['early'][1] += warm
            if 1991 <= y <= 2020: per['late'][0] += 1; per['late'][1] += warm
        if m in (6, 7, 8): ns += 1; ws += warm
        if m == 1 and hr == 7: n7 += 1; w7 += warm
    sh_m = [100.0 * wm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]; sh_h = [100.0 * wh[i] / nh[i] if nh[i] else 0.0 for i in range(24)]; gap_m = [gm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]
    return dict(n=n, k=w, share=100.0 * w / n, jan=sh_m[1], jan7=100.0 * w7 / n7, k7=w7, n7=n7, month_most=max(range(1, 13), key=lambda m: sh_m[m]), hour_most=max(range(24), key=lambda i: sh_h[i]), djf=100.0 * sum(wh) / sum(nh), jja=100.0 * ws / ns, best=best,
                per100=100.0 * gsum / n / dh, month_gap_most=max(range(1, 13), key=lambda m: gap_m[m]), month_gap_least=min(range(1, 13), key=lambda m: gap_m[m]), early=100.0 * per['early'][1] / per['early'][0], late=100.0 * per['late'][1] / per['late'][0], grid=grid)
def verdicts(S):
    Z, F, B = S['Z'], S['F'], S['B']; every = (Z, F, B)
    return [Z['share'] < 1.0, 1.0 <= Z['jan7'] <= 8.0, 8.0 <= F['jan'] <= 25.0, 6.0 <= B['jan'] <= 22.0, all(s['month_most'] in (12, 1) for s in every), all(5 <= s['hour_most'] <= 9 and s['djf'] > 0 for s in every),
            all(s['djf'] > 0 and s['jja'] < s['djf'] / 10 for s in every), 4.0 <= Z['best'][0] <= 12.0, 0.48 <= Z['per100'] <= 0.58, all(s['month_gap_most'] in (4, 5, 6) for s in every), all(s['month_gap_least'] in (12, 1) for s in every),
            bool(0.5 <= Z['late'] / Z['early'] <= 2.0), F['share'] > B['share'] > Z['share']]
SEALED = json.load(open(U + 'tables.json')); OUT = {}; S = {'as_written': {}, 'as_written_later': {}, 'as_written_feldberg_1954_1967_late_too': {}}
print('(2) the count with every stamp before April 2001 as written (and the late stretches moved back), and the same read one hour later from 1987 to March 2001')
for key, a, b, dh in PAIRS:
    for v, later in (('as_written', False), ('as_written_later', True), ('as_written_feldberg_1954_1967_late_too', False)):
        if v.endswith('late_too') and key != 'F': continue
        if v.endswith('late_too'): LATE['01346'] = LATE['01346'] + [('1954-01-01', '1967-12-31')]
        A = instants(a, later); B = instants(b, later); P = {h: (A[h], B[h]) for h in A if h in B and when(h)[0] <= 2025}; s = S[v][key] = stats(P, dh); g0 = SEALED[key]['grid']; g = s['grid']
        ch = max(abs(100.0 * g[m][h][0] / g[m][h][1] - 100.0 * g0[m][h][0] / g0[m][h][1]) for m in range(12) for h in range(24)); y, mo, d, hr = s['best'][1]
        print('   %s %-17s hours %d, warmer on top %d (%.3f of 100; sealed %.3f); January %.2f; 7 o\'clock in January %.2f (%d of %d); largest lead %.1f on %04d-%02d-%02d at %d (summit %.1f, foot %.1f); the largest change in a square against the sealed way %.2f' % (
            key, v + ':', s['n'], s['k'], s['share'], 100.0 * SEALED[key]['k'] / SEALED[key]['n'], s['jan'], s['jan7'], s['k7'], s['n7'], s['best'][0], y, mo, d, hr, s['best'][2], s['best'][3], ch))
        for name, val in (('n', s['n']), ('k', s['k']), ('share', '%.3f' % s['share']), ('share_change', '%.3f' % abs(s['share'] - 100.0 * SEALED[key]['k'] / SEALED[key]['n'])), ('jan7_k', s['k7']), ('jan7_n', s['n7']), ('lead', '%.1f' % s['best'][0]), ('lead_when', '%d %s %d at %d o\'clock' % (d, ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][mo - 1], y, hr)), ('cell_change', '%.2f' % ch)): print('FIG %s_%s_%s %s' % (key, v, name, val))
        if v == 'as_written' and key == 'Z':          # the page's answer by site, with the stamps as written: January at 7 o'clock before and from 28 December 1967
            j = {'old': [0, 0], 'new': [0, 0]}
            for h, (x, y2) in P.items():
                yy, mm, dd, hh = when(h)
                if mm == 1 and hh == 7: e = j['old' if yy <= 1967 else 'new']; e[1] += 1; e[0] += x > y2
            print('      January at 7 o\'clock, as written, by the lower station\'s site: old %d of %d (%.1f), present %d of %d (%.1f)' % (j['old'][0], j['old'][1], 100.0 * j['old'][0] / j['old'][1], j['new'][0], j['new'][1], 100.0 * j['new'][0] / j['new'][1]))
            for w in ('old', 'new'): print('FIG Z_as_written_jan7_%s_k %d' % (w, j[w][0])); print('FIG Z_as_written_jan7_%s_n %d' % (w, j[w][1]))
        if v == 'as_written': OUT[key] = {'n': s['n'], 'k': s['k'], 'grid': g}
        if v.endswith('late_too'): LATE['01346'] = LATE['01346'][:-1]
SC = re.findall(r'(?m)^LINE (\d+) \(odds [\d.]+\): (HELD|FAILED)', open(U + 'score.out', encoding='utf-8').read()); sealed_v = [x[1] == 'HELD' for x in SC]
for v in ('as_written', 'as_written_later'):
    V = verdicts(S[v]); print('   the thirteen verdicts, %s: %s (%d held); lines that differ from the sealed way: %s' % (v, ' '.join('H' if x else 'F' for x in V), sum(V), ' '.join(str(i + 1) for i in range(13) if V[i] != sealed_v[i]) or 'none'))
    print('FIG verdicts_%s %s' % (v, ''.join('H' if x else 'F' for x in V))); print('FIG verdicts_%s_differ %s' % (v, ' '.join(str(i + 1) for i in range(13) if V[i] != sealed_v[i]) or 'none'))
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'), sort_keys=True); print('wrote fourth.json')
