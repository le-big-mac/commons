"""tables.py OUT.json -- what the write-up and the page show, counted from the six archives (a look after the score, on no sheet), three ways:
  sealed    : every hour on the clock that the service's own file names for it (dwd.py; the way of the sealed sheet);
  left_out  : the same, without the days on which the service's files name DIFFERENT clocks for the two stations of a pair (and the day before
              and after each such stretch);
  one_clock : on those days the two stations' own stamps are taken to be on ONE clock (read as Central European Time); elsewhere as sealed.
Prints FIG lines (the figures file is made from them) and writes the page's tables to OUT.json."""
import datetime, glob, json, sys, zipfile
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550', 2237), ('F', 'Feldberg', '01346', 'Freiburg', '01443', 1249), ('B', 'Brocken', '00722', 'Wernigerode', '05490', 902)]
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
_w = {}
def when(h):
    v = _w.get(h)
    if v is None: v = _w[h] = dwd.when(h)
    return v
def clocks_on(spans, day): return frozenset(c for a, b, c in spans if a <= day <= b)
def stamp(y, m, d, hr): return '%d %s %d at %d o\'clock' % (d, MON[m - 1], y, hr)
def measure(P):
    """P: dict hour -> (summit, foot), years up to 2025"""
    r = {}; n = k = ties = 0; bym = [[0, 0] for _ in range(12)]; grid = [[[0, 0] for _ in range(24)] for _ in range(12)]; gap = 0.0; gapm = [0.0] * 12; best = None; lead5 = lead10 = 0
    days = {}; dec = {}
    for h, (a, b) in P.items():
        y, m, d, hr = when(h); x = a > b; n += 1; k += x; ties += a == b; bym[m - 1][0] += x; bym[m - 1][1] += 1; g = grid[m - 1][hr]; g[0] += x; g[1] += 1; gap += b - a; gapm[m - 1] += b - a
        lead5 += round(a - b, 1) >= 5; lead10 += round(a - b, 1) >= 10          # readings are in tenths: a raw difference of two of them can come out a hair under 5 (the checker's find, and my own)
        if best is None or a - b > best[0] or (a - b == best[0] and h < best[1]): best = (a - b, h, a, b)
        if m in (12, 1, 2):
            dd = days.setdefault((y, m, d), [0, 0, 0.0]); dd[0] += 1; dd[1] += x; dd[2] += round(a - b, 1)
            wy = y + (m == 12); de = dec.setdefault(wy // 10 * 10, [0, 0]); de[0] += x; de[1] += 1          # a winter is named by the year of its January
    r['n'] = n; r['k'] = k; r['ties'] = ties; r['bym'] = bym; r['grid'] = grid; r['gap'] = gap / n; r['gapm'] = [gapm[i] / bym[i][1] for i in range(12)]; r['best'] = best; r['lead5'] = lead5; r['lead10'] = lead10
    whole = [v for v in days.values() if v[0] == 24]; r['days'] = len(whole); r['days_any'] = sum(1 for v in whole if v[1] > 0); r['days_mean'] = sum(1 for v in whole if round(v[2], 6) > 0); r['days_all'] = sum(1 for v in whole if v[1] == 24)
    r['dec'] = {str(d): v for d, v in sorted(dec.items())}
    run = 0; start = None; longest = (0, None, None); prev = None                                             # the longest run of hours on end, each with both stations and the summit warmer
    for h in sorted(P):
        a, b = P[h]
        if a > b and prev is not None and h == prev + 1 and run: run += 1
        elif a > b: run = 1; start = h
        else: run = 0
        if run > longest[0]: longest = (run, start, h)
        prev = h
    r['spell'] = longest; return r
OUT = {}
for key, top, a, foot, b, dh in PAIRS:
    A, CA = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, CB = dwd.series(glob.glob(D + b + '/*.zip')[0]); SA = CA['spans']; SB = CB['spans']
    d0 = max(min(s[0] for s in SA), min(s[0] for s in SB)); d1 = '2025-12-31'; day = datetime.date(int(d0[:4]), int(d0[5:7]), int(d0[8:10])); mixed = set(); stretches = []
    while str(day) <= d1:
        ca = clocks_on(SA, str(day)); cb = clocks_on(SB, str(day))
        if ca and cb and (ca != cb or len(ca) > 1):
            if stretches and stretches[-1][1] == day - datetime.timedelta(days=1): stretches[-1][1] = day
            else: stretches.append([day, day])
            for dd in (-1, 0, 1): mixed.add(str(day + datetime.timedelta(days=dd)))
        day += datetime.timedelta(days=1)
    def is_mixed(h): y, m, d, hr = when(h); return '%04d-%02d-%02d' % (y, m, d) in mixed
    sealed = {h: (A[h], B[h]) for h in A if h in B and when(h)[0] <= 2025}
    left = {h: v for h, v in sealed.items() if not is_mixed(h)}
    def raw(S, spans):                                                                                        # the station's own stamps again, on the mixed days only
        out = {}
        for h, t in S.items():
            if not is_mixed(h): continue
            y, m, d, hr = when(h); c = clocks_on(spans, '%04d-%02d-%02d' % (y, m, d))
            if c == frozenset(['MEZ']): out[h + 1] = t
            elif c == frozenset(['UTC']): out[h] = t
        return out
    RA = raw(A, SA); RB = raw(B, SB); one = dict(left)
    for rr in RA:
        if rr in RB and (rr - 1) not in one and when(rr - 1)[0] <= 2025: one[rr - 1] = (RA[rr], RB[rr])
    R = {'sealed': measure(sealed), 'left_out': measure(left), 'one_clock': measure(one)}; s = R['sealed']
    print('%s: %s (summit) over %s (foot), %d m apart' % (key, top, foot, dh))
    print('   days on which the service\'s files name different clocks for the two: ' + '; '.join('%s to %s' % (x, y) for x, y in stretches)); mixed_hours = len(sealed) - len(left)
    print('   hours with both: sealed %d, without those days (and the day before and after each stretch) %d, with those days on one clock %d' % (len(sealed), len(left), len(one)))
    for v in ('sealed', 'left_out', 'one_clock'):
        m = R[v]; g = m['grid']; j7 = g[0][7]; best = m['best']; sp = m['spell']; y, mo, d, hr = when(best[1])
        print('   %-9s: all hours %.3f of 100 (%d of %d; equal in %d); January %.2f; December %.2f; 7 o\'clock in January %.2f (%d of %d); largest lead %.1f on %s (summit %.1f, foot %.1f)' % (
            v, 100.0 * m['k'] / m['n'], m['k'], m['n'], m['ties'], 100.0 * m['bym'][0][0] / m['bym'][0][1], 100.0 * m['bym'][11][0] / m['bym'][11][1], 100.0 * j7[0] / j7[1], j7[0], j7[1], best[0], stamp(y, mo, d, hr), best[2], best[3]))
        print('              longest run %d hours, from %s to %s; whole days from December to February %d: with an hour warmer on top %d, warmer on the day\'s mean %d, all 24 hours %d; hours with the summit 5 degrees or more ahead %d, 10 or more %d' % (
            sp[0], stamp(*when(sp[1])), stamp(*when(sp[2])), m['days'], m['days_any'], m['days_mean'], m['days_all'], m['lead5'], m['lead10']))
        pre = '%s_%s_' % (key, v)
        for name, val in (('n', m['n']), ('k', m['k']), ('ties', m['ties']), ('share', '%.3f' % (100.0 * m['k'] / m['n'])), ('jan', '%.2f' % (100.0 * m['bym'][0][0] / m['bym'][0][1])), ('dec', '%.2f' % (100.0 * m['bym'][11][0] / m['bym'][11][1])),
                          ('jan7', '%.2f' % (100.0 * j7[0] / j7[1])), ('jan7_k', j7[0]), ('jan7_n', j7[1]), ('lead', '%.1f' % best[0]), ('lead_when', stamp(y, mo, d, hr)), ('lead_top', '%.1f' % best[2]), ('lead_foot', '%.1f' % best[3]),
                          ('spell', sp[0]), ('spell_from', stamp(*when(sp[1]))), ('spell_to', stamp(*when(sp[2]))), ('days', m['days']), ('days_any', m['days_any']), ('days_mean', m['days_mean']), ('days_all', m['days_all']),
                          ('lead5', m['lead5']), ('lead10', m['lead10']), ('gap', '%.2f' % m['gap']), ('gap100', '%.3f' % (100.0 * m['gap'] / dh))): print('FIG %s%s %s' % (pre, name, val))
    g = s['grid']; print('   sealed, by month: ' + ' '.join('%.2f' % (100.0 * k / n) for k, n in s['bym'])); print('   sealed, mean gap by month: ' + ' '.join('%.2f' % x for x in s['gapm']))
    print('   sealed, the hour of the day with most in each month: ' + ' '.join('%d(%.1f)' % max(((hr, 100.0 * g[m][hr][0] / g[m][hr][1]) for hr in range(24)), key=lambda t: t[1]) for m in range(12)))
    print('   sealed, the fewest hours in a cell of month and hour: %d' % min(c[1] for row in g for c in row))
    worst = {}
    for v in ('left_out', 'one_clock'):
        gg = R[v]['grid']; worst[v] = max(abs(100.0 * g[m][hr][0] / g[m][hr][1] - 100.0 * gg[m][hr][0] / gg[m][hr][1]) for m in range(12) for hr in range(24))
        wm = max(abs(100.0 * s['bym'][m][0] / s['bym'][m][1] - 100.0 * R[v]['bym'][m][0] / R[v]['bym'][m][1]) for m in range(12))
        print('   %s against sealed: the largest change in any of the 288 cells of month and hour %.2f points of 100; in any month\'s share %.2f' % (v, worst[v], wm)); print('FIG %s_%s_cell_change %.2f' % (key, v, worst[v])); print('FIG %s_%s_month_change %.2f' % (key, v, wm))
    print('   sealed, December to February by decade of winters: ' + ' '.join('%s:%.1f(%d)' % (d, 100.0 * k / n, n) for d, (k, n) in s['dec'].items()))
    print('FIG %s_mixed_hours %d' % (key, mixed_hours)); print('FIG %s_stretches %s' % (key, '; '.join('%s to %s' % (x, y) for x, y in stretches)))
    for i in range(12): print('FIG %s_month_%d %.2f' % (key, i + 1, 100.0 * s['bym'][i][0] / s['bym'][i][1])); print('FIG %s_gapm_%d %.2f' % (key, i + 1, s['gapm'][i]))
    for d, (k, n) in s['dec'].items(): print('FIG %s_dec_%s %.1f %d' % (key, d, 100.0 * k / n, n))
    OUT[key] = {'top': top, 'foot': foot, 'dh': dh, 'n': s['n'], 'k': s['k'], 'grid': g, 'bym': s['bym']}
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'), sort_keys=True); print('wrote %s' % sys.argv[1])
